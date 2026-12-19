"""V042 short minus archived V041 long, matching all six arms and every stratum."""
import argparse
from pathlib import Path
from itertools import product
from statistics import mean
from analyse import METRICS, ARMS, key
from compare import read,write

def load(root,extension):
    rows=[]
    for scale,mode in product(("fine","broad"),("none","joint")):
        rows+=read(root/f"comparison_{scale}_{mode}"/"summary.csv")
    assert len(rows)==480
    index={key(r):r for r in rows}
    assert len(index)==480 and all(int(r["extension"])==extension for r in rows)
    return index

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--v41",type=Path,default=Path("../V041"))
    a=p.parse_args()
    short=load(Path("."),24); long=load(a.v41,64)
    assert short.keys()==long.keys()
    pairs=[];outcomes=[]
    metrics=("survival",)+METRICS+("rotation_units","rotation_events","rotation_only_cost","rotation_remaining_life")
    for k,s in short.items():
        l=long[k]
        for field in ("climate","weather_sequence","capacity","surcharge","ordinary_enabled","seasonal_ordinary","rotation_mode","reserve_aware","reserve_target","expansion_mode","forecast_mode","risk_mode","split_reserve","feasible_requests","deferred_development"):
            assert s[field]==l[field],(k,field)
        s["survival"]=int(s["survived"]=="True");l["survival"]=int(l["survived"]=="True")
        pairs.append(dict(zip(("scale","mode","breeding","seed","arm"),k),**{m:float(s[m])-float(l[m]) for m in metrics}))
    for breeding,arm in product(("0","1"),ARMS):
        g=[r for r in pairs if r["breeding"]==breeding and r["arm"]==arm];assert len(g)==40
        outcomes.append(dict(breeding=breeding,arm=arm,n=len(g),improved_survival=sum(r["survival"]>0 for r in g),lost_survival=sum(r["survival"]<0 for r in g),**{m:mean(r[m] for r in g) for m in metrics}))
    write(Path("lifetime_paired_deltas.csv"),pairs);write(Path("lifetime_contrasts.csv"),outcomes)
    print("480 matched lifetime contrasts; all other configuration fields and weather matched.")
if __name__=="__main__":main()
