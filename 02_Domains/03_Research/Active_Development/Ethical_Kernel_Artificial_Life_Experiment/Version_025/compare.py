"""Version 025 processing infrastructure matched experimental arms."""
import argparse,csv,gzip,json,statistics as st
from pathlib import Path
from model import Config,simulate,VERSION
def read(p):
    with (gzip.open if p.suffix==".gz" else open)(p,"rt",newline="") as f:return list(csv.DictReader(f))
def write(p,rows):
    with (gzip.open if p.suffix==".gz" else open)(p,"wt",newline="") as f:
        if rows:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
    p=argparse.ArgumentParser();p.add_argument("--scale",choices=("fine","broad"),required=True);p.add_argument("--strategy",choices=("independent","sharing"),required=True);p.add_argument("--out",type=Path,required=True);p.add_argument("--v24",type=Path,default=Path("../alife_v024"));a=p.parse_args();a.out.mkdir(exist_ok=False)
    d=a.v24/f"comparison_{a.scale}_12_{a.strategy}"
    sel=lambda r:r["preservation"]=="preserved" and r["mode"] in ("none","joint") and int(r["seed"])<=10
    previous={(r["mode"],int(r["seed"])):r for r in read(d/"population_trajectories.csv.gz") if sel(r)}
    old_stats={(r["mode"],int(r["seed"]),int(r["tick"])):r for r in read(d/"timeseries.csv.gz") if sel(r)}
    pw,ph=(5,7) if a.scale=="fine" else (20,14)
    base=dict(regrowth=.08,strategy=a.strategy,information_mode="truthful",message_cost=0,landscape="fixed",regional_learning=True,report_kind="region",patch_width=pw,patch_height=ph,message_range=12,planning=True,forward_evaluation=True,regional_objectives=True,opportunity_ecology="concentrated",opportunity_policy="shared",coordination="none")
    summary=[];series=[];trajectories=[];founders=[];episodes=[];groups=[];alerts=[];facilities=[];pairs=[];agg=[];signatures={};schedule={};data={}
    for mode in ("none","joint"):
        for provision in ("legacy","private","shared"):
            data[mode,provision]={}
            for seed in range(1,11):
                r=simulate(Config(**base,mobilisation=mode,preservation="preserved",infrastructure=provision),seed,500,1,verify=True);h=r["history"];f=r["founders"]
                sig=[tuple(x[k] for k in ("id","x","y","initial_local_food","low_opportunity","strategy")) for x in f];assert signatures.setdefault(seed,sig)==sig
                pulse=[tuple(x[k] for k in ("tick","x","y","input")) for x in r["opportunities"]];assert len(pulse)==63 and h[-1]["opportunity_input"]==2520 and schedule.setdefault(seed,pulse)==pulse
                if provision=="legacy":
                    assert all(str(t["population"])==previous[mode,seed][str(t["tick"])] for t in h)
                    for t in h[::25]:
                        old=old_stats[mode,seed,t["tick"]]
                        assert all(v==("" if t[k] is None else str(t[k])) for k,v in old.items() if k in t),(mode,seed,t["tick"])
                meta=dict(scale=a.scale,strategy=a.strategy,mode=mode,infrastructure=provision,seed=seed)
                row=dict(**meta,population_ticks=sum(t["population"] for t in h),survived=r["survived_horizon"],extinction_tick=r["extinction_tick"],peak_population=r["peak_population"],**h[-1]);summary.append(row);data[mode,provision][seed]=row
                series.extend(dict(**meta,**t) for t in h[::25])
                trajectories.append(dict(**meta,**{str(t["tick"]):t["population"] for t in h}))
                founders.extend(dict(**meta,**{("founder_strategy" if k=="strategy" else k):v for k,v in x.items()}) for x in f)
                episodes.extend(dict(**meta,**x) for x in r["opportunities"])
                groups.extend(dict(**meta,**x) for x in r["joint_events"]);alerts.extend(dict(**meta,**x) for x in r["alerts"]);facilities.extend(dict(**meta,**x) for x in r["facilities"])
            print(a.scale,a.strategy,mode,provision,"10 verified",flush=True)
    keys=("population_ticks","opportunity_recovered","opportunity_expired","energy_eaten","actual_consumption","starvation_deaths","births","preservation_deposited","preservation_consumed","preservation_expired","preservation_lost","preservation_cost","preservation_stock","preservation_aged_consumed","preservation_age_sum","preservation_starvation_averted","joint_formed","joint_harvest","facility_setup","facility_reuse","facility_cross_user","facility_reimbursed","facility_processed","facility_capacity_closed","facility_expiry_closed")
    comparisons=[((m,p),(m,b)) for m in ("none","joint") for p,b in (("private","legacy"),("shared","legacy"),("shared","private"))]+[(("joint",p),("none",p)) for p in ("legacy","private","shared")]
    for (m,p),(bm,bp) in comparisons:
        g=data[m,p];b=data[bm,bp]
        ds=[]
        for seed,r in g.items():
            d=dict(scale=a.scale,strategy=a.strategy,mode=m,infrastructure=p,comparator_mode=bm,comparator_infrastructure=bp,seed=seed,**{k+"_delta":r[k]-b[seed][k] for k in keys});pairs.append(d);ds.append(d)
        mean=lambda k:st.mean(r[k] for r in g.values())
        delta=lambda k:st.mean(r[k+"_delta"] for r in ds)
        agg.append(dict(scale=a.scale,strategy=a.strategy,mode=m,infrastructure=p,comparator_mode=bm,comparator_infrastructure=bp,n=10,surviving=sum(r["survived"] for r in g.values()),population_pct=100*delta("population_ticks")/st.mean(r["population_ticks"] for r in b.values()),population_positive=sum(r["population_ticks_delta"]>0 for r in ds),**{"mean_"+k:mean(k) for k in keys},**{"delta_"+k:delta(k) for k in keys}))
    for name,rows in (("summary.csv",summary),("aggregate.csv",agg),("pairs.csv",pairs),("timeseries.csv.gz",series),("population_trajectories.csv.gz",trajectories),("founders.csv.gz",founders),("episodes.csv.gz",episodes),("groups.csv.gz",groups),("alerts.csv.gz",alerts),("facilities.csv.gz",facilities)):write(a.out/name,rows)
    (a.out/"manifest.json").write_text(json.dumps(dict(version=VERSION,scale=a.scale,strategy=a.strategy,steps=500,seeds=list(range(1,11)),runs=len(summary),base=base,exact_baseline_regressions=20),indent=2)+"\n")
if __name__=="__main__":main()
