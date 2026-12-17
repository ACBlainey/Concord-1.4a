"""Re-run V023 matched seeds to 2,000 ticks and verify original 500-tick prefix."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from model import Config,simulate,VERSION
import argparse,csv,gzip,json,statistics as st
def read(p):
    with (gzip.open if p.suffix==".gz" else open)(p,"rt",newline="") as f:return list(csv.DictReader(f))
def write(p,rows):
    with (gzip.open if p.suffix==".gz" else open)(p,"wt",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
    p=argparse.ArgumentParser();p.add_argument("--scale",required=True,choices=("fine","broad"));p.add_argument("--strategy",required=True,choices=("independent","sharing"));p.add_argument("--out",type=Path,required=True);a=p.parse_args();a.out.mkdir(exist_ok=False)
    src=Path(__file__).resolve().parents[1]/f"comparison_{a.scale}_12_{a.strategy}"
    select=lambda rows:[r for r in rows if r["lifetime"]=="6" and r["cadence"]=="1" and int(r["seed"])<=10]
    old={(x["mode"],int(x["seed"])):x for x in select(read(src/"population_trajectories.csv.gz"))}
    old_stats={(x["mode"],int(x["seed"]),int(x["tick"])):x for x in select(read(src/"timeseries.csv.gz"))}
    pw,ph=(5,7) if a.scale=="fine" else (20,14)
    base=dict(regrowth=.08,strategy=a.strategy,information_mode="truthful",message_cost=0,landscape="fixed",regional_learning=True,report_kind="region",patch_width=pw,patch_height=ph,message_range=12,planning=True,forward_evaluation=True,regional_objectives=True,opportunity_ecology="concentrated",opportunity_policy="shared",coordination="none",alert_cadence=1,opportunity_lifetime=6)
    rows=[];traj=[];ts=[];windows=[];episodes=[];groups=[];alerts=[]
    metrics=("births","starvation_deaths","age_deaths","opportunity_input","opportunity_recovered","opportunity_expired","joint_formed","joint_harvest","alert_sent","energy_eaten")
    for mode in ("none","alert","joint"):
        for seed in range(1,11):
            r=simulate(Config(**base,mobilisation=mode),seed,2000,1,verify=True);h=r["history"]
            assert all(str(t["population"])==old[mode,seed][str(t["tick"])] for t in h[:501])
            for t in h[:501:25]:
                o=old_stats[mode,seed,t["tick"]]
                assert all(v==("" if t[k] is None else str(t[k])) for k,v in o.items() if k in t),(mode,seed,t["tick"])
            assert h[-1]["opportunity_input"]==10000
            meta=dict(scale=a.scale,strategy=a.strategy,mode=mode,seed=seed)
            rows.append(dict(**meta,population_ticks=sum(t["population"] for t in h),survived=r["survived_horizon"],extinction_tick=r["extinction_tick"],peak_population=r["peak_population"],**h[-1]))
            traj.append(dict(**meta,**{str(t["tick"]):t["population"] for t in h}))
            ts.extend(dict(**meta,**t) for t in h[::25])
            for start in range(0,2000,100):
                end=start+100;pop=sum(t["population"] for t in h[start+1:end+1]);windows.append(dict(**meta,start=start,end=end,mean_population=pop/100,final_population=h[end]["population"],**{k:h[end][k]-h[start][k] for k in metrics}))
            episodes.extend(dict(**meta,**x) for x in r["opportunities"]);groups.extend(dict(**meta,**x) for x in r["joint_events"]);alerts.extend(dict(**meta,**x) for x in r["alerts"])
            print(a.scale,a.strategy,mode,seed,"verified",flush=True)
        # checkpoint independently to preserve finished work.
        for f,data in (("summary.csv",rows),("population_trajectories.csv.gz",traj),("timeseries.csv.gz",ts),("windows.csv",windows),("episodes.csv.gz",episodes),("groups.csv.gz",groups),("alerts.csv.gz",alerts)):
            if data:write(a.out/f,data)
    (a.out/"manifest.json").write_text(json.dumps(dict(version=VERSION,scale=a.scale,strategy=a.strategy,steps=2000,seeds=list(range(1,11)),runs=len(rows),base=base,exact_prefix_verified=True),indent=2)+"\n")
if __name__=="__main__":main()
