"""Compare fixed and calendar-aware reserve protection against Version 007 reactive controls."""
import argparse, csv, gzip, hashlib, json, statistics
from dataclasses import asdict
from pathlib import Path
from model import Config, simulate, VERSION, TREATMENTS

SEASON_LENGTH=50
# Fixed before running: same mean renewal opportunity .16 per cell/tick as controls.
SCENARIOS={"moderate":(.28,.04),"severe":(.32,0.)}
MODES={"private":("private",40),
       "inherited":("inherited",40),"pooled":("pooled",40)}
HORIZON=500
SEEDS=tuple(range(1,21))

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
                        summer_regrowth=before.get("energy_regrown",0)-initial.get("energy_regrown",0),
                        winter_regrowth=after.get("energy_regrown",0)-before.get("energy_regrown",0),
                        winter_withdrawals=after.get("storage_withdrawn",0)-before.get("storage_withdrawn",0)))
    return out

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--baseline-root",type=Path,required=True,help="Version_007 or alife_v007 directory")
    p.add_argument("--scenario",choices=SCENARIOS,required=True)
    a=p.parse_args()
    high,low=SCENARIOS[a.scenario]
    a.out.mkdir(parents=True,exist_ok=False)
    rows,series,annual,traj,paired=[],[],[],[],[]
    path=a.baseline_root/("comparison_"+a.scenario)
    manifest=json.loads((path/"manifest.json").read_text())
    assert manifest["version"]=="0.7.0" and manifest["scenario"]==a.scenario
    assert manifest["steps"]==HORIZON and manifest["seeds"]==list(SEEDS) and manifest["strategies"]==list(TREATMENTS)
    assert manifest["season_length"]==SEASON_LENGTH and (manifest["high"],manifest["low"])==(high,low)
    for k,v in manifest["base_config"].items():assert asdict(Config()).get(k)==v,(k,v)
    for mode,x in MODES.items():assert list(x)==manifest["modes"][mode]
    hashes={f:hashlib.sha256((path/f).read_bytes()).hexdigest()
            for f in ("manifest.json","summary.csv","population_trajectories.csv.gz","timeseries.csv.gz","annual.csv.gz")}
    base_rows={(r["storage"],int(r["seed"]),r["strategy"]):r for r in read_rows(path/"summary.csv")}
    base_traj={(r["storage"],int(r["seed"]),r["strategy"]):r for r in read_rows(path/"population_trajectories.csv.gz")}
    base_samples={(r["storage"],int(r["seed"]),r["strategy"],int(r["tick"])):r for r in read_rows(path/"timeseries.csv.gz")}
    base_annual={(r["storage"],int(r["seed"]),r["strategy"],int(r["year"])):r for r in read_rows(path/"annual.csv.gz")}
    assert len(base_rows)==len(base_traj)==400
    verified=0
    for mode,(storage_mode,capacity) in MODES.items():
        for seed in SEEDS:
            for strategy in TREATMENTS:
                key=(mode,seed,strategy);control=base_rows[key];control_traj=base_traj[key]
                args=dict(strategy=strategy,storage_mode=storage_mode,storage_capacity=capacity,
                          season_length=SEASON_LENGTH,season_high=high,season_low=low)
                if seed==SEEDS[0]:
                    r=simulate(Config(**args),seed,HORIZON,1,verify=True)
                    for v in r["history"]:
                        assert str(v["population"])==control_traj[str(v["tick"])]
                        sample=base_samples.get((*key,v["tick"]))
                        if sample:
                            assert all(value==("" if v[k] is None else str(v[k])) for k,value in sample.items() if k in v)
                    verified+=1
                for policy in ("fixed","seasonal"):
                    c=Config(**args,reserve_policy=policy)
                    r=simulate(c,seed,HORIZON,1,verify=True);h=r["history"];cyc=cycles(h)
                    meta=dict(scenario=a.scenario,storage=mode,policy=policy,seed=seed,strategy=strategy)
                    rows.append(dict(**meta,survived_horizon=r["survived_horizon"],extinction_tick=r["extinction_tick"],
                        observed_survival_ticks=r["extinction_tick"] if r["extinction_tick"] is not None else HORIZON,
                        winters_survived=sum(v["winter_survived"] for v in cyc),
                        summer_recoveries=sum(v["next_summer_recovered"] is True for v in cyc),
                        mean_pre_winter_store=mean(v["pre_winter_store"] for v in cyc),
                        mean_winter_end_store=mean(v["winter_end_store"] for v in cyc),
                        mean_winter_minimum=mean(v["winter_minimum"] for v in cyc),**h[-1]))
                    annual.extend(dict(**meta,**v,control_winter_end_population=int(base_annual[(*key,v["year"])]["winter_end_population"]),
                        control_winter_survived=base_annual[(*key,v["year"])]["winter_survived"]) for v in cyc)
                    paired.append(dict(**meta,control_survived_horizon=control["survived_horizon"],
                        survival_delta=int(r["survived_horizon"])-int(control["survived_horizon"]=="True"),
                        final_population_delta=h[-1]["population"]-int(control["population"]),
                        population_tick_delta=sum(v["population"]-int(control_traj[str(v["tick"])]) for v in h),
                        regrowth_delta=h[-1]["energy_regrown"]-int(control["energy_regrown"]),
                        winters_survived_delta=sum(v["winter_survived"] for v in cyc)-int(control["winters_survived"])))
                    series.extend(dict(**meta,**v) for v in h if v["tick"]%25==0)
                    traj.append(dict(**meta,**{str(v["tick"]):v["population"] for v in h}))
        print(a.scenario,mode,": 200 runs complete",flush=True)
    for name,data in (("summary.csv",rows),("timeseries.csv",series),("annual.csv",annual),("paired_deltas.csv",paired),("population_trajectories.csv",traj)):
        write_csv(a.out/name,data)
    aggregate=[]
    for mode in MODES:
        for policy in ("fixed","seasonal"):
            for strategy in TREATMENTS:
                g=[r for r in rows if r["storage"]==mode and r["strategy"]==strategy and r["policy"]==policy]
                pairs=[r for r in paired if r["storage"]==mode and r["strategy"]==strategy and r["policy"]==policy]
                aggregate.append(dict(scenario=a.scenario,storage=mode,policy=policy,strategy=strategy,runs=len(g),
                    baseline_survived=sum(r["control_survived_horizon"]=="True" for r in pairs),
                    surviving=sum(r["survived_horizon"] for r in g),
                    extra_survivals=sum(r["survival_delta"]==1 for r in pairs),lost_survivals=sum(r["survival_delta"]==-1 for r in pairs),
                    mean_winters_survived=mean(r["winters_survived"] for r in g),
                    mean_summer_recoveries=mean(r["summer_recoveries"] for r in g),
                    mean_final_population=mean(r["population"] for r in g),
                    mean_pre_winter_store=mean(r["mean_pre_winter_store"] for r in g),
                    mean_winter_end_store=mean(r["mean_winter_end_store"] for r in g),
                    mean_winter_minimum=mean(r["mean_winter_minimum"] for r in g),
                    mean_protection_limited=mean(r["protection_limited_requests"] for r in g),
                    mean_protection_withheld=mean(r["protection_withheld_energy"] for r in g),
                    mean_emergency_release=mean(r["emergency_release_energy"] for r in g),
                    mean_observed_survival_ticks=mean(r["observed_survival_ticks"] for r in g),
                    mean_regrowth=mean(r["energy_regrown"] for r in g),
                    mean_regrowth_delta=mean(r["regrowth_delta"] for r in pairs),
                    mean_population_tick_delta=mean(r["population_tick_delta"] for r in pairs)))
    write_csv(a.out/"aggregate.csv",aggregate)
    (a.out/"manifest.json").write_text(json.dumps(dict(version=VERSION,scenario=a.scenario,
        base_config=asdict(Config()),season_length=SEASON_LENGTH,high=high,low=low,mean_probability=.16,
        modes=MODES,policies=["fixed","seasonal"],protected_per_person=10,seeds=SEEDS,strategies=TREATMENTS,steps=HORIZON,
        baseline_hashes=hashes,verified_reactive_controls=verified,verified_each_tick=True,sample_every=25),indent=2)+"\n")
if __name__=="__main__":main()
