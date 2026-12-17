"""Matched reliability contrasts against the archived faithful/sham/personal controls."""
import argparse,csv,statistics
from pathlib import Path
from itertools import product
def read(p):
    with p.open(newline="") as f:return list(csv.DictReader(f))
def write(p,rows):
    with p.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
    p=argparse.ArgumentParser();p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--baseline-root",type=Path,required=True);a=p.parse_args()
    out=[];pairs=[]
    errors=("noise","inflate","deflate")
    contrasts=[(f"{kind}_{err}",base) for kind in ("raw","regional") for err in errors
               for base in (f"{kind}_costly","sham_costly","personal")]
    contrasts += [(f"{kind}_{err}",f"{kind}_noise") for kind in ("raw","regional") for err in ("inflate","deflate")]
    contrasts += [(f"regional_{err}",f"raw_{err}") for err in errors]
    contrasts += [(t,b) for t in ("raw_costly","regional_costly") for b in ("sham_costly","personal")]
    for sc,st in product(("fine","broad"),("independent","sharing")):
        d=f"comparison_{sc}_12_{st}"
        new={(x["information_treatment"],int(x["seed"])):x for x in read(a.root/d/"summary.csv")}
        old={(x["information_treatment"],int(x["seed"])):x for x in read(a.baseline_root/d/"summary.csv")}
        assert len(new)==len(old)==120 and not (new.keys()&old.keys())
        r={**old,**new}
        for t,b in contrasts:
            def n(x,k):return int(x[k]=="True") if k=="survived_horizon" else float(x[k])
            def delta(k,i):return n(r[t,i],k)-n(r[b,i],k)
            def diffs(k):return [delta(k,i) for i in range(1,21)]
            pop=diffs("population_ticks")
            base=statistics.mean(n(r[b,i],"population_ticks") for i in range(1,21))
            out.append(dict(scale=sc,strategy=st,treatment=t,comparator=b,mean_delta=statistics.mean(pop),
                pct_delta=100*statistics.mean(pop)/base,sd_paired=statistics.stdev(pop),
                positive_pairs=sum(x>0 for x in pop),negative_pairs=sum(x<0 for x in pop),zero_pairs=sum(x==0 for x in pop),
                harvest_delta=statistics.mean(diffs("energy_eaten")),final_population_delta=statistics.mean(diffs("population")),
                message_energy_delta=statistics.mean(diffs("message_energy")),survival_delta=sum(diffs("survived_horizon")),
                remote_plan_delta=statistics.mean(diffs("remote_plans_started")),
                remote_region_entry_delta=statistics.mean(diffs("region_remote_entries")),
                remote_region_completion_delta=statistics.mean(diffs("region_remote_completions"))))
            for i in range(1,21):
                pairs.append(dict(scale=sc,strategy=st,treatment=t,comparator=b,seed=i,
                    population_tick_delta=delta("population_ticks",i),harvest_delta=delta("energy_eaten",i),
                    final_population_delta=delta("population",i),message_energy_delta=delta("message_energy",i),
                    survival_delta=delta("survived_horizon",i),remote_plan_delta=delta("remote_plans_started",i)))
    write(a.root/"integrity_contrasts.csv",out);write(a.root/"integrity_pairs.csv",pairs)
    print(f"{len(out)} contrasts; {len(pairs)} seed-matched differences.")
if __name__=="__main__":main()
