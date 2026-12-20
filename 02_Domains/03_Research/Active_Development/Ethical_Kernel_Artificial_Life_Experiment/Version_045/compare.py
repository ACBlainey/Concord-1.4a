"""V045 amplitude evaluation; fixed V044 expiry, unrestricted ecology."""
import argparse,csv,gzip,json,statistics
from pathlib import Path
from model import Config,simulate,VERSION
from observe import ObservedWorld
ARMS={"A":("independent","personal"),"B":("sharing","personal"),"C":("independent","truthful"),"D":("sharing","truthful")}
SEEDS=tuple(range(1,11))+tuple(range(101,111))
def read(p):
    with (gzip.open if p.suffix==".gz" else open)(p,"rt",newline="") as f:return list(csv.DictReader(f))
def write(p,rows):
    if not rows:return
    with (gzip.open if p.suffix==".gz" else open)(p,"wt",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def config(scale,rotation,breeding,arm,amplitude=100):
    pw,ph=(5,7) if scale=="fine" else (20,14)
    strategy,info=ARMS[arm]
    return Config(renewal_amplitude_pct=amplitude,regrowth=.08,strategy=strategy,information_mode=info,message_cost=0,landscape="fixed",regional_learning=True,report_kind="region",patch_width=pw,patch_height=ph,message_range=12,planning=True,forward_evaluation=True,regional_objectives=True,opportunity_ecology="concentrated",opportunity_policy="shared",coordination="none",mobilisation="none",seasonal_ecology="moderate",season_length=40,season_high=.12,season_low=.04,preservation="preserved",infrastructure="shared",seasonal_breeding=breeding,anticipatory_preservation=False,preservation_extension=24,preservation_surcharge=0,preservation_capacity=12,ordinary_preservation=True,seasonal_ordinary_preservation=False,reserve_rotation=rotation,reserve_aware_breeding=True,reserve_target_allocation=True,expansion_reserve="requested",split_reserve_accounting=True,feasible_expansion_requests=True,deferred_development=True,experiential_forecast=False,risk_sensitive_forecast=False,variable_winter=True)
def f_signature(f):
    return [tuple(x[k] for k in ("id","x","y","initial_local_food","low_opportunity","initial_high_patch")) for x in f]
def p_signature(r):
    return [tuple(x[k] for k in ("tick","x","y","input")) for x in r["opportunities"]]
def cohort_metrics(r):
    life=r["lifetimes"];f=r["founders"]; horizon=r["steps"]
    out={"life_records":len(life),"censored_lives":sum(x["cause"]=="censored" for x in life)}
    matured=[x for x in life if x["birth_tick"]<=horizon-100]
    out.update(mature_cohort_n=len(matured),mature_cohort_mean_lifespan=statistics.mean(x["age"] for x in matured))
    for age in (25,50,75):
        g=[x for x in life if x["birth_tick"]<=horizon-age]
        out[f"eligible_age{age}_n"]=len(g)
        out[f"survive_age{age}_pct"]=100*sum(x["age"]>age or (x["age"]==age and x["cause"]=="censored") for x in g)/len(g)
    for name,low in (("low",True),("other",False)):
        g=[a for a in f if a["low_opportunity"]==low]
        out[f"{name}_founder_n"]=len(g)
        out[f"{name}_founder_mean_lifespan"]=statistics.mean(x["age"] for x in g)
        out[f"{name}_founder_survive75_pct"]=100*sum(x["age"]>75 for x in g)/len(g)
        out[f"{name}_founder_starved_pct"]=100*sum(x["death_cause"]=="starvation" for x in g)/len(g)
    return out
def main():
    p=argparse.ArgumentParser();p.add_argument("--scale",choices=("fine","broad"),required=True);p.add_argument("--amplitude",type=int,choices=(100,80,60,40,20,0),required=True);p.add_argument("--out",type=Path,required=True);p.add_argument("--prior",type=Path,default=Path("../V044"));a=p.parse_args()
    d=a.out;d.mkdir(exist_ok=True);cp=d/"checkpoints";cp.mkdir(exist_ok=True)
    prior=a.prior/f"comparison_{a.scale}_expiry"
    key=lambda r:(r["arm"],int(r["seed"]))
    archived={key(r):r for r in read(prior/"population_trajectories.csv.gz") if r["breeding"]=="0"}
    oldstats={(r["arm"],int(r["seed"]),int(r["tick"])):r for r in read(prior/"timeseries.csv.gz") if r["breeding"]=="0"}
    oldfounders={};oldpulses={}
    for r in read(prior/"founders.csv.gz"):
        if r["breeding"]=="0":oldfounders.setdefault(key(r),[]).append(tuple(r[k] for k in ("id","x","y","initial_local_food","low_opportunity","initial_high_patch")))
    for r in read(prior/"episodes.csv.gz"):
        if r["breeding"]=="0":oldpulses.setdefault(key(r),[]).append(tuple(r[k] for k in ("tick","x","y","input")))
    renewal={}
    sums=[];windows=[];series=[];trajs=[];founders=[];lives=[];episodes=[];facilities=[];signatures={};pulses={};weather_by_seed={};bridges=0
    mkeys=("births","starvation_deaths","age_deaths","transfer_count","energy_transferred","transfer_cost","messages_sent","messages_received","region_novel_reports","remote_plans_started","opportunity_remote_actions","opportunity_input","opportunity_recovered","opportunity_expired","energy_eaten","energy_regrown","preservation_cost","preservation_expired","preservation_consumed","rotation_only_cost","rotation_units","continuity_shortfalls","physical_capacity_conflicts","deferred_created","deferred_activated","deferred_ready","deferred_request_fulfilled","deferred_request_lapsed","expansion_requests","expansion_fulfilled")
    for seed_set,seeds in ((("bridge",(1,)),) if a.amplitude==100 else (("bridge",SEEDS[:10]),("holdout",SEEDS[10:]))):
      for breeding in (False,):
       for arm in ARMS:
        for seed in seeds:
            path=cp/f"{int(breeding)}_{arm}_{seed}.json.gz";cfg=config(a.scale,"expiry",breeding,arm,a.amplitude)
            if path.exists():
                with gzip.open(path,"rt") as f:r=json.load(f)
            else:
                r=simulate(cfg,seed,400,1,verify=True,world_class=ObservedWorld)
                tmp=path.with_suffix(".tmp")
                with gzip.open(tmp,"wt") as f:json.dump(r,f,separators=(",",":"))
                tmp.replace(path)
            h=r["history"];f=r["founders"];last=h[-1];assert len(h)==401
            sig=f_signature(f);pulse=p_signature(r);weather=[h[t]["winter_weather"] for t in (80,160,240,320,400)]
            assert signatures.setdefault(seed,sig)==sig and pulses.setdefault(seed,pulse)==pulse and weather_by_seed.setdefault(seed,weather)==weather
            assert len(pulse)==50 and last["opportunity_input"]==2000 and weather[0]=="regular" and sorted(weather[1:])==["harsh","harsh","mild","mild"]
            assert abs(sum(t["regrowth_rate"] for t in h[1:])/400-.08*a.amplitude/100)<1e-9
            for year,kind in enumerate(weather):
                assert h[80*(year+1)]["opportunity_input"]-h[80*year]["opportunity_input"]=={"regular":400,"harsh":300,"mild":500}[kind]
            if arm in ("A","C"):assert all(last[k]==0 for k in ("transfer_count","energy_transferred","transfer_cost"))
            if arm in ("A","B"):
                assert all(last[k]==0 for k in ("messages_sent","messages_received","region_reports_sent","region_reports_received","opportunity_reports_sent","opportunity_reports_received","opportunity_reports_used","remote_plans_started","opportunity_remote_actions","remote_choices"))
            assert not r["alerts"] and not r["joint_events"]
            k=(arm,seed)
            assert [tuple(map(str,x)) for x in sig]==oldfounders[k] and [tuple(map(str,x)) for x in pulse]==oldpulses[k]
            assert ";".join(weather)==archived[k]["weather_sequence"]
            attempts=[t["renewal_attempts"] for t in h]
            assert renewal.setdefault(seed,attempts)==attempts
            if a.amplitude==100:
                q=prior/"checkpoints"/f"0_{arm}_{seed}.json.gz"
                with gzip.open(q,"rt") as z:old=json.load(z)
                for field in ("history","lifetimes","founders","opportunities"):
                    assert r[field]==old[field],(a.scale,arm,seed,field,"archive mismatch")
                assert all(str(t["population"])==archived[k][str(t["tick"])] for t in h)
                for t in h[::20]:
                    row=oldstats[(*k,t["tick"])]
                    assert all(v==("" if t[k] is None else str(t[k])) for k,v in row.items() if k in t)
                bridges+=1
            meta=dict(scale=a.scale,amplitude=a.amplitude,rotation="expiry",breeding=int(breeding),arm=arm,strategy=cfg.strategy,information=cfg.information_mode,seed_set=seed_set,seed=seed,weather_sequence=";".join(weather))
            sums.append(dict(**meta,population_ticks=sum(t["population"] for t in h),survived=r["survived_horizon"],extinction_tick=r["extinction_tick"],peak_population=r["peak_population"],starvation_per_1000_pop_ticks=1000*last["starvation_deaths"]/sum(t["population"] for t in h),**cohort_metrics(r),**last))
            for start in range(0,400,40):
                end=start+40;pop=h[start]["population"];endpop=h[end]["population"]
                windows.append(dict(**meta,year=start//80+1,season="summer" if start%80==0 else "winter",weather=h[end]["winter_weather"],start=start,end=end,start_population=pop,end_population=endpop,nadir=min(t["population"] for t in h[start:end+1]),population_ticks=sum(t["population"] for t in h[start+1:end+1]),retention=endpop/pop if pop else None,start_stock=h[start]["preservation_stock"],end_stock=h[end]["preservation_stock"],**{k:h[end][k]-h[start][k] for k in mkeys}))
            series.extend(dict(**meta,**t) for t in h if t["tick"]%20==0)
            trajs.append(dict(**meta,**{str(t["tick"]):t["population"] for t in h}))
            founders.extend(dict(**meta,**{("founder_strategy" if k=="strategy" else k):v for k,v in x.items()}) for x in f)
            lives.extend(dict(**meta,**x) for x in r["lifetimes"])
            episodes.extend(dict(**meta,**x) for x in r["opportunities"])
            facilities.extend(dict(**meta,**x) for x in r["facilities"])
            print(a.scale,a.amplitude,seed_set,int(breeding),arm,seed,"verified",flush=True)
    assert len(sums)==(4 if a.amplitude==100 else 80) and bridges==(4 if a.amplitude==100 else 0)
    for name,rows in (("summary.csv",sums),("windows.csv.gz",windows),("timeseries.csv.gz",series),("population_trajectories.csv.gz",trajs),("founders.csv.gz",founders),("lifetimes.csv.gz",lives),("episodes.csv.gz",episodes),("facilities.csv.gz",facilities)):write(d/name,rows)
    write(d/"renewal_trajectories.csv.gz",[dict(scale=a.scale,amplitude=a.amplitude,seed=seed,**{str(t):v for t,v in enumerate(series)}) for seed,series in sorted(renewal.items())])
    (d/"manifest.json").write_text(json.dumps(dict(version=VERSION,scale=a.scale,rotation="expiry",amplitude=a.amplitude,steps=400,seeds=[1] if a.amplitude==100 else list(SEEDS),runs=len(sums),archive_full_history_checks=bridges,arms={k:dict(v.__dict__) for k,v in [(k,config(a.scale,"expiry",False,k,a.amplitude)) for k in ARMS]}),indent=2)+"\n")
if __name__=="__main__":main()
