"""Hybrid reserves across contribution rates, with matched Version 007 private/pooled endpoints."""
import argparse, csv, gzip, hashlib, json, statistics
from dataclasses import asdict
from pathlib import Path
from model import Config, simulate, VERSION, TREATMENTS

SEASON_LENGTH=50
# Fixed before running: same mean renewal opportunity .16 per cell/tick as controls.
SCENARIOS={"moderate":(.28,.04),"severe":(.32,0.)}
HORIZON=500
SEEDS=tuple(range(1,21))
RATES=(0,10,20,40,60,100)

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
    path=a.baseline_root/("comparison_"+a.scenario)
    manifest=json.loads((path/"manifest.json").read_text())
    assert manifest["version"]=="0.7.0" and manifest["scenario"]==a.scenario and manifest["steps"]==HORIZON
    assert manifest["seeds"]==list(SEEDS) and manifest["strategies"]==list(TREATMENTS)
    assert manifest["season_length"]==SEASON_LENGTH and (manifest["high"],manifest["low"])==(high,low)
    for k,v in manifest["base_config"].items():assert asdict(Config()).get(k)==v,(k,v)
    hashes={f:hashlib.sha256((path/f).read_bytes()).hexdigest()
            for f in ("manifest.json","summary.csv","population_trajectories.csv.gz","timeseries.csv.gz","annual.csv.gz")}
    base_traj={(r["storage"],int(r["seed"]),r["strategy"]):r for r in read_rows(path/"population_trajectories.csv.gz")}
    base_samples={(r["storage"],int(r["seed"]),r["strategy"],int(r["tick"])):r for r in read_rows(path/"timeseries.csv.gz")}
    rows,series,annual,traj,founders,paired=[],[],[],[],[],[]
    zero={};verified=0
    for rate in RATES:
        for seed in SEEDS:
            for strategy in TREATMENTS:
                args=dict(strategy=strategy,storage_mode="hybrid",storage_capacity=40,contribution_pct=rate,
                          season_length=SEASON_LENGTH,season_high=high,season_low=low)
                r=simulate(Config(**args),seed,HORIZON,1,verify=True)
                h=r["history"];cyc=cycles(h);f=r["founders"]
                key=(seed,strategy)
                if rate in (0,100):
                    archive_key=("private" if rate==0 else "pooled",seed,strategy);t=base_traj[archive_key]
                    for v in h:
                        assert str(v["population"])==t[str(v["tick"])]
                        sample=base_samples.get((*archive_key,v["tick"]))
                        if sample:
                            assert all(value==("" if v[k] is None else str(v[k])) for k,value in sample.items() if k in v), (rate,key,v["tick"])
                    verified+=1
                signature=[tuple(x[k] for k in ("id","x","y","strategy","initial_local_food","low_opportunity")) for x in f]
                if rate==0:zero[key]=(h,f,signature)
                z,zf,zsig=zero[key]
                assert signature==zsig
                meta=dict(scenario=a.scenario,contribution_pct=rate,seed=seed,strategy=strategy)
                lowf=[x for x in f if x["low_opportunity"]];other=[x for x in f if not x["low_opportunity"]]
                assert len(lowf)==15 and len(other)==45
                def alive75(xs):return sum(x["death_tick"] is None or x["death_tick"]>75 for x in xs)
                def starved(xs):return sum(x["death_cause"]=="starvation" for x in xs)
                counts=dict(low_founders=len(lowf),other_founders=len(other),
                    low_alive75=alive75(lowf),other_alive75=alive75(other),
                    low_starved=starved(lowf),other_starved=starved(other),
                    low_mean_lifespan=mean(x["age"] for x in lowf),other_mean_lifespan=mean(x["age"] for x in other),
                    low_mean_collective_received=mean(x["collective_received"] for x in lowf),
                    other_mean_collective_received=mean(x["collective_received"] for x in other),
                    low_mean_collective_contributed=mean(x["collective_contributed"] for x in lowf),
                    other_mean_collective_contributed=mean(x["collective_contributed"] for x in other))
                rows.append(dict(**meta,survived_horizon=r["survived_horizon"],extinction_tick=r["extinction_tick"],
                     observed_survival_ticks=r["extinction_tick"] if r["extinction_tick"] is not None else HORIZON,
                     winters_survived=sum(v["winter_survived"] for v in cyc),
                     summer_recoveries=sum(v["next_summer_recovered"] is True for v in cyc),
                     mean_pre_winter_store=mean(v["pre_winter_store"] for v in cyc),
                     mean_winter_end_store=mean(v["winter_end_store"] for v in cyc),
                     **counts,**h[-1]))
                annual.extend(dict(**meta,**v) for v in cyc)
                paired.append(dict(**meta, survival_delta=int(r["survived_horizon"])-int(z[-1]["population"]>0),
                     final_population_delta=h[-1]["population"]-z[-1]["population"],
                     population_tick_delta=sum(v["population"]-w["population"] for v,w in zip(h,z)),
                     low_alive75_delta=counts["low_alive75"]-alive75([x for x in zf if x["low_opportunity"]]),
                     other_alive75_delta=counts["other_alive75"]-alive75([x for x in zf if not x["low_opportunity"]])))
                # Use distinct field name for founder's own direct strategy.
                founders.extend(dict(**meta,**{("founder_strategy" if k=="strategy" else k):v for k,v in x.items()}) for x in f)
                series.extend(dict(**meta,**v) for v in h if v["tick"]%25==0)
                traj.append(dict(**meta,**{str(v["tick"]):v["population"] for v in h}))
        print(a.scenario,rate,": 100 runs complete",flush=True)
    for name,data in (("summary.csv",rows),("timeseries.csv",series),("annual.csv",annual),("paired_deltas.csv",paired),
                      ("population_trajectories.csv",traj),("founders.csv",founders)):
        write_csv(a.out/name,data)
    aggregate=[]
    for rate in RATES:
        for strategy in TREATMENTS:
            g=[r for r in rows if r["contribution_pct"]==rate and r["strategy"]==strategy]
            pairs=[r for r in paired if r["contribution_pct"]==rate and r["strategy"]==strategy]
            aggregate.append(dict(scenario=a.scenario,contribution_pct=rate,strategy=strategy,runs=len(g),
                surviving=sum(r["survived_horizon"] for r in g),
                mean_final_population=mean(r["population"] for r in g),
                mean_winters_survived=mean(r["winters_survived"] for r in g),
                mean_summer_recoveries=mean(r["summer_recoveries"] for r in g),
                mean_pre_winter_store=mean(r["mean_pre_winter_store"] for r in g),
                mean_winter_end_store=mean(r["mean_winter_end_store"] for r in g),
                mean_pool_deposited=mean(r["pool_deposited"] for r in g),
                mean_pool_withdrawn=mean(r["pool_withdrawn"] for r in g),
                mean_total_deposited=mean(r["storage_deposited"] for r in g),
                low_alive75=sum(r["low_alive75"] for r in g),other_alive75=sum(r["other_alive75"] for r in g),
                low_founders=sum(r["low_founders"] for r in g),other_founders=sum(r["other_founders"] for r in g),
                low_starved=sum(r["low_starved"] for r in g),other_starved=sum(r["other_starved"] for r in g),
                low_mean_lifespan=mean(r["low_mean_lifespan"] for r in g),other_mean_lifespan=mean(r["other_mean_lifespan"] for r in g),
                low_mean_collective_received=mean(r["low_mean_collective_received"] for r in g),
                other_mean_collective_received=mean(r["other_mean_collective_received"] for r in g),
                low_mean_collective_contributed=mean(r["low_mean_collective_contributed"] for r in g),
                other_mean_collective_contributed=mean(r["other_mean_collective_contributed"] for r in g),
                mean_population_tick_delta=mean(r["population_tick_delta"] for r in pairs),
                extra_survivals=sum(r["survival_delta"]==1 for r in pairs),lost_survivals=sum(r["survival_delta"]==-1 for r in pairs)))
    write_csv(a.out/"aggregate.csv",aggregate)
    (a.out/"manifest.json").write_text(json.dumps(dict(version=VERSION,scenario=a.scenario,
        base_config=asdict(Config()),season_length=SEASON_LENGTH,high=high,low=low,
        rates=RATES,seeds=SEEDS,strategies=TREATMENTS,steps=HORIZON,baseline_hashes=hashes,
        verified_endpoints=verified,verified_each_tick=True,sample_every=25,
        low_cohort="lowest 15 founders ranked by mean initial food own+orthogonal cells, ID tie-break"),indent=2)+"\n")
if __name__=="__main__":main()
