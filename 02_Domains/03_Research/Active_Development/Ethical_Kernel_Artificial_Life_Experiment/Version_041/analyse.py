"""Matched V041 analysis, without optimisation, pooling matched landscape/mode/seed strata."""
from itertools import product
from collections import Counter
from pathlib import Path
import statistics as st
from compare import read,write

ORIGINAL=("feasible_split_requested","feasible_split_forecast_requested","feasible_split_risk_requested")
ARMS=ORIGINAL+tuple("deferred_"+a for a in ORIGINAL)
METRICS=("deferred_created","deferred_coalesced","deferred_reviews","deferred_activated","deferred_ready","deferred_merged","deferred_birth_closed","deferred_expired","deferred_extinct","deferred_pending","deferred_request_pending","deferred_request_fulfilled","deferred_request_lapsed","deferred_request_active_checks","deferred_request_extra_units","infeasible_issuance_candidates","infeasible_requests_issued","infeasible_requests_suppressed","infeasible_active_checks","infeasible_active_extra_units","expansion_active_checks","population_ticks","population","peak_population","births","starvation_deaths","age_deaths","preservation_cost","preservation_expired","preservation_consumed","preservation_stock","ordinary_cost","ordinary_expired","ordinary_consumed","reserve_birth_attempts","reserve_birth_shortfalls","reserve_birth_blocked","continuity_shortfalls","development_only_shortfalls","physical_capacity_conflicts","continuity_required_sum","development_required_sum","development_surplus_sum","expansion_requests","expansion_fulfilled","expansion_lapsed","expansion_pending","expansion_extra_net_units")
def key(r):return tuple(r[k] for k in ("scale","mode","breeding","seed","arm"))
def mean(rows,k):return st.mean(float(r[k]) for r in rows)
def main():
    summary=[];windows=[];trajectories=[];sampled_differences=Counter();sampled_fields=set()
    for scale,mode in product(("fine","broad"),("none","joint")):
        d=Path(f"comparison_{scale}_{mode}")
        summary+=read(d/"summary.csv");windows+=read(d/"windows.csv");trajectories+=read(d/"population_trajectories.csv.gz")
        # Post-trial audit: distinguish changed coordination/accounting fields from unchanged physical statistics.
        sampled=read(d/"timeseries.csv.gz")
        sampled_index={(r["arm"],r["breeding"],r["seed"],r["tick"]):r for r in sampled}
        for r in sampled:
            if not r["arm"].startswith("deferred_"):continue
            arm=r["arm"].removeprefix("deferred_")
            old=sampled_index[arm,r["breeding"],r["seed"],r["tick"]]
            for k,v in r.items():
                if k in ("arm","deferred_development"):continue
                sampled_fields.add(k)
                sampled_differences[r["breeding"],arm,k]+=int(v!=old[k])

    assert len(summary)==480 and len(windows)==4800 and len(trajectories)==480
    trajectory_index={key(r):r for r in trajectories};assert len(trajectory_index)==480
    index={key(r):r for r in summary};assert len(index)==480
    weather={}
    for r in summary:
        assert weather.setdefault(r["seed"],r["weather_sequence"])==r["weather_sequence"]
        r["survival"]=int(r["survived"]=="True")
    metrics=("survival",)+METRICS
    paired=[];trajectory_checks=[]
    for scale,mode,breeding,seed,arm in product(("fine","broad"),("none","joint"),("0","1"),map(str,range(1,11)),ORIGINAL):
        b=index[scale,mode,breeding,seed,arm]
        a=index[scale,mode,breeding,seed,"deferred_"+arm]
        row=dict(scale=scale,mode=mode,breeding=breeding,seed=seed,policy=arm,**{k:float(a[k])-float(b[k]) for k in metrics})
        at,bt=trajectory_index[key(a)],trajectory_index[key(b)]
        first_difference=next((t for t in range(401) if at[str(t)]!=bt[str(t)]),None)
        trajectory_checks.append(dict(scale=scale,mode=mode,breeding=breeding,seed=seed,policy=arm,full_population_trajectory_match=int(first_difference is None),first_difference_tick=first_difference,material_summary_match=int(all(row[k]==0 for k in ("survival","population_ticks","population","peak_population","births","starvation_deaths","age_deaths","preservation_cost","preservation_expired","preservation_consumed","preservation_stock","ordinary_cost","ordinary_expired","ordinary_consumed")))))
        if breeding=="1":
            assert all(row[k]==0 for k in metrics) and first_difference is None
        paired.append(row)
    outcomes=[];contrasts=[];strata=[];season=[];harsh=[];recovery=[]
    for breeding,arm in product(("0","1"),ARMS):
        g=[r for r in summary if r["breeding"]==breeding and r["arm"]==arm];assert len(g)==40
        row=dict(breeding=breeding,arm=arm,n=len(g),survived=sum(r["survival"] for r in g),**{k:mean(g,k) for k in METRICS})
        outcomes.append(row)
        print(breeding,arm,row["survived"],round(row["population_ticks"],1),round(row["population"],2),round(row["preservation_cost"],2),round(row["continuity_shortfalls"],2),round(row["development_only_shortfalls"],2),round(row["physical_capacity_conflicts"],2))
        for scale,mode in product(("fine","broad"),("none","joint")):
            z=[r for r in g if r["scale"]==scale and r["mode"]==mode];assert len(z)==10
            strata.append(dict(scale=scale,mode=mode,breeding=breeding,arm=arm,n=len(z),survived=sum(r["survival"] for r in z),**{k:mean(z,k) for k in METRICS}))
        w=[r for r in windows if r["breeding"]==breeding and r["arm"]==arm]
        for year,phase in product(map(str,range(1,6)),("summer","winter")):
            z=[r for r in w if r["year"]==year and r["season"]==phase];assert len(z)==40
            season.append(dict(breeding=breeding,arm=arm,year=year,season=phase,n=len(z),alive_end=sum(int(r["end_population"])>0 for r in z),**{k:mean(z,k) for k in ("deferred_created","deferred_coalesced","deferred_reviews","deferred_activated","deferred_ready","deferred_merged","deferred_birth_closed","deferred_expired","deferred_extinct","deferred_request_fulfilled","deferred_request_lapsed","deferred_request_active_checks","deferred_request_extra_units","infeasible_issuance_candidates","infeasible_requests_issued","infeasible_requests_suppressed","infeasible_active_checks","infeasible_active_extra_units","start_population","end_population","population_ticks","start_stock","end_stock","births","starvation_deaths","preservation_cost","preservation_expired","reserve_birth_attempts","reserve_birth_blocked","continuity_shortfalls","development_only_shortfalls","physical_capacity_conflicts","expansion_requests","expansion_fulfilled","expansion_lapsed")}))
        h=[r for r in w if r["weather"]=="harsh"];assert len(h)==80
        living=[r for r in h if int(r["start_population"])>0]
        harsh.append(dict(breeding=breeding,arm=arm,n_scheduled=len(h),n_start_alive=len(living),n_end_alive=sum(int(r["end_population"])>0 for r in h),mean_start_population=mean(h,"start_population"),mean_end_population=mean(h,"end_population"),mean_retention=mean(living,"retention") if living else None))
        widx={(key(r),int(r["year"]),r["season"]):r for r in w}
        follow=[widx[key(r),int(r["year"])+1,"summer"] for r in h if int(r["year"])<5]
        live=[r for r in follow if int(r["start_population"])>0]
        recovery.append(dict(breeding=breeding,arm=arm,n_scheduled=len(follow),n_start_alive=len(live),n_end_alive=sum(int(r["end_population"])>0 for r in follow),mean_start_population=mean(follow,"start_population"),mean_end_population=mean(follow,"end_population"),mean_retention=mean(live,"retention") if live else None))
    for breeding,arm in product(("0","1"),ORIGINAL):
        g=[r for r in paired if r["breeding"]==breeding and r["policy"]==arm];assert len(g)==40
        contrasts.append(dict(breeding=breeding,policy=arm,n=len(g),improved_survival=sum(r["survival"]>0 for r in g),lost_survival=sum(r["survival"]<0 for r in g),**{k:mean(g,k) for k in metrics}))
    sampled_audit=[dict(breeding=b,policy=a,field=k,paired_sample_rows=840,differences=sampled_differences[b,a,k]) for b,a,k in product(("0","1"),ORIGINAL,sorted(sampled_fields))]
    for n,rows in (("sampled_field_differences.csv",sampled_audit),("trajectory_matches.csv",trajectory_checks),("outcomes.csv",outcomes),("outcomes_by_stratum.csv",strata),("contrasts.csv",contrasts),("paired_deltas.csv",paired),("season_windows.csv",season),("harsh_winter_outcomes.csv",harsh),("post_harsh_summer_outcomes.csv",recovery),("all_windows.csv.gz",windows)):
        write(Path(n),rows)

if __name__=="__main__":main()
