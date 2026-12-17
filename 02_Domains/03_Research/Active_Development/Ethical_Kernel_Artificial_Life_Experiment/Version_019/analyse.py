"""Aggregate across equally sized strata; retain direct source-vs-pooled comparison."""
import csv,statistics as st
from pathlib import Path
from itertools import product
def read(p):
    with open(p,newline="") as f:return list(csv.DictReader(f))
def write(p,rows):
    with open(p,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
    allrows=[];direct=[];pairs=[]
    for scale,strategy in product(("fine","broad"),("independent","sharing")):
        p=Path(f"comparison_{scale}_12_{strategy}")
        agg=read(p/"aggregate.csv");allrows.extend(agg)
        r={(x["information_treatment"],int(x["seed"])):x for x in read(p/"summary.csv")}
        ds=[];base=[]
        for seed in range(1,21):
            a,b=r["mixed_source",seed],r["mixed_pooled",seed]
            delta=int(a["population_ticks"])-int(b["population_ticks"]);ds.append(delta);base.append(int(b["population_ticks"]))
            pairs.append(dict(scale=scale,strategy=strategy,seed=seed,population_ticks_delta=delta,
                remote_plan_delta=int(a["remote_plans_started"])-int(b["remote_plans_started"]),
                harvest_delta=int(a["energy_eaten"])-int(b["energy_eaten"])))
        direct.append(dict(scale=scale,strategy=strategy,mean_delta=st.mean(ds),pct_delta=100*st.mean(ds)/st.mean(base),
                           sd_paired=st.stdev(ds),positive=sum(x>0 for x in ds),negative=sum(x<0 for x in ds)))
    write("calibration_strata.csv",allrows);write("source_vs_pooled.csv",direct);write("source_vs_pooled_pairs.csv",pairs)
    for label in dict.fromkeys(r["treatment"] for r in allrows):
        rows=[r for r in allrows if r["treatment"]==label]
        def avg(k):
            vals=[float(r[k]) for r in rows if r[k]!=""]
            return round(st.mean(vals),4) if vals else None
        print(label,{k:avg(k) for k in ("mean_population_ticks","pct_delta","mean_remote_plans","mean_verifications","verified_fraction",
                 "faithful_mean_residual","inflate_mean_residual","pooled_or_source_coverage","source_coverage","signed_correction","mean_message_energy")},
              "pairs",sum(int(r["positive"]) for r in rows),sum(int(r["negative"]) for r in rows),"survivors",sum(int(r["surviving"]) for r in rows))
    print("source vs pooled",st.mean(x["pct_delta"] for x in direct),sum(x["positive"] for x in direct),sum(x["negative"] for x in direct))
if __name__=="__main__":main()
