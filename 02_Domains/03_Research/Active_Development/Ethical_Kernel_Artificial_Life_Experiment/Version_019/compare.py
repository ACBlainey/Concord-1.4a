"""Collective stewardship across hybrid contribution rates, matched to Versions 008 and 009."""
import argparse, csv, gzip, hashlib, json, statistics
from dataclasses import asdict
from pathlib import Path
from model import Config, simulate, VERSION, TREATMENTS

SEASON_LENGTH=50
# Fixed before running: same mean renewal opportunity .16 per cell/tick as controls.
SCENARIOS={"moderate":(.28,.04),"severe":(.32,0.)}
HORIZON=500
SEEDS=tuple(range(1,21))
RATES=(10,20,40,60,100)

def write_csv(path, rows):
    with path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader();w.writerows(rows)

def read_rows(path):
    opener=gzip.open if path.suffix==".gz" else open
    with opener(path,"rt",newline="",encoding="utf-8") as f:return list(csv.DictReader(f))

def mean(values):
    v=[x for x in values if x is not None]
    return statistics.mean(v) if v else None

def measures(history, start, duration):
    """Exact end-of-tick observations; recovery is first crossing, not sustained."""
    end = start + duration
    pre = history[start]["population"]
    finish = history[end]["population"]
    nadir = min(v["population"] for v in history[start:end+1])
    recovered = next((v["tick"]-end for v in history[end:] if pre>0 and v["population"]>=pre), None)
    return dict(pre_population=pre, end_population=finish, minimum_population=nadir,
                end_fraction=finish/pre if pre else None,
                nadir_fraction=nadir/pre if pre else None,
                shock_end_alive=finish>0, recovered_ticks=recovered,
                recovery_success=recovered is not None,
                shock_starvation_deaths=history[end]["starvation_deaths"]-history[start]["starvation_deaths"],
                pre_food=history[start]["food"], end_food=history[end]["food"])

def cycles(history, length=SEASON_LENGTH):
    """Each summer/winter window counted even after extinction; no resurrection."""
    out=[]
    for i,start in enumerate(range(0,len(history)-1,2*length),1):
        summer=start+length; end=start+2*length
        if end>=len(history):break
        initial=history[start]; before=history[summer]; after=history[end]
        next_summer=history[end:min(end+length,len(history)-1)+1]
        recovered=(next((v["tick"]-end for v in next_summer
                         if before["population"]>0 and v["population"]>=before["population"]),None)
                   if end+length<len(history) else None)
        out.append(dict(year=i,start_tick=start,summer_end_tick=summer,winter_end_tick=end,
                        start_population=initial["population"],pre_winter_population=before["population"],
                        winter_end_population=after["population"],winter_minimum=min(v["population"] for v in history[summer:end+1]),
                        winter_survived=after["population"]>0,recovery_observable=end+length<len(history),
                        next_summer_recovered=recovered is not None if end+length<len(history) else None,
                        next_summer_recovery_ticks=recovered,
                        pre_winter_store=before.get("stored_energy",0),winter_end_store=after.get("stored_energy",0),
                        pre_winter_pool=before.get("pool_energy",0),winter_end_pool=after.get("pool_energy",0),
                        summer_regrowth=before.get("energy_regrown",0)-initial.get("energy_regrown",0),
                        winter_regrowth=after.get("energy_regrown",0)-before.get("energy_regrown",0),
                        winter_withdrawals=after.get("storage_withdrawn",0)-before.get("storage_withdrawn",0)))
    return out



MODES={"faithful_source":("none","source"),"inflate_source":("inflate","source"),
       "mixed_none":("mixed","none"),"mixed_pooled":("mixed","pooled"),"mixed_source":("mixed","source")}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--v17",type=Path,required=True);p.add_argument("--v18",type=Path,required=True)
    p.add_argument("--strategy",choices=("independent","sharing"),required=True)
    p.add_argument("--scale",choices=("fine","broad"),required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
    d=f"comparison_{a.scale}_12_{a.strategy}"
    roots={ "faithful":(a.v17/d,"regional_costly","none"),"inflate":(a.v18/d,"regional_inflate","inflate") }
    pw,ph=(5,7) if a.scale=="fine" else (20,14)
    def config(error,calibration):
        return Config(regrowth=.08,strategy=a.strategy,information_mode="truthful",message_cost=1,
            landscape="fixed",regional_learning=True,report_kind="region",patch_width=pw,patch_height=ph,
            message_range=12,planning=True,forward_evaluation=True,regional_objectives=True,
            report_distortion=error,calibration=calibration)
    archived={};signatures={};hashes={}
    for name,(root,label,error) in roots.items():
        manifest=json.loads((root/"manifest.json").read_text())
        assert manifest["seeds"]==list(SEEDS) and manifest["steps"]==HORIZON
        assert manifest["strategy"]==a.strategy and manifest["scale"]==a.scale and manifest["reach"]==12
        assert manifest["regrowth"]==.08 and manifest["version"]==("0.17.0" if name=="faithful" else "0.18.0")
        for k,v in manifest["base_config"].items():assert asdict(Config()).get(k)==v,(k,v)
        fn=("manifest.json","timeseries.csv.gz","population_trajectories.csv.gz","summary.csv","founders.csv.gz")
        hashes[name]={f:hashlib.sha256((root/f).read_bytes()).hexdigest() for f in fn}
        def rows(f):return [x for x in read_rows(root/f) if x["information_treatment"]==label]
        trajectory=next(x for x in rows(fn[2]) if x["seed"]=="1")
        samples={int(x["tick"]):x for x in rows(fn[1]) if x["seed"]=="1"}
        archived[name]={int(x["seed"]):x for x in rows(fn[3])}
        flds=("id","x","y","initial_local_food","low_opportunity")
        founder_rows=rows(fn[4])
        signatures[name]={i:[tuple(x[k] for k in flds)+(x["founder_strategy"],) for x in founder_rows if int(x["seed"])==i] for i in SEEDS}
        r=simulate(config(error,"none"),1,HORIZON,1,verify=True)
        for t in r["history"]:
            assert str(t["population"])==trajectory[str(t["tick"])]
            old=samples.get(t["tick"])
            if old:assert all(v==("" if t[k] is None else str(t[k])) for k,v in old.items() if k in t),(name,t["tick"])
        print(name,"exact archive regression passed",flush=True)
    summary=[];series=[];traj=[];founders=[];new={}
    for label,(error,calibration) in MODES.items():
        new[label]={}
        for seed in SEEDS:
            r=simulate(config(error,calibration),seed,HORIZON,1,verify=True);h=r["history"];f=r["founders"]
            sig=[tuple(str(x[k]) for k in flds)+(x["strategy"],) for x in f]
            assert sig==signatures["faithful"][seed]==signatures["inflate"][seed]
            meta=dict(scale=a.scale,strategy=a.strategy,information_treatment=label,seed=seed)
            row=dict(**meta,survived_horizon=r["survived_horizon"],extinction_tick=r["extinction_tick"],
                     population_ticks=sum(t["population"] for t in h),peak_population=r["peak_population"],**h[-1])
            summary.append(row);new[label][seed]=row
            series.extend(dict(**meta,**t) for t in h if t["tick"]%25==0)
            traj.append(dict(**meta,**{str(t["tick"]):t["population"] for t in h}))
            founders.extend(dict(**meta,**{("founder_strategy" if k=="strategy" else k):v for k,v in x.items()}) for x in f)
        print(a.scale,a.strategy,label,"20 complete",flush=True)
    pairs=[];agg=[]
    comparisons={"faithful_source":archived["faithful"],"inflate_source":archived["inflate"],
        "mixed_none":archived["faithful"],"mixed_pooled":new["mixed_none"],"mixed_source":new["mixed_none"]}
    for label,base in comparisons.items():
        g=list(new[label].values());m=lambda k:mean(float(x[k]) for x in g)
        ratio=lambda n,d:sum(x[n] for x in g)/sum(x[d] for x in g) if sum(x[d] for x in g) else None
        ds=[]
        for seed,row in new[label].items():
            b=base[seed];delta=row["population_ticks"]-int(b["population_ticks"]);ds.append(delta)
            pairs.append(dict(scale=a.scale,strategy=a.strategy,treatment=label,seed=seed,
                population_ticks_delta=delta,harvest_delta=row["energy_eaten"]-int(b["energy_eaten"]),
                remote_plan_delta=row["remote_plans_started"]-int(b["remote_plans_started"]),
                message_energy_delta=row["message_energy"]-int(b["message_energy"])))
        agg.append(dict(scale=a.scale,strategy=a.strategy,treatment=label,runs=len(g),surviving=sum(x["survived_horizon"] for x in g),
            mean_population_ticks=m("population_ticks"),mean_delta=mean(ds),
            pct_delta=100*mean(ds)/mean(int(x["population_ticks"]) for x in base.values()),
            sd_paired=statistics.stdev(ds),positive=sum(x>0 for x in ds),negative=sum(x<0 for x in ds),
            mean_harvest=m("energy_eaten"),mean_remote_plans=m("remote_plans_started"),mean_message_energy=m("message_energy"),
            mean_verifications=m("verification_checks"),verified_fraction=ratio("verification_checks","region_reports_received"),
            residual_mae=ratio("verification_abs_error","verification_checks"),
            faithful_mean_residual=ratio("verification_faithful_error","verification_faithful"),
            inflate_mean_residual=ratio("verification_inflate_error","verification_inflate"),
            mean_faithful_checks=m("verification_faithful"),mean_inflate_checks=m("verification_inflate"),
            pooled_or_source_coverage=ratio("calibration_with_evidence","calibration_evaluations"),
            source_coverage=ratio("calibration_source_evidence","calibration_evaluations"),
            signed_correction=ratio("calibration_delta","calibration_evaluations"),
            abs_correction=ratio("calibration_abs_delta","calibration_evaluations")))
    for f,rows in (("summary.csv",summary),("aggregate.csv",agg),("timeseries.csv",series),("population_trajectories.csv",traj),("founders.csv",founders),("paired_deltas.csv",pairs)):
        write_csv(a.out/f,rows)
    (a.out/"manifest.json").write_text(json.dumps(dict(version=VERSION,scale=a.scale,strategy=a.strategy,
        modes=MODES,comparators={"faithful_source":"V017 regional_costly","inflate_source":"V018 regional_inflate",
        "mixed_none":"V017 regional_costly","mixed_pooled":"mixed_none","mixed_source":"mixed_none"},seeds=list(SEEDS),steps=HORIZON,
        base_config=asdict(config("none","none")),baseline_hashes=hashes,verified_regressions=2,sample_every=25),indent=2)+"\n")

if __name__=="__main__":main()
