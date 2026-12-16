"""Matched, descriptive contrasts; retain every group and comparator."""
import argparse,csv,math,statistics
from itertools import product
from pathlib import Path
def read(p):
    with p.open(newline="") as f:return list(csv.DictReader(f))
def main():
    p=argparse.ArgumentParser();p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    out=[]
    for l,r,s in product(("fixed","shifting"),("scarce","reference"),("independent","sharing")):
        path=a.root/f"comparison_{l}_{r}_{s}"
        rows={(x["information_treatment"],int(x["seed"])):x for x in read(path/"summary.csv")}
        assert len(rows)==120
        for t,b in (("raw_free","personal"),("raw_costly","personal"),("raw_costly","sham_costly"),
                    ("regional_free","personal"),("regional_costly","personal"),("regional_costly","sham_costly"),
                    ("regional_free","raw_free"),("regional_costly","raw_costly")):
            def diffs(k):return [float(rows[t,i][k])-float(rows[b,i][k]) for i in range(1,21)]
            d=diffs("population_ticks")
            base=statistics.mean(float(rows[b,i]["population_ticks"]) for i in range(1,21))
            out.append(dict(landscape=l,regime=r,strategy=s,treatment=t,comparator=b,
                population_tick_delta=statistics.mean(d),population_tick_pct=100*statistics.mean(d)/base,
                sd_paired_population_ticks=statistics.stdev(d),positive_pairs=sum(x>0 for x in d),
                zero_pairs=sum(x==0 for x in d),negative_pairs=sum(x<0 for x in d),
                survival_delta=sum(int(rows[t,i]["survived_horizon"]=="True")-int(rows[b,i]["survived_horizon"]=="True") for i in range(1,21)),
                final_population_delta=statistics.mean(diffs("population")),
                harvest_delta=statistics.mean(diffs("energy_eaten")),message_cost_delta=statistics.mean(diffs("message_energy"))))
    with a.out.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
if __name__=="__main__":main()
