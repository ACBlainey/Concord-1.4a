"""V043 rotation ablation; paired architectures and archived V042 exogenous checks."""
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
    p=argparse.ArgumentParser();p.add_argument("--scale",choices=("fine","broad"),required=True);p.add_argument("--climate",choices=("moderate",),required=True);p.add_argument("--mode",choices=("none","joint"),required=True);p.add_argument("--v42",type=Path,default=Path("../V042"));p.add_argument("--out",type=Path,required=True);a=p.parse_args();a.out.mkdir(exist_ok=True);checkpoint=a.out/"checkpoints";checkpoint.mkdir(exist_ok=True)
    # Archived V042 exogenous signatures; no material equality across rotation regimes.
    prior={};prior_founders={};prior_pulses={}
    d=a.v42/f"comparison_{a.scale}_{a.mode}"
    originals=("feasible_split_requested","feasible_split_forecast_requested","feasible_split_risk_requested")
    def key(r):return (r["arm"],r["mode"],r["breeding"],int(r["seed"]))
    for r in read(d/"population_trajectories.csv.gz"):
        if r["arm"] in originals:prior[key(r)]=r
    for r in read(d/"founders.csv.gz"):
        if r["arm"] in originals:prior_founders.setdefault(key(r),[]).append(tuple(r[k] for k in ("id","x","y","initial_local_food","low_opportunity","founder_strategy")))
    for r in read(d/"episodes.csv.gz"):
        if r["arm"] in originals:prior_pulses.setdefault(key(r),[]).append(tuple(r[k] for k in ("tick","x","y","input")))
    pw,ph=(5,7) if a.scale=="fine" else (20,14)
    base=dict(regrowth=.08,strategy="sharing",information_mode="truthful",message_cost=0,landscape="fixed",regional_learning=True,report_kind="region",patch_width=pw,patch_height=ph,message_range=12,planning=True,forward_evaluation=True,regional_objectives=True,opportunity_ecology="concentrated",opportunity_policy="shared",coordination="none")
    if a.climate!="constant":base.update(seasonal_ecology=a.climate,season_length=40,season_high=.12 if a.climate=="moderate" else .16,season_low=.04 if a.climate=="moderate" else 0)
    summary=[];windows=[];series=[];trajectories=[];episodes=[];founders=[];groups=[];facilities=[];alerts=[];signatures={};schedule={}
    mkeys=("deferred_created","deferred_coalesced","deferred_reviews","deferred_activated","deferred_ready","deferred_merged","deferred_birth_closed","deferred_expired","deferred_extinct","deferred_request_fulfilled","deferred_request_lapsed","deferred_request_active_checks","deferred_request_extra_units","infeasible_issuance_candidates","infeasible_requests_issued","infeasible_requests_suppressed","infeasible_active_checks","infeasible_active_extra_units","continuity_shortfalls","development_only_shortfalls","physical_capacity_conflicts","continuity_required_sum","development_required_sum","development_surplus_sum","risk_checks","risk_raised","risk_extra_units","forecast_observations","forecast_checks","forecast_reduced","forecast_avoided_units","expansion_requests","expansion_fulfilled","expansion_lapsed","expansion_active_checks","expansion_extra_net_units","target_allocation_checks","target_allocation_limited","target_allocation_units","target_stock_sum","target_requirement_sum","reserve_birth_attempts","reserve_birth_shortfalls","reserve_birth_blocked","reserve_birth_stock_sum","reserve_birth_target_sum","rotation_units","rotation_events","rotation_only_cost","rotation_remaining_life","ordinary_policy_blocked","ordinary_deposited","ordinary_consumed","ordinary_expired","ordinary_lost","ordinary_cost","ordinary_deposits","ordinary_eligible","ordinary_harvest","preservation_turns","preservation_opportunity_turns","preservation_small_harvest","preservation_eligible","preservation_capacity_bound","preservation_affordability_bound","preservation_facility_bound","preservation_capacity_lost_units","preservation_affordability_lost_units","preservation_full_agent_ticks","preservation_living_agent_ticks","breeding_eligible","breeding_blocked","births","starvation_deaths","age_deaths","opportunity_input","opportunity_recovered","opportunity_expired","energy_eaten","energy_regrown","renewal_attempts","renewal_blocked","actual_consumption","preservation_deposited","preservation_consumed","preservation_aged_consumed","preservation_expired","preservation_cost","preservation_lost","preservation_starvation_averted","joint_formed","facility_setup","facility_processed")
    for mode in (a.mode,):
      for breeding in (False,True):
       for arm,capacity in [(x,12) for x in (*originals,*("deferred_"+x for x in originals))]:
        for seed in range(1,11):
            defer=arm.startswith("deferred_");oldname=arm.removeprefix("deferred_");policy=oldname.removeprefix("feasible_split_");oldkey=(oldname,mode,str(int(breeding)),seed)
            path=checkpoint/f"{int(breeding)}_{arm}_{seed}.json.gz"
            cfg=Config(**base,mobilisation=mode,preservation="preserved",infrastructure="shared",seasonal_breeding=breeding,anticipatory_preservation=False,preservation_extension=24,preservation_surcharge=0,preservation_capacity=capacity,ordinary_preservation=True,seasonal_ordinary_preservation=False,reserve_rotation="none",reserve_aware_breeding=arm.endswith("requested"),reserve_target_allocation=True,expansion_reserve="requested",split_reserve_accounting=True,feasible_expansion_requests=True,deferred_development=defer,experiential_forecast=policy.startswith(("forecast_","risk_")),risk_sensitive_forecast=policy.startswith("risk_"),variable_winter=True)
            if path.exists():
                with gzip.open(path,"rt") as fh:r=json.load(fh)
            else:
                r=simulate(cfg,seed,400,1,verify=True)
                tmp=path.with_suffix(".tmp")
                with gzip.open(tmp,"wt") as fh:json.dump(r,fh,separators=(",",":"))
                tmp.replace(path)
            h=r["history"];f=r["founders"];assert all(t["rotation_units"]==t["rotation_events"]==t["rotation_only_cost"]==0 for t in h)
            sig=[tuple(x[k] for k in ("id","x","y","initial_local_food","low_opportunity","strategy")) for x in f];assert signatures.setdefault(seed,sig)==sig and [tuple(map(str,x)) for x in sig]==prior_founders[oldkey]
            pulse=[tuple(x[k] for k in ("tick","x","y","input")) for x in r["opportunities"]];assert len(pulse)==50 and h[-1]["opportunity_input"]==2000 and schedule.setdefault(seed,pulse)==pulse and [tuple(map(str,x)) for x in pulse]==prior_pulses[oldkey]
            weather=[h[t]["winter_weather"] for t in (80,160,240,320,400)]
            assert weather[0]=="regular" and sorted(weather[1:])==["harsh","harsh","mild","mild"]
            assert abs(sum(t["regrowth_rate"] for t in h[1:])/400-.08)<1e-9
            for year,kind in enumerate(weather):
                assert h[80*(year+1)]["opportunity_input"]-h[80*year]["opportunity_input"]=={"regular":400,"harsh":300,"mild":500}[kind]
            assert ";".join(weather)==prior[oldkey]["weather_sequence"]
            if defer:
                control_path=checkpoint/f"{int(breeding)}_{oldname}_{seed}.json.gz"
                with gzip.open(control_path,"rt") as fh:control=json.load(fh)
                # Negative controls within the no-rotation 24-tick ecology, not against V042.
                old_h=control["history"]
                check_h=h if breeding else h[:21]
                check_old=old_h if breeding else old_h[:21]
                assert check_h==check_old,(mode,arm,seed,"within-lifetime history regression")
            meta=dict(scale=a.scale,strategy="sharing",climate=a.climate,mode=mode,arm=arm,breeding=int(breeding),capacity=capacity,extension=24,surcharge=0,ordinary_enabled=1,seasonal_ordinary=0,rotation_mode="none",reserve_aware=int(arm.endswith("requested")),reserve_target=1,expansion_mode="requested" if arm.endswith("requested") else "none",forecast_mode=int(policy.startswith(("forecast_","risk_"))),weather_sequence=";".join(weather),risk_mode=int(policy.startswith("risk_")),split_reserve=1,feasible_requests=1,deferred_development=int(defer),seed=seed)
            summary.append(dict(**meta,population_ticks=sum(t["population"] for t in h),survived=r["survived_horizon"],extinction_tick=r["extinction_tick"],peak_population=r["peak_population"],**h[-1]))
            for start in range(0,400,40):
                end=start+40;pop=h[start]["population"];endpop=h[end]["population"]
                windows.append(dict(**meta,year=start//80+1,season="summer" if start%80==0 else "winter",weather=h[end]["winter_weather"],start=start,end=end,start_population=pop,end_population=endpop,
                    nadir=min(t["population"] for t in h[start:end+1]),population_ticks=sum(t["population"] for t in h[start+1:end+1]),retention=endpop/pop if pop else None,
                    start_ordinary_stock=h[start]["ordinary_stock"],end_ordinary_stock=h[end]["ordinary_stock"],start_stock=h[start]["preservation_stock"],end_stock=h[end]["preservation_stock"],start_body=h[start]["body_energy"],end_body=h[end]["body_energy"],start_stock_per_capita=h[start]["preservation_stock"]/pop if pop else None,end_stock_per_capita=h[end]["preservation_stock"]/endpop if endpop else None,start_food=h[start]["food"],end_food=h[end]["food"],**{k:h[end][k]-h[start][k] for k in mkeys}))
            series.extend(dict(**meta,**t) for t in h if t["tick"]%20==0)
            trajectories.append(dict(**meta,**{str(t["tick"]):t["population"] for t in h}))
            founders.extend(dict(**meta,**{("founder_strategy" if k=="strategy" else k):v for k,v in x.items()}) for x in f)
            episodes.extend(dict(**meta,**x) for x in r["opportunities"]);groups.extend(dict(**meta,**x) for x in r["joint_events"]);facilities.extend(dict(**meta,**x) for x in r["facilities"]);alerts.extend(dict(**meta,**x) for x in r["alerts"])
            print(a.scale,mode,int(breeding),arm,seed,"verified",flush=True)
        print(a.scale,a.climate,mode,breeding,arm,"10 verified",flush=True)
    for name,rows in (("summary.csv",summary),("windows.csv",windows),("timeseries.csv.gz",series),("population_trajectories.csv.gz",trajectories),("founders.csv.gz",founders),("episodes.csv.gz",episodes),("groups.csv.gz",groups),("facilities.csv.gz",facilities),("alerts.csv.gz",alerts)):write(a.out/name,rows)
    (a.out/"manifest.json").write_text(json.dumps(dict(version=VERSION,scale=a.scale,climate=a.climate,steps=400,seeds=list(range(1,11)),runs=len(summary),base=base,full_seasonal_pair_checks=30,first_20_tick_pair_checks=30,archived_exogenous_checks=120,extension=24,rotation_mode="none"),indent=2)+"\n")
if __name__=="__main__":main()
