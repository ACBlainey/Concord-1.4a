"""Aggregate matched opportunity contrasts and architecture interaction."""
import csv,statistics as st
from pathlib import Path
from itertools import product
def read(p):
    with open(p,newline="") as f:return list(csv.DictReader(f))
def write(p,rows):
    with open(p,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
    allrows=[];pairs=[];interactions=[]
    for sc,ss in product(("fine","broad"),("independent","sharing")):
        p=Path(f"comparison_{sc}_12_{ss}")
        allrows+=read(p/"aggregate.csv");pairs+=read(p/"paired_deltas.csv")
        data={(r["information_treatment"],int(r["seed"])):r for r in read(p/"summary.csv")}
        for policy,base in (("shared","local"),("committed","local"),("committed","shared")):
            for seed in range(1,21):
                def delta(ecology,key):return int(data[f"{ecology}_{policy}",seed][key])-int(data[f"{ecology}_{base}",seed][key])
                interactions.append(dict(scale=sc,strategy=ss,treatment=policy,comparator=base,seed=seed,
                    recovery_interaction=delta("concentrated","opportunity_recovered")-delta("dispersed","opportunity_recovered"),
                    population_interaction=delta("concentrated","population_ticks")-delta("dispersed","population_ticks")))
    write("opportunity_strata.csv",allrows);write("opportunity_pairs.csv",pairs);write("opportunity_interactions.csv",interactions)
    report=[]
    fields=("mean_population_ticks","pct_delta","mean_recovered","mean_recovered_delta","recovered_fraction","expired_fraction",
            "residual_fraction","multi_pulse_fraction","mean_multi_site_ticks","mean_multi_pulse_ticks","mean_actions","mean_remote_actions",
            "mean_harvest_actions","mean_reports_received","mean_reports_used","mean_commitments","mean_ordinary_harvest","mean_total_harvest")
    for label,base in dict.fromkeys((r["treatment"],r["comparator"]) for r in allrows):
        rows=[r for r in allrows if r["treatment"]==label and r["comparator"]==base]
        v={k:st.mean(float(r[k]) for r in rows) for k in fields}
        out=dict(treatment=label,comparator=base,**v,positive=sum(int(r["positive"]) for r in rows),
                 negative=sum(int(r["negative"]) for r in rows),recovered_positive=sum(int(r["recovered_positive"]) for r in rows),
                 surviving=sum(int(r["surviving"]) for r in rows))
        report.append(out)
        print(label,base,{k:round(v[k],3) for k in fields}, "pop pairs",out["positive"],out["negative"],"recov pos",out["recovered_positive"],"surv",out["surviving"])
    write("opportunity_contrasts.csv",report)
    for mode,base in (("shared","local"),("committed","local"),("committed","shared")):
        g=[r for r in interactions if r["treatment"]==mode and r["comparator"]==base]
        print("interaction",mode,base,st.mean(r["recovery_interaction"] for r in g),st.mean(r["population_interaction"] for r in g))
if __name__=="__main__":main()
