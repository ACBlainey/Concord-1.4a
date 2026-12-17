"""Prespecified Version 023 matched comparisons; standard library."""
import argparse,csv,gzip,hashlib,importlib.util,json,statistics,sys
from pathlib import Path
from dataclasses import asdict
from model import Config,simulate,VERSION
from itertools import product
def write(path,rows):
    with (gzip.open if path.suffix==".gz" else open)(path,"wt",newline="",encoding="utf-8") as f:
        if not rows:return
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
    p=argparse.ArgumentParser();p.add_argument("--scale",choices=("fine","broad"),required=True);p.add_argument("--strategy",choices=("independent","sharing"),required=True);p.add_argument("--out",type=Path,required=True);p.add_argument("--v22",type=Path,default=Path("../alife_v022"));a=p.parse_args();a.out.mkdir(exist_ok=False)
    pw,ph=(5,7) if a.scale=="fine" else (20,14)
    base=dict(regrowth=.08,strategy=a.strategy,information_mode="truthful",message_cost=0,landscape="fixed",regional_learning=True,report_kind="region",patch_width=pw,patch_height=ph,message_range=12,planning=True,forward_evaluation=True,regional_objectives=True,opportunity_ecology="concentrated",opportunity_policy="shared",coordination="none")
    spec=importlib.util.spec_from_file_location("v22_model",a.v22/"model.py");old=importlib.util.module_from_spec(spec);sys.modules[spec.name]=old;spec.loader.exec_module(old)
    r0=old.simulate(old.Config(**base),1,500,1,verify=True);r1=simulate(Config(**base),1,500,1,verify=True)
    assert len(r0["history"])==len(r1["history"])
    for x,y in zip(r0["history"],r1["history"]):assert all(y[k]==v for k,v in x.items()),(x["tick"],[(k,v,y.get(k)) for k,v in x.items() if y.get(k)!=v])
    assert r0["founders"]==r1["founders"] and r0["opportunities"]==r1["opportunities"]
    print(a.scale,a.strategy,"exact predecessor regression passed",flush=True)
    settings=[(6,1,20)]+([(6,5,10),(12,1,10),(12,5,10)] if a.strategy=="sharing" else [])
    summary=[];series=[];trajectories=[];founders=[];episodes=[];alerts=[];groups=[];pairs=[];aggregate=[]
    for lifetime,cadence,n in settings:
        signatures={};schedule={};data={}
        for mode in ("none","alert","joint"):
            data[mode]={}
            for seed in range(1,n+1):
                config=Config(**base,mobilisation=mode,alert_cadence=cadence,opportunity_lifetime=lifetime)
                r=simulate(config,seed,500,1,verify=True);h=r["history"];f=r["founders"]
                sig=[tuple(x[k] for k in ("id","x","y","initial_local_food","low_opportunity","strategy")) for x in f];assert signatures.setdefault(seed,sig)==sig
                pulse=[tuple(x[k] for k in ("tick","x","y","input")) for x in r["opportunities"]];assert len(pulse)==63 and h[-1]["opportunity_input"]==2520 and schedule.setdefault(seed,pulse)==pulse
                meta=dict(scale=a.scale,strategy=a.strategy,lifetime=lifetime,cadence=cadence,mode=mode,seed=seed)
                row=dict(**meta,population_ticks=sum(t["population"] for t in h),survived=r["survived_horizon"],extinction_tick=r["extinction_tick"],peak_population=r["peak_population"],**h[-1]);summary.append(row);data[mode][seed]=row
                series.extend(dict(**meta,**t) for t in h if t["tick"]%25==0)
                trajectories.append(dict(**meta,**{str(t["tick"]):t["population"] for t in h}))
                founders.extend(dict(**meta,**{("founder_strategy" if k=="strategy" else k):v for k,v in x.items()}) for x in f)
                episodes.extend(dict(**meta,**x) for x in r["opportunities"])
                alerts.extend(dict(**meta,**x) for x in r["alerts"]);groups.extend(dict(**meta,**x) for x in r["joint_events"])
            print(a.scale,a.strategy,lifetime,cadence,mode,n,"complete",flush=True)
        for mode,base_mode in (("alert","none"),("joint","none"),("joint","alert")):
            rows=list(data[mode].values());bs=data[base_mode]
            keys=("population_ticks","opportunity_recovered","opportunity_expired","energy_eaten","starvation_deaths","opportunity_remote_actions","opportunity_multi_site_ticks","alert_sent","alert_received","alert_accepted","joint_formed","joint_actions","joint_arrivals","joint_harvest","joint_arrival_delay","joint_harvest_delay","joint_harvest_first")
            diffs=[]
            for r in rows:
                d=dict(scale=a.scale,strategy=a.strategy,lifetime=lifetime,cadence=cadence,mode=mode,comparator=base_mode,seed=r["seed"],**{k+"_delta":r[k]-bs[r["seed"]][k] for k in keys});pairs.append(d);diffs.append(d)
            m=lambda k:statistics.mean(r[k] for r in rows)
            avg=lambda k:statistics.mean(d[k+"_delta"] for d in diffs)
            aggregate.append(dict(scale=a.scale,strategy=a.strategy,lifetime=lifetime,cadence=cadence,mode=mode,comparator=base_mode,runs=n,surviving=sum(r["survived"] for r in rows),population_pct=100*avg("population_ticks")/statistics.mean(r["population_ticks"] for r in bs.values()),recovery_fraction=m("opportunity_recovered")/2520,pop_positive=sum(d["population_ticks_delta"]>0 for d in diffs),recovery_positive=sum(d["opportunity_recovered_delta"]>0 for d in diffs),**{"mean_"+k:m(k) for k in keys},**{"delta_"+k:avg(k) for k in keys}))
    for name,rows in (("summary.csv",summary),("aggregate.csv",aggregate),("pairs.csv",pairs),("timeseries.csv.gz",series),("population_trajectories.csv.gz",trajectories),("founders.csv.gz",founders),("episodes.csv.gz",episodes),("alerts.csv.gz",alerts),("groups.csv.gz",groups)):write(a.out/name,rows)
    (a.out/"manifest.json").write_text(json.dumps(dict(version=VERSION,scale=a.scale,strategy=a.strategy,settings=settings,base=base,steps=500,predecessor_model_sha256=hashlib.sha256((a.v22/"model.py").read_bytes()).hexdigest(),exact_regression=True,runs=len(summary)),indent=2)+"\n")
if __name__=="__main__":main()
