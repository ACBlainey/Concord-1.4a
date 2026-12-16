"""Summarise all matched treatments and verify first-summer equivalence."""
import argparse,csv,gzip
from pathlib import Path
from statistics import mean

def read(path):
    opener=gzip.open if path.suffix==".gz" else open
    with opener(path,"rt",newline="") as f:return list(csv.DictReader(f))

def key(r):
    return (int(r["contribution_pct"]),int(r["seed"]),r["strategy"])

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--baseline-root",type=Path,required=True)
    p.add_argument("--root",type=Path,default=Path("."))
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args();rows=[];comparisons=0
    for scenario in ("moderate","severe"):
        root=a.baseline_root/("comparison_"+scenario)
        dirs={p:a.root/("comparison_"+scenario+"_"+p) for p in ("fixed","seasonal")}
        summary={"reactive":read(root/"summary.csv"),**{p:read(d/"summary.csv") for p,d in dirs.items()}}
        nh={p:{key(r):r for r in read(d/"population_trajectories.csv.gz")} for p,d in dirs.items()}
        for k,v in nh["fixed"].items():
            assert all(v[str(t)]==nh["seasonal"][k][str(t)] for t in range(51)),(scenario,k)
            comparisons+=1
        base={key(r):r for r in summary["reactive"]}
        baseline_pool={rate:[] for rate in (0,10,20,40,60,100)}
        for r in read(root/"timeseries.csv.gz"):
            if int(r["tick"]) in (50,150,250,350,450):baseline_pool[int(r["contribution_pct"])].append(float(r["pool_energy"]))
        paired={p:{key(r):r for r in read(d/"paired_deltas.csv")} for p,d in dirs.items()}
        annual={"reactive":read(root/"annual.csv.gz"),**{p:read(d/"annual.csv.gz") for p,d in dirs.items()}}
        for rate in (0,10,20,40,60,100):
            for policy in ("reactive","fixed","seasonal"):
                if rate==0 and policy!="reactive":continue
                g=[r for r in summary[policy] if int(r["contribution_pct"])==rate]
                assert len(g)==100
                yr=[r for r in annual[policy] if int(r["contribution_pct"])==rate and r["year"]=="1"]
                def m(k):return mean(float(r[k]) for r in g)
                changes=[int(r["survived_horizon"]=="True")-int(base[key(r)]["survived_horizon"]=="True") for r in g]
                rows.append(dict(scenario=scenario,rate=rate,policy=policy,survived=sum(r["survived_horizon"]=="True" for r in g),
                    new_survivals=changes.count(1),lost_survivals=changes.count(-1),
                    first_winter_survived=sum(r["winter_survived"]=="True" for r in yr),
                    mean_final_population=m("population"),mean_pre_winter_store=m("mean_pre_winter_store"),
                    mean_first_pre_winter_store=mean(float(r["pre_winter_store"]) for r in yr),
                    mean_pre_winter_pool=m("mean_pre_winter_pool") if policy!="reactive" else mean(baseline_pool[rate]),
                    low_alive75_pct=m("low_alive75")/15*100,other_alive75_pct=m("other_alive75")/45*100,
                    low_starved_pct=m("low_starved")/15*100,other_starved_pct=m("other_starved")/45*100,
                    low_lifespan=m("low_mean_lifespan"),other_lifespan=m("other_mean_lifespan"),
                    low_received=m("low_mean_collective_received"),other_received=m("other_mean_collective_received"),
                    mean_emergency_release=m("emergency_release_energy"),mean_withheld=m("protection_withheld_energy"),
                    mean_population_tick_delta=mean(int(paired[policy][key(r)]["population_tick_delta"]) for r in g) if policy!="reactive" else 0))
    assert comparisons==1000
    with a.out.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    print(f"{comparisons} matched fixed/seasonal first-summer population trajectories verified.")
if __name__=="__main__":main()
