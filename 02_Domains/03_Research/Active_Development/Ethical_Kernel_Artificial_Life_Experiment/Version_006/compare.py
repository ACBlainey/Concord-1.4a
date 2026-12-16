"""Compare inherited private or pooled reserves against archived Version 005 private baseline."""
import argparse, csv, json, statistics, gzip, hashlib
from pathlib import Path
from dataclasses import asdict
from model import Config, simulate, VERSION, TREATMENTS

SHOCK_START = 150
# Declared design before running: 75% regrowth reduction and complete cessation,
# crossed with 50 or 100 ticks. No-shock control shares the same initial state.
SCENARIOS = {"control": (0, .16), "reduced_50": (50, .04),
             "reduced_100": (100, .04), "zero_50": (50, 0.),
             "zero_100": (100, 0.)}

def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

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

def mean(values):
    vals=[v for v in values if v is not None]
    return statistics.mean(vals) if vals else None

def read_rows(path):
    opener=gzip.open if path.suffix==".gz" else open
    with opener(path,"rt",newline="",encoding="utf-8") as f:
        return list(csv.DictReader(f))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--baseline",type=Path,required=True,help="Version 005 comparison_001 directory")
    p.add_argument("--mode",choices=("inherited","pooled"),required=True)
    a=p.parse_args()
    manifest=json.loads((a.baseline/"manifest.json").read_text())
    if (manifest["version"]!="0.5.0" or manifest["shock_start"]!=SHOCK_START or
            manifest["scenarios"]!={k:list(v) for k,v in SCENARIOS.items()} or
            manifest["strategies"]!=list(TREATMENTS) or manifest["steps"]!=500):
        p.error("incompatible Version 005 baseline")
    for key,value in manifest["base_config"].items():
        if asdict(Config(storage_capacity=40)).get(key)!=value:
            p.error("incompatible baseline config: "+key)
    seeds=manifest["seeds"]
    a.steps=manifest["steps"]; a.sample_every=manifest["sample_every"]
    files=["manifest.json","summary.csv","population_trajectories.csv.gz","timeseries.csv.gz"]
    hashes={f:hashlib.sha256((a.baseline/f).read_bytes()).hexdigest() for f in files}
    baseline={(r["scenario"],int(r["seed"]),r["strategy"]):r for r in read_rows(a.baseline/"summary.csv")}
    trajectories0={(r["scenario"],int(r["seed"]),r["strategy"]):r for r in read_rows(a.baseline/"population_trajectories.csv.gz")}
    samples0={(r["scenario"],int(r["seed"]),r["strategy"],int(r["tick"])):r for r in read_rows(a.baseline/"timeseries.csv.gz")}
    assert len(baseline)==len(trajectories0)==len(SCENARIOS)*len(TREATMENTS)*len(seeds)
    a.out.mkdir(parents=True,exist_ok=False)
    rows,series,paired,trajectories=[],[],[],[]
    verified_controls=0
    for scenario,(duration,rate) in SCENARIOS.items():
        # Control summary metrics use a virtual 100-tick window, with
        # additional matched-duration controls computed for each contrast.
        window=duration or 100
        for seed in seeds:
            for strategy in TREATMENTS:
                c=Config(strategy=strategy,shock_start=SHOCK_START,shock_duration=duration,shock_regrowth=rate,storage_capacity=40)
                key=(scenario,seed,strategy)
                control=baseline[key]
                traj=trajectories0[key]
                if seed==seeds[0]:
                    rerun=simulate(c,seed,a.steps,1,verify=True)
                    assert all(str(v["population"])==traj[str(v["tick"])] for v in rerun["history"])
                    for v in rerun["history"]:
                        sample=samples0.get((*key,v["tick"]))
                        if sample:
                            assert all(value==("" if v[k] is None else str(v[k])) for k,value in sample.items() if k in v)
                    verified_controls+=1
                c=Config(strategy=strategy,shock_start=SHOCK_START,shock_duration=duration,shock_regrowth=rate,storage_capacity=40,storage_mode=a.mode)
                r=simulate(c,seed,a.steps,1,verify=True)
                h=r["history"]
                m=measures(h,SHOCK_START,window)
                end=SHOCK_START+window
                m.update(pre_store=h[SHOCK_START]["stored_energy"],end_store=h[end]["stored_energy"],
                         window_storage_withdrawn=h[end]["storage_withdrawn"]-h[SHOCK_START]["storage_withdrawn"],
                         window_storage_deposited=h[end]["storage_deposited"]-h[SHOCK_START]["storage_deposited"],
                         pre_bequeathed=h[SHOCK_START]["bequeathed"],
                         window_storage_cost=h[end]["storage_cost"]-h[SHOCK_START]["storage_cost"])
                paired.append(dict(scenario=scenario,seed=seed,strategy=strategy,
                    pre_population_delta=m["pre_population"]-int(control["pre_population"]),
                    end_population_delta=m["end_population"]-int(control["end_population"]),
                    minimum_population_delta=m["minimum_population"]-int(control["minimum_population"]),
                    final_population_delta=h[-1]["population"]-int(control["population"]),
                    survival_delta=int(r["survived_horizon"])-int(control["survived_horizon"]=="True"),
                    recovery_delta=int(m["recovery_success"])-int(control["recovery_success"]=="True"),
                    population_tick_delta=sum(v["population"]-int(traj[str(v["tick"])]) for v in h[SHOCK_START+1:])))
                rows.append(dict(scenario=scenario,shock_duration=duration,shock_regrowth=rate,seed=seed,strategy=strategy,
                    survived_horizon=r["survived_horizon"],extinction_tick=r["extinction_tick"],
                    observed_survival_ticks=r["extinction_tick"] if r["extinction_tick"] is not None else a.steps,
                    **m,**h[-1]))
                series.extend(dict(scenario=scenario,seed=seed,strategy=strategy,**v) for v in h
                              if v["tick"] % a.sample_every==0 or v["tick"] in (SHOCK_START,SHOCK_START+window,a.steps))
                trajectories.append(dict(scenario=scenario,seed=seed,strategy=strategy,
                    **{str(v["tick"]):v["population"] for v in h}))
        print(f"{scenario}: {len(seeds)*len(TREATMENTS)} runs complete",flush=True)
    write_csv(a.out/"summary.csv",rows)
    write_csv(a.out/"timeseries.csv",series)
    write_csv(a.out/"population_trajectories.csv",trajectories)
    write_csv(a.out/"paired_deltas.csv",paired)
    aggregate=[]
    for scenario in SCENARIOS:
        for strategy in TREATMENTS:
            g=[r for r in rows if r["scenario"]==scenario and r["strategy"]==strategy]
            p=[r for r in paired if r["scenario"]==scenario and r["strategy"]==strategy]
            aggregate.append(dict(scenario=scenario,strategy=strategy,runs=len(g),
                  baseline_survived_horizon=sum(baseline[scenario,r["seed"],strategy]["survived_horizon"]=="True" for r in g),
                  baseline_recovered=sum(baseline[scenario,r["seed"],strategy]["recovery_success"]=="True" for r in g),
                  extra_survivals=sum(r["survival_delta"]==1 for r in p),
                  lost_survivals=sum(r["survival_delta"]==-1 for r in p),
                  mean_pre_store=mean(r["pre_store"] for r in g),
                  mean_end_store=mean(r["end_store"] for r in g),
                  mean_window_withdrawn=mean(r["window_storage_withdrawn"] for r in g),
                  mean_window_deposited=mean(r["window_storage_deposited"] for r in g),
                  mean_storage_cost=mean(r["storage_cost"] for r in g),
                  mean_storage_lost=mean(r["storage_lost"] for r in g),
                  mean_bequeathed=mean(r["bequeathed"] for r in g),
                  mean_pool_overflow_lost=mean(r["pool_overflow_lost"] for r in g),
                  survived_end=sum(r["shock_end_alive"] for r in g),survived_horizon=sum(r["survived_horizon"] for r in g),
                  recovered=sum(r["recovery_success"] for r in g),
                  mean_pre_population=mean(r["pre_population"] for r in g),
                  mean_end_population=mean(r["end_population"] for r in g),
                  mean_minimum_population=mean(r["minimum_population"] for r in g),
                  mean_nadir_fraction=mean(r["nadir_fraction"] for r in g),
                  mean_recovery_ticks_among_recovered=mean(r["recovered_ticks"] for r in g),
                  mean_final_population=mean(r["population"] for r in g),
                  mean_observed_survival_ticks=mean(r["observed_survival_ticks"] for r in g),
                  mean_shock_starvation_deaths=mean(r["shock_starvation_deaths"] for r in g),
                  mean_final_population_delta_vs_control=mean(r["final_population_delta"] for r in p),
                  mean_population_tick_delta_vs_control=mean(r["population_tick_delta"] for r in p)))
    write_csv(a.out/"aggregate.csv",aggregate)
    (a.out/"manifest.json").write_text(json.dumps(dict(version=VERSION,base_config=asdict(Config(storage_capacity=40,storage_mode=a.mode)), baseline_hashes=hashes, verified_private_controls=verified_controls,
        scenarios=SCENARIOS,shock_start=SHOCK_START,control_virtual_window=100,strategies=TREATMENTS,
        seeds=seeds,steps=a.steps,sample_every=a.sample_every,
        verified_each_tick=True, exact_population_trajectories=True),indent=2)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()
