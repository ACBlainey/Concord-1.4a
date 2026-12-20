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




MODES={f"{ecology}_{policy}":(ecology,policy) for ecology in ("concentrated","dispersed") for policy in ("local","shared","committed")}
ARCHIVES={"no_opportunity":("v17","regional_free",False),"persistent_context":("v21","persistent_free_zero",True)}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--v17",type=Path,required=True);p.add_argument("--v21",type=Path,required=True)
    p.add_argument("--strategy",choices=("independent","sharing"),required=True)
    p.add_argument("--scale",choices=("fine","broad"),required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
    d=f"comparison_{a.scale}_12_{a.strategy}"
    roots={"v17":a.v17/d,"v21":a.v21/d}
    pw,ph=(5,7) if a.scale=="fine" else (20,14)
    def config(ecology="none",policy="local",persistent=False):
        return Config(regrowth=.08,strategy=a.strategy,information_mode="truthful",message_cost=0,
            landscape="fixed",regional_learning=True,report_kind="region",patch_width=pw,patch_height=ph,
            message_range=12,planning=True,forward_evaluation=True,regional_objectives=True,
            opportunity_ecology=ecology,opportunity_policy=policy,coordination="sectors" if persistent else "none",
            persistent_agreements=persistent,coordination_cost=0 if persistent else 1)
    archived={};signatures={};hashes={};cached={}
    flds=("id","x","y","initial_local_food","low_opportunity")
    fn=("manifest.json","timeseries.csv.gz","population_trajectories.csv.gz","summary.csv","founders.csv.gz")
    for version,root in roots.items():
        manifest=json.loads((root/"manifest.json").read_text())
        assert manifest["seeds"]==list(SEEDS) and manifest["steps"]==HORIZON
        assert manifest["strategy"]==a.strategy and manifest["scale"]==a.scale and manifest.get("reach",manifest["base_config"]["message_range"])==12
        assert manifest["version"]==("0.17.0" if version=="v17" else "0.21.0")
        expected=asdict(Config()) if version=="v17" else {**asdict(config()),"message_cost":1}
        for k,v in manifest["base_config"].items():assert expected.get(k)==v,(k,v)
        hashes[version]={f:hashlib.sha256((root/f).read_bytes()).hexdigest() for f in fn}
        cached[version]={f:read_rows(root/f) for f in fn[1:]}
    for name,(version,label,persistent) in ARCHIVES.items():
        def rows(f):return [x for x in cached[version][f] if x["information_treatment"]==label]
        trajectory=next(x for x in rows(fn[2]) if x["seed"]=="1")
        samples={int(x["tick"]):x for x in rows(fn[1]) if x["seed"]=="1"}
        archived[name]={int(x["seed"]):x for x in rows(fn[3])}
        founder_rows=rows(fn[4])
        signatures[name]={i:[tuple(x[k] for k in flds)+(x["founder_strategy"],) for x in founder_rows if int(x["seed"])==i] for i in SEEDS}
        r=simulate(config(persistent=persistent),1,HORIZON,1,verify=True)
        for t in r["history"]:
            assert str(t["population"])==trajectory[str(t["tick"])]
            old=samples.get(t["tick"])
            if old:assert all(v==("" if t[k] is None else str(t[k])) for k,v in old.items() if k in t),(name,t["tick"])
        print(name,"exact archive regression passed",flush=True)
    summary=[];series=[];traj=[];founders=[];episodes=[];new={};pulse_schedule={}
    for label,args in MODES.items():
        new[label]={}
        for seed in SEEDS:
            r=simulate(config(*args),seed,HORIZON,1,verify=True);h=r["history"];f=r["founders"]
            sig=[tuple(str(x[k]) for k in flds)+(x["strategy"],) for x in f]
            assert all(sig==sigs[seed] for sigs in signatures.values())
            pulse_sig=[tuple(x[k] for k in ("tick","x","y","input")) for x in r["opportunities"]]
            assert len(pulse_sig)==63 and h[-1]["opportunity_input"]==2520
            assert pulse_schedule.setdefault(seed,pulse_sig)==pulse_sig
            meta=dict(scale=a.scale,strategy=a.strategy,information_treatment=label,seed=seed)
            row=dict(**meta,survived_horizon=r["survived_horizon"],extinction_tick=r["extinction_tick"],
                     population_ticks=sum(t["population"] for t in h),peak_population=r["peak_population"],**h[-1])
            summary.append(row);new[label][seed]=row
            series.extend(dict(**meta,**t) for t in h if t["tick"]%25==0)
            traj.append(dict(**meta,**{str(t["tick"]):t["population"] for t in h}))
            founders.extend(dict(**meta,**{("founder_strategy" if k=="strategy" else k):v for k,v in x.items()}) for x in f)
            episodes.extend(dict(**meta,**x) for x in r["opportunities"])
        print(a.scale,a.strategy,label,"20 complete",flush=True)
    pairs=[];agg=[]
    data={**archived,**new}
    comparisons=[]
    for ecology in ("concentrated","dispersed"):
        comparisons.extend((f"{ecology}_{t}",f"{ecology}_{b}") for t,b in (("shared","local"),("committed","local"),("committed","shared")))
    comparisons += [(f"concentrated_{p}",f"dispersed_{p}") for p in ("local","shared","committed")]
    comparisons += [(label,"no_opportunity") for label in MODES]
    for label,comparator in comparisons:
        base=data[comparator];g=list(data[label].values())
        m=lambda k:mean(float(x.get(k,0)) for x in g)
        ratio=lambda n,d:sum(float(x.get(n,0)) for x in g)/sum(float(x.get(d,0)) for x in g) if sum(float(x.get(d,0)) for x in g) else None
        ds=[];recover=[]
        for seed,row in data[label].items():
            b=base[seed];delta=int(row["population_ticks"])-int(b["population_ticks"]);ds.append(delta)
            recovered=int(row["opportunity_recovered"])-int(b.get("opportunity_recovered",0));recover.append(recovered)
            pairs.append(dict(scale=a.scale,strategy=a.strategy,treatment=label,comparator=comparator,seed=seed,
                population_ticks_delta=delta,harvest_delta=int(row["energy_eaten"])-int(b["energy_eaten"]),recovered_delta=recovered,
                ordinary_delta=int(row["ordinary_harvest"])-int(b.get("ordinary_harvest",b["energy_eaten"]))))
        agg.append(dict(scale=a.scale,strategy=a.strategy,treatment=label,comparator=comparator,runs=len(g),
            surviving=sum(x["survived_horizon"] in (True,"True") for x in g),mean_population_ticks=m("population_ticks"),
            mean_delta=mean(ds),pct_delta=100*mean(ds)/mean(int(x["population_ticks"]) for x in base.values()),
            sd_paired=statistics.stdev(ds),positive=sum(x>0 for x in ds),negative=sum(x<0 for x in ds),
            mean_recovered=m("opportunity_recovered"),mean_recovered_delta=mean(recover),recovered_positive=sum(x>0 for x in recover),
            recovered_fraction=ratio("opportunity_recovered","opportunity_input"),
            expired_fraction=ratio("opportunity_expired","opportunity_input"),residual_fraction=ratio("opportunity_residual","opportunity_input"),
            multi_pulse_fraction=ratio("opportunity_multi_pulses","opportunity_pulses"),
            mean_multi_site_ticks=m("opportunity_multi_site_ticks"),mean_multi_pulse_ticks=m("opportunity_multi_pulse_ticks"),
            mean_actions=m("opportunity_actions"),mean_remote_actions=m("opportunity_remote_actions"),
            mean_harvest_actions=m("opportunity_harvest_actions"),mean_reports_received=m("opportunity_reports_received"),
            mean_reports_used=m("opportunity_reports_used"),mean_commitments=m("opportunity_commitments"),
            mean_ordinary_harvest=m("ordinary_harvest"),mean_total_harvest=m("energy_eaten")))
    for f,rows in (("summary.csv",summary),("aggregate.csv",agg),("timeseries.csv",series),("population_trajectories.csv",traj),
                   ("founders.csv",founders),("paired_deltas.csv",pairs),("episodes.csv",episodes)):
        write_csv(a.out/f,rows)
    (a.out/"manifest.json").write_text(json.dumps(dict(version=VERSION,scale=a.scale,strategy=a.strategy,
        modes=MODES,comparators=ARCHIVES,seeds=list(SEEDS),steps=HORIZON,base_config=asdict(config()),
        baseline_hashes=hashes,verified_regressions=2,sample_every=25,pulse_schedule_matched=True,
        gross_opportunity_input=2520),indent=2)+"\n")
if __name__=="__main__":main()

