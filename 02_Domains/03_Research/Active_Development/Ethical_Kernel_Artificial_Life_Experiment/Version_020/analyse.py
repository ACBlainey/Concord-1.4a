"""Collect stratum-averaged descriptive contrasts and exact matched differences."""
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
    write("coordination_strata.csv",allrows);write("coordination_pairs.csv",pairs)
    for label,base in dict.fromkeys((r["treatment"],r["comparator"]) for r in allrows):
        rows=[r for r in allrows if r["treatment"]==label and r["comparator"]==base]
        def avg(k):
            vals=[float(r[k]) for r in rows if r[k]!=""]
            return round(st.mean(vals),4) if vals else None
        print(label,base,{k:avg(k) for k in ("mean_population_ticks","pct_delta","mean_harvest","mean_remote_plans",
            "mean_message_energy","mean_groups_formed","mean_coordination_energy","mean_group_actions","participant_action_fraction",
            "mean_group_overrides","overlap_fraction","unique_fraction","harvest_per_local_action","duration_ended_groups")},
            "pairs",sum(int(r["positive"]) for r in rows),sum(int(r["negative"]) for r in rows),
            "survivors",sum(int(r["surviving"]) for r in rows))
if __name__=="__main__":main()
