"""Matched exploratory comparison, no dependencies; output directories are immutable by default."""
import argparse, csv, json, statistics
from pathlib import Path
from dataclasses import asdict
from model import Config, simulate, VERSION, TREATMENTS

REGIMES = {"scarce": 0.08, "reference": 0.16, "abundant": 0.24}
STRATEGIES = TREATMENTS


def write_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--runs",type=int,default=20)
    p.add_argument("--seed",type=int,default=1)
    p.add_argument("--steps",type=int,default=500)
    p.add_argument("--sample-every",type=int,default=25)
    a=p.parse_args()
    if a.runs<1 or a.steps<1 or a.sample_every<1: p.error("require positive runs, steps and sample-every")
    a.out.mkdir(parents=True,exist_ok=False)
    rows,series=[],[]
    for regime,regrowth in REGIMES.items():
        for seed in range(a.seed,a.seed+a.runs):
            for strategy in STRATEGIES:
                c=Config(regrowth=regrowth,strategy=strategy)
                r=simulate(c,seed,a.steps,a.sample_every,verify=True)
                rows.append(dict(regime=regime,regrowth=regrowth,strategy=strategy,seed=seed,
                    survived_horizon=r["survived_horizon"],extinction_tick=r["extinction_tick"],
                    observed_survival_ticks=r["extinction_tick"] if r["extinction_tick"] is not None else a.steps,
                    peak_population=r["peak_population"],**r["history"][-1]))
                series.extend(dict(regime=regime,strategy=strategy,seed=seed,**s) for s in r["history"])
        print(f"{regime}: {a.runs*len(STRATEGIES)} runs complete",flush=True)
    write_csv(a.out/"summary.csv",rows)
    write_csv(a.out/"timeseries.csv",series)
    paired=[]
    lookup={(r["regime"],r["seed"],r["strategy"]):r for r in rows}
    for regime in REGIMES:
        for seed in range(a.seed,a.seed+a.runs):
            control=lookup[regime,seed,"independent"]
            for strategy in STRATEGIES[1:]:
                tr=lookup[regime,seed,strategy]
                paired.append(dict(regime=regime,seed=seed,strategy=strategy,
                    survival_tick_delta=tr["observed_survival_ticks"]-control["observed_survival_ticks"],
                    final_population_delta=tr["population"]-control["population"],
                    survival_indicator_delta=int(tr["survived_horizon"])-int(control["survived_horizon"])))
    for regime in REGIMES:
        for seed in range(a.seed, a.seed+a.runs):
            for treatment, reference in (("reciprocal","sharing"),("mixed_reciprocal","mixed")):
                tr=lookup[regime,seed,treatment]
                control=lookup[regime,seed,reference]
                paired.append(dict(regime=regime,seed=seed,strategy=treatment+"_vs_"+reference,
                    survival_tick_delta=tr["observed_survival_ticks"]-control["observed_survival_ticks"],
                    final_population_delta=tr["population"]-control["population"],
                    survival_indicator_delta=int(tr["survived_horizon"])-int(control["survived_horizon"])))
    write_csv(a.out/"paired_deltas.csv",paired)
    aggregate=[]
    for regime in REGIMES:
        for strategy in STRATEGIES:
            group=[r for r in rows if r["regime"]==regime and r["strategy"]==strategy]
            lifespan=[r["mean_completed_lifespan"] for r in group if r["mean_completed_lifespan"] is not None]
            aggregate.append(dict(regime=regime,strategy=strategy,runs=len(group),
                  surviving=sum(r["survived_horizon"] for r in group),
                  mean_observed_survival_ticks=statistics.mean(r["observed_survival_ticks"] for r in group),
                  mean_final_population=statistics.mean(r["population"] for r in group),
                  mean_completed_lifespan=statistics.mean(lifespan) if lifespan else None,
                  mean_transfers=statistics.mean(r["transfer_count"] for r in group),
                  mean_sharing_population=statistics.mean(r["sharing_population"] for r in group),
                  mean_independent_population=statistics.mean(r["independent_population"] for r in group),
                  mean_reciprocal_population=statistics.mean(r["reciprocal_population"] for r in group),
                  mean_repaid_energy=statistics.mean(r["repaid_energy"] for r in group),
                  mean_reciprocal_energy_given=statistics.mean(r["from_reciprocal"] for r in group),
                  mean_blocked_turns=statistics.mean(r["blocked_turns"] for r in group)))
    write_csv(a.out/"aggregate.csv",aggregate)
    (a.out/"manifest.json").write_text(json.dumps(dict(version=VERSION,base_config=asdict(Config()),
        regimes=REGIMES,strategies=STRATEGIES,seeds=list(range(a.seed,a.seed+a.runs)),steps=a.steps,
        sample_every=a.sample_every,verified_each_tick=True),indent=2)+"\n",encoding="utf-8")

if __name__=="__main__":
    main()
