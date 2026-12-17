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



MODES={f"{profile}_{mode}":(error,cal,mode) for profile,error,cal in (("faithful","none","none"),("mixed","mixed","pooled")) for mode in ("handshake","sectors")}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--v17",type=Path,required=True);p.add_argument("--v19",type=Path,required=True)
    p.add_argument("--strategy",choices=("independent","sharing"),required=True)
    p.add_argument("--scale",choices=("fine","broad"),required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
    d=f"comparison_{a.scale}_12_{a.strategy}"
    roots={"faithful":(a.v17/d,"regional_costly","none","none"),"mixed":(a.v19/d,"mixed_pooled","mixed","pooled")}
    pw,ph=(5,7) if a.scale=="fine" else (20,14)
    def config(error,calibration,coordination="none"):
        return Config(regrowth=.08,strategy=a.strategy,information_mode="truthful",message_cost=1,
            landscape="fixed",regional_learning=True,report_kind="region",patch_width=pw,patch_height=ph,
            message_range=12,planning=True,forward_evaluation=True,regional_objectives=True,
            report_distortion=error,calibration=calibration,coordination=coordination)
    archived={};signatures={};hashes={}
    for name,(root,label,error,cal) in roots.items():
        manifest=json.loads((root/"manifest.json").read_text())
        assert manifest["seeds"]==list(SEEDS) and manifest["steps"]==HORIZON
        assert manifest["strategy"]==a.strategy and manifest["scale"]==a.scale and manifest.get("reach",manifest["base_config"]["message_range"])==12
        assert manifest["version"]==("0.17.0" if name=="faithful" else "0.19.0")
        expected=asdict(Config()) if name=="faithful" else asdict(config("none","none"))
        for k,v in manifest["base_config"].items():assert expected.get(k)==v,(k,v)
        fn=("manifest.json","timeseries.csv.gz","population_trajectories.csv.gz","summary.csv","founders.csv.gz")
        hashes[name]={f:hashlib.sha256((root/f).read_bytes()).hexdigest() for f in fn}
        def rows(f):return [x for x in read_rows(root/f) if x["information_treatment"]==label]
        trajectory=next(x for x in rows(fn[2]) if x["seed"]=="1")
        samples={int(x["tick"]):x for x in rows(fn[1]) if x["seed"]=="1"}
        archived[name]={int(x["seed"]):x for x in rows(fn[3])}
        flds=("id","x","y","initial_local_food","low_opportunity")
        founder_rows=rows(fn[4])
        signatures[name]={i:[tuple(x[k] for k in flds)+(x["founder_strategy"],) for x in founder_rows if int(x["seed"])==i] for i in SEEDS}
        r=simulate(config(error,cal),1,HORIZON,1,verify=True)
        for t in r["history"]:
            assert str(t["population"])==trajectory[str(t["tick"])]
            old=samples.get(t["tick"])
            if old:assert all(v==("" if t[k] is None else str(t[k])) for k,v in old.items() if k in t),(name,t["tick"])
        print(name,"exact archive regression passed",flush=True)
    summary=[];series=[];traj=[];founders=[];new={}
    for label,(error,calibration,coordination) in MODES.items():
        new[label]={}
        for seed in SEEDS:
            r=simulate(config(error,calibration,coordination),seed,HORIZON,1,verify=True);h=r["history"];f=r["founders"]
            sig=[tuple(str(x[k]) for k in flds)+(x["strategy"],) for x in f]
            assert sig==signatures["faithful"][seed]==signatures["mixed"][seed]
            meta=dict(scale=a.scale,strategy=a.strategy,information_treatment=label,seed=seed)
            row=dict(**meta,survived_horizon=r["survived_horizon"],extinction_tick=r["extinction_tick"],
                     population_ticks=sum(t["population"] for t in h),peak_population=r["peak_population"],**h[-1])
            summary.append(row);new[label][seed]=row
            series.extend(dict(**meta,**t) for t in h if t["tick"]%25==0)
            traj.append(dict(**meta,**{str(t["tick"]):t["population"] for t in h}))
            founders.extend(dict(**meta,**{("founder_strategy" if k=="strategy" else k):v for k,v in x.items()}) for x in f)
        print(a.scale,a.strategy,label,"20 complete",flush=True)
    pairs=[];agg=[]
    comparisons=[(label,label.split("_")[0]+"_archive",archived[label.split("_")[0]]) for label in MODES]
    comparisons += [(f"{profile}_sectors",f"{profile}_handshake",new[f"{profile}_handshake"]) for profile in ("faithful","mixed")]
    for label,comparator,base in comparisons:
        g=list(new[label].values());m=lambda k:mean(float(x[k]) for x in g)
        ratio=lambda n,d:sum(x[n] for x in g)/sum(x[d] for x in g) if sum(x[d] for x in g) else None
        ds=[]
        for seed,row in new[label].items():
            b=base[seed];delta=row["population_ticks"]-int(b["population_ticks"]);ds.append(delta)
            pairs.append(dict(scale=a.scale,strategy=a.strategy,treatment=label,comparator=comparator,seed=seed,
                population_ticks_delta=delta,harvest_delta=row["energy_eaten"]-int(b["energy_eaten"]),
                remote_plan_delta=row["remote_plans_started"]-int(b["remote_plans_started"]),
                message_energy_delta=row["message_energy"]-int(b["message_energy"]),
                coordination_energy_delta=row["coordination_energy"]-int(b.get("coordination_energy",0))))
        agg.append(dict(scale=a.scale,strategy=a.strategy,treatment=label,comparator=comparator,runs=len(g),
            surviving=sum(x["survived_horizon"] for x in g),mean_population_ticks=m("population_ticks"),
            mean_delta=mean(ds),pct_delta=100*mean(ds)/mean(int(x["population_ticks"]) for x in base.values()),
            sd_paired=statistics.stdev(ds),positive=sum(x>0 for x in ds),negative=sum(x<0 for x in ds),
            mean_harvest=m("energy_eaten"),mean_remote_plans=m("remote_plans_started"),mean_message_energy=m("message_energy"),
            mean_groups_formed=m("group_formed"),mean_coordination_energy=m("coordination_energy"),
            mean_group_actions=m("group_actions"),mean_group_local_actions=m("group_local_actions"),
            participant_action_fraction=ratio("group_actions","movement_decisions"),
            mean_group_harvest=m("group_harvest"),mean_group_overrides=m("group_overrides"),
            overlap_fraction=ratio("group_overlap","group_local_actions"),
            unique_fraction=ratio("group_unique","group_local_actions"),
            harvest_per_local_action=ratio("group_harvest","group_local_actions"),
            duration_ended_groups=ratio("group_lifetime","group_ended")))
    for f,rows in (("summary.csv",summary),("aggregate.csv",agg),("timeseries.csv",series),("population_trajectories.csv",traj),("founders.csv",founders),("paired_deltas.csv",pairs)):
        write_csv(a.out/f,rows)
    (a.out/"manifest.json").write_text(json.dumps(dict(version=VERSION,scale=a.scale,strategy=a.strategy,
        modes=MODES,comparators={"faithful_archive":"V017 regional_costly","mixed_archive":"V019 mixed_pooled","sectors":"matched handshake and archive"},seeds=list(SEEDS),steps=HORIZON,
        base_config=asdict(config("none","none")),baseline_hashes=hashes,verified_regressions=2,sample_every=25),indent=2)+"\n")

if __name__=="__main__":main()
