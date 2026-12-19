"""V043 no rotation minus archived V042 expiry rotation, same 24-tick ecology."""
import argparse
from pathlib import Path
from itertools import product
from statistics import mean
from analyse import METRICS, ARMS, ORIGINAL, key
from compare import read,write

def load(root,rotation):
    rows=[]
    for scale,mode in product(("fine","broad"),("none","joint")):
        rows+=read(root/f"comparison_{scale}_{mode}"/"summary.csv")
    assert len(rows)==480
    index={key(r):r for r in rows}
    assert len(index)==480 and all(int(r["extension"])==24 and r["rotation_mode"]==rotation for r in rows)
    return index

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--v42",type=Path,default=Path("../V042"))
    a=p.parse_args()
    none=load(Path("."),"none"); expiry=load(a.v42,"expiry")
    assert none.keys()==expiry.keys()
    pairs=[];outcomes=[];interactions=[]
    metrics=("survival",)+METRICS+("rotation_units","rotation_events","rotation_only_cost","rotation_remaining_life")
    for k,s in none.items():
        l=expiry[k]
        for field in ("climate","weather_sequence","capacity","extension","surcharge","ordinary_enabled","seasonal_ordinary","reserve_aware","reserve_target","expansion_mode","forecast_mode","risk_mode","split_reserve","feasible_requests","deferred_development"):
            assert s[field]==l[field],(k,field)
        assert int(s["rotation_units"])==int(s["rotation_events"])==int(s["rotation_only_cost"])==0
        s["survival"]=int(s["survived"]=="True");l["survival"]=int(l["survived"]=="True")
        pairs.append(dict(zip(("scale","mode","breeding","seed","arm"),k),**{m:float(s[m])-float(l[m]) for m in metrics}))
    for breeding,arm in product(("0","1"),ARMS):
        g=[r for r in pairs if r["breeding"]==breeding and r["arm"]==arm];assert len(g)==40
        outcomes.append(dict(breeding=breeding,arm=arm,n=len(g),improved_survival=sum(r["survival"]>0 for r in g),lost_survival=sum(r["survival"]<0 for r in g),**{m:mean(r[m] for r in g) for m in metrics}))
    bykey={key(r):r for r in pairs}
    for scale,mode,breeding,seed,arm in product(("fine","broad"),("none","joint"),("0","1"),map(str,range(1,11)),ORIGINAL):
        x=bykey[scale,mode,breeding,seed,"deferred_"+arm];y=bykey[scale,mode,breeding,seed,arm]
        interactions.append(dict(scale=scale,mode=mode,breeding=breeding,seed=seed,policy=arm,**{m:x[m]-y[m] for m in metrics}))
    assert len(interactions)==240
    write(Path("rotation_paired_deltas.csv"),pairs);write(Path("rotation_contrasts.csv"),outcomes);write(Path("rotation_deferred_interaction.csv"),interactions)
    print("480 matched rotation contrasts, 240 paired deferred-by-rotation interactions; all other configuration fields and weather matched.")
if __name__=="__main__":main()
