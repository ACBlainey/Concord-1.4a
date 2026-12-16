"""Matched disruption experiment; no dependencies; preserve all seed results."""
import argparse, csv, json, statistics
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

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--runs",type=int,default=20)
    p.add_argument("--seed",type=int,default=1)
    p.add_argument("--steps",type=int,default=500)
    p.add_argument("--sample-every",type=int,default=25)
    a=p.parse_args()
    if a.runs<1 or a.sample_every<1 or a.steps<=SHOCK_START+100:
        p.error("positive runs/sample-every and steps > 250 required")
    a.out.mkdir(parents=True,exist_ok=False)
    rows,series,paired,trajectories=[],[],[],[]
    controls={}
    for scenario,(duration,rate) in SCENARIOS.items():
        # Control summary metrics use a virtual 100-tick window, with
        # additional matched-duration controls computed for each contrast.
        window=duration or 100
        for seed in range(a.seed,a.seed+a.runs):
            for strategy in TREATMENTS:
                c=Config(strategy=strategy,shock_start=SHOCK_START,shock_duration=duration,shock_regrowth=rate)
                r=simulate(c,seed,a.steps,1,verify=True)
                h=r["history"]
                m=measures(h,SHOCK_START,window)
                if scenario=="control":
                    controls[seed,strategy] = h
                else:
                    control=controls[seed,strategy]
                    # Baseline states must be identical before exposure.
                    for v,w in zip(h[:SHOCK_START+1],control[:SHOCK_START+1]):
                        assert all(v[k]==w[k] for k in v if k!="phase")
                    cm=measures(control,SHOCK_START,window)
                    paired.append(dict(scenario=scenario,seed=seed,strategy=strategy,
                        end_population_delta=m["end_population"]-cm["end_population"],
                        minimum_population_delta=m["minimum_population"]-cm["minimum_population"],
                        final_population_delta=h[-1]["population"]-control[-1]["population"],
                        survival_delta=int(r["survived_horizon"])-int(control[-1]["population"]>0),
                        population_tick_delta=sum(v["population"]-w["population"] for v,w in zip(h[SHOCK_START+1:],control[SHOCK_START+1:]))))
                rows.append(dict(scenario=scenario,shock_duration=duration,shock_regrowth=rate,seed=seed,strategy=strategy,
                    survived_horizon=r["survived_horizon"],extinction_tick=r["extinction_tick"],
                    observed_survival_ticks=r["extinction_tick"] if r["extinction_tick"] is not None else a.steps,
                    **m,**h[-1]))
                series.extend(dict(scenario=scenario,seed=seed,strategy=strategy,**v) for v in h
                              if v["tick"] % a.sample_every==0 or v["tick"] in (SHOCK_START,SHOCK_START+window,a.steps))
                trajectories.append(dict(scenario=scenario,seed=seed,strategy=strategy,
                    **{str(v["tick"]):v["population"] for v in h}))
        print(f"{scenario}: {a.runs*len(TREATMENTS)} runs complete",flush=True)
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
    (a.out/"manifest.json").write_text(json.dumps(dict(version=VERSION,base_config=asdict(Config()),
        scenarios=SCENARIOS,shock_start=SHOCK_START,control_virtual_window=100,strategies=TREATMENTS,
        seeds=list(range(a.seed,a.seed+a.runs)),steps=a.steps,sample_every=a.sample_every,
        verified_each_tick=True, exact_population_trajectories=True),indent=2)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()
