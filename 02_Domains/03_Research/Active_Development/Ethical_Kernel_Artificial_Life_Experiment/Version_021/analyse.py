"""Collect stratum contrasts, matched differences, and a factorial price table."""
import csv,statistics as st
from pathlib import Path
from itertools import product
def read(p):
    with open(p,newline="") as f:return list(csv.DictReader(f))
def write(p,rows):
    with open(p,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
    allrows=[];pairs=[]
    for sc,ss in product(("fine","broad"),("independent","sharing")):
        p=Path(f"comparison_{sc}_12_{ss}")
        allrows+=read(p/"aggregate.csv");pairs+=read(p/"paired_deltas.csv")
    write("cost_strata.csv",allrows);write("cost_pairs.csv",pairs)
    report=[]
    for label,base in dict.fromkeys((r["treatment"],r["comparator"]) for r in allrows):
        rows=[r for r in allrows if r["treatment"]==label and r["comparator"]==base]
        def avg(k):
            vals=[float(r[k]) for r in rows if r[k]!=""]
            return st.mean(vals) if vals else None
        out=dict(treatment=label,comparator=base,
            **{k:avg(k) for k in ("mean_population_ticks","pct_delta","mean_harvest","mean_remote_plans","mean_message_energy",
            "effective_price","mean_groups_formed","mean_renewals","mean_coordination_energy","mean_group_actions",
            "participant_action_fraction","mean_group_overrides","overlap_fraction","unique_fraction","harvest_per_local_action","duration_ended_groups")},
            positive=sum(int(r["positive"]) for r in rows),negative=sum(int(r["negative"]) for r in rows),
            surviving=sum(int(r["surviving"]) for r in rows))
        report.append(out)
        print(label,base,"pop",round(out["mean_population_ticks"],1),"pct",round(out["pct_delta"],3),
            "message",round(out["mean_message_energy"],1),"price",round(out["effective_price"] or 0,4),
            "group",round(out["mean_groups_formed"],1),"renew",round(out["mean_renewals"],1),
            "coord",round(out["mean_coordination_energy"],1),"duration",round(out["duration_ended_groups"] or 0,2),
            "pairs",out["positive"],out["negative"],"survived",out["surviving"])
    write("cost_contrasts.csv",report)
if __name__=="__main__":main()
