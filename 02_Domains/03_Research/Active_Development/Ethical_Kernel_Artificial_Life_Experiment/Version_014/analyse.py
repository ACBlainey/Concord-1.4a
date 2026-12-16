"""Predeclared factorial comparisons of scale and reach with seed matching."""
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
    a=p.parse_args();data={};out=[];inter=[];checks=0
    contrasts=(("raw_free","personal"),("raw_costly","personal"),("raw_costly","sham_costly"),
               ("regional_free","personal"),("regional_costly","personal"),("regional_costly","sham_costly"),
               ("regional_free","raw_free"),("regional_costly","raw_costly"))
    for sc,re,st in product(("fine","broad"),(4,12),("independent","sharing")):
        path=a.root/f"comparison_{sc}_{re}_{st}"
        rows={(x["information_treatment"],int(x["seed"])):x for x in read(path/"summary.csv")}
        assert len(rows)==120;data[sc,re,st]=rows
        if re==12:
            other=a.root/f"comparison_{sc}_4_{st}"
            for name in ("population_trajectories.csv","timeseries.csv.gz"):
                import gzip
                def records(p):
                    op=gzip.open if p.suffix==".gz" else open
                    with op(p,"rt",newline="") as f:
                        return [{k:v for k,v in x.items() if k!="reach"} for x in csv.DictReader(f) if x["information_treatment"]=="personal"]
                assert records(path/name)==records(other/name),(sc,st,name)
            checks+=20
        for t,b in contrasts:
            def diffs(k):return [float(rows[t,i][k])-float(rows[b,i][k]) for i in range(1,21)]
            d=diffs("population_ticks");base=statistics.mean(float(rows[b,i]["population_ticks"]) for i in range(1,21))
            out.append(dict(scale=sc,reach=re,strategy=st,treatment=t,comparator=b,**stats(d),
                       pct_delta=100*statistics.mean(d)/base,harvest_delta=statistics.mean(diffs("energy_eaten")),
                       final_population_delta=statistics.mean(diffs("population")),
                       message_energy_delta=statistics.mean(diffs("message_energy")),
                       survival_delta=sum(int(rows[t,i]["survived_horizon"]=="True")-int(rows[b,i]["survived_horizon"]=="True") for i in range(1,21))))
    for st in ("independent","sharing"):
        for t,b in contrasts:
            def effects(sc,re):
                r=data[sc,re,st]
                return [float(r[t,i]["population_ticks"])-float(r[b,i]["population_ticks"]) for i in range(1,21)]
            def subtract(x,y):return [u-v for u,v in zip(x,y)]
            for sc in ("fine","broad"):
                inter.append(dict(strategy=st,treatment=t,comparator=b,factor="reach_12_minus_4",condition=sc,**stats(subtract(effects(sc,12),effects(sc,4)))))
            for re in (4,12):
                inter.append(dict(strategy=st,treatment=t,comparator=b,factor="scale_broad_minus_fine",condition=re,**stats(subtract(effects("broad",re),effects("fine",re)))))
            inter.append(dict(strategy=st,treatment=t,comparator=b,factor="reach_by_scale_interaction",condition="all",**stats(subtract(subtract(effects("broad",12),effects("broad",4)),subtract(effects("fine",12),effects("fine",4))))))
    write(a.root/"treatment_contrasts.csv",out);write(a.root/"factor_interactions.csv",inter)
    print(f"{checks} personal range-invariance checks; {len(out)} within-group contrasts; {len(inter)} interactions.")
if __name__=="__main__":main()
