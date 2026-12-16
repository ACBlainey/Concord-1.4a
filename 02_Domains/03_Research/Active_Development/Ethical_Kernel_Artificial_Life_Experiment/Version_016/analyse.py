"""Matched forward-evaluation contrasts against persistent and reactive archive controls."""
import argparse,csv,statistics
from pathlib import Path
from itertools import product
def read(p):
    with p.open(newline="") as f:return list(csv.DictReader(f))
def write(p,rows):
    with p.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def stats(d):
    return dict(mean_delta=statistics.mean(d),sd_paired=statistics.stdev(d),
                positive_pairs=sum(x>0 for x in d),negative_pairs=sum(x<0 for x in d),zero_pairs=sum(x==0 for x in d))
def main():
    p=argparse.ArgumentParser();p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--baseline-root",type=Path,required=True);p.add_argument("--reactive-root",type=Path,required=True);a=p.parse_args()
    plan=[];info=[];inter=[]
    contrasts=(("raw_free","personal"),("raw_costly","personal"),("raw_costly","sham_costly"),
               ("regional_free","personal"),("regional_costly","personal"),("regional_costly","sham_costly"),
               ("regional_free","raw_free"),("regional_costly","raw_costly"))
    for sc,st in product(("fine","broad"),("independent","sharing")):
        d=f"comparison_{sc}_12_{st}"
        modes={k:{(x["information_treatment"],int(x["seed"])):x for x in read(root/d/"summary.csv")}
               for k,root in (("reactive",a.reactive_root),("persistent",a.baseline_root),("forward",a.root))}
        assert all(len(v)==120 for v in modes.values())
        new,old=modes["forward"],modes["persistent"]
        def n(x,k):return int(x[k]=="True") if k=="survived_horizon" else float(x[k])
        def avg(d):return statistics.mean(d)
        for t in ("personal","raw_free","raw_costly","regional_free","regional_costly","sham_costly"):
            def diff(k):return [n(new[t,i],k)-n(old[t,i],k) for i in range(1,21)]
            d0=diff("population_ticks");base=avg([n(old[t,i],"population_ticks") for i in range(1,21)])
            plan.append(dict(scale=sc,strategy=st,treatment=t,comparator="persistent",**stats(d0),pct_delta=100*avg(d0)/base,
                             harvest_delta=avg(diff("energy_eaten")),final_population_delta=avg(diff("population")),
                             message_energy_delta=avg(diff("message_energy")),survival_delta=sum(diff("survived_horizon"))))
        for t,b in contrasts:
            effects={}
            for k,r in modes.items():
                def diffs(field):return [n(r[t,i],field)-n(r[b,i],field) for i in range(1,21)]
                dd=diffs("population_ticks");effects[k]=dd
                base=avg([n(r[b,i],"population_ticks") for i in range(1,21)])
                info.append(dict(scale=sc,strategy=st,behaviour=k,treatment=t,comparator=b,**stats(dd),
                                 pct_delta=100*avg(dd)/base,harvest_delta=avg(diffs("energy_eaten")),
                                 final_population_delta=avg(diffs("population")),message_energy_delta=avg(diffs("message_energy")),
                                 survival_delta=sum(diffs("survived_horizon"))))
            for baseline in ("persistent","reactive"):
                dd=[x-y for x,y in zip(effects["forward"],effects[baseline])]
                inter.append(dict(scale=sc,strategy=st,treatment=t,comparator=b,planning_comparator=baseline,**stats(dd)))
    write(a.root/"forward_contrasts.csv",plan);write(a.root/"information_contrasts.csv",info);write(a.root/"forward_information_interactions.csv",inter)
    print(f"{len(plan)} planning contrasts; {len(info)} information contrasts; {len(inter)} interaction contrasts.")
if __name__=="__main__":main()
