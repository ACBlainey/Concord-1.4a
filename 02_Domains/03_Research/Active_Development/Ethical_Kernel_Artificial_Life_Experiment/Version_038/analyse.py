"""Matched variable-winter comparison comparison."""
import statistics as st
from pathlib import Path
from itertools import product
from compare import read,write
def main():
    summary=[];windows=[]
    for scale,mode in product(("fine","broad"),("none","joint")):
        d=Path(f"comparison_{scale}_{mode}")
        summary+=read(d/"summary.csv");windows+=read(d/"windows.csv")
    assert len(summary)==480 and len(windows)==4800
    key=lambda r:(r["scale"],r["seed"],r["climate"],r["mode"],r["breeding"],r["arm"])
    idx={key(r):r for r in summary};assert len(idx)==480
    first={key(r):r for r in windows if r["year"]=="1" and r["season"]=="winter"}
    last={key(r):r for r in windows if r["year"]=="5" and r["season"]=="winter"}
    for r in summary:
        w=first[key(r)]
        for k in ("start_population","end_population","start_stock","end_stock","start_stock_per_capita","preservation_consumed","preservation_expired","starvation_deaths"):
            r["first_winter_"+k]=w[k]
        r["first_winter_survived"]=int(int(w["end_population"])>0)
        r["survival"]=int(r["survived"]=="True")
    metrics=("risk_checks","risk_raised","risk_extra_units","forecast_observations","forecast_checks","forecast_reduced","forecast_avoided_units","expansion_requests","expansion_fulfilled","expansion_lapsed","expansion_active_checks","expansion_extra_net_units","target_allocation_checks","target_allocation_limited","target_allocation_units","target_stock_sum","target_requirement_sum","reserve_birth_attempts","reserve_birth_shortfalls","reserve_birth_blocked","reserve_birth_stock_sum","reserve_birth_target_sum","rotation_units","rotation_events","rotation_only_cost","rotation_remaining_life","ordinary_policy_blocked","ordinary_deposited","ordinary_consumed","ordinary_expired","ordinary_lost","ordinary_cost","ordinary_deposits","ordinary_eligible","ordinary_harvest","ordinary_stock","preservation_turns","preservation_opportunity_turns","preservation_small_harvest","preservation_eligible","preservation_capacity_bound","preservation_affordability_bound","preservation_facility_bound","preservation_capacity_lost_units","preservation_affordability_lost_units","preservation_peak_inventory","preservation_full_agent_ticks","preservation_living_agent_ticks","survival","population_ticks","population","births","starvation_deaths","preservation_deposited","preservation_consumed","preservation_aged_consumed","preservation_expired","preservation_lost","preservation_cost","preservation_stock","first_winter_survived","first_winter_start_population","first_winter_end_population","first_winter_start_stock","first_winter_end_stock","first_winter_preservation_consumed","first_winter_preservation_expired")
    arms=("target","requested","forecast_target","forecast_requested","risk_target","risk_requested")
    outcomes=[];contrasts=[];paired=[];season=[]
    for climate,mode,breeding in product(("moderate",),("none","joint"),("0","1")):
      for arm in arms:
        g=[r for r in summary if key(r)[2:]==(climate,mode,breeding,arm)];assert len(g)==20
        row=dict(climate=climate,mode=mode,breeding=breeding,arm=arm,n=20,**{k:st.mean(float(r[k]) for r in g) for k in metrics})
        row["survived"]=sum(r["survival"] for r in g);row["first_winter_alive"]=sum(r["first_winter_survived"] for r in g)
        stock=[float(r["first_winter_start_stock_per_capita"]) for r in g if r["first_winter_start_stock_per_capita"]!=""]
        row["first_winter_stock_per_capita"]=st.mean(stock) if stock else None
        outcomes.append(row);print(climate,mode,breeding,arm,row["survived"],row["first_winter_alive"],round(row["population_ticks"]),round(row["first_winter_start_stock"],1),round(row["preservation_consumed"],1),flush=True)
        for year,phase in product(range(1,6),("summer","winter")):
            xs=[r for r in windows if key(r)[2:]==(climate,mode,breeding,arm) and int(r["year"])==year and r["season"]==phase]
            assert len(xs)==20
            season.append(dict(climate=climate,mode=mode,breeding=breeding,arm=arm,year=year,season=phase,alive_end=sum(int(r["end_population"])>0 for r in xs),**{k:st.mean(float(r[k]) for r in xs) for k in ("start_population","end_population","start_stock","end_stock","start_ordinary_stock","end_ordinary_stock","expansion_requests","expansion_fulfilled","expansion_lapsed","expansion_extra_net_units","target_allocation_checks","target_allocation_units","reserve_birth_attempts","reserve_birth_blocked","rotation_units","rotation_only_cost","ordinary_consumed","ordinary_expired","ordinary_cost","births","starvation_deaths","preservation_consumed","preservation_expired","preservation_cost")}))
      for label,t,b in (("forecast_target","forecast_target","target"),("forecast_requested","forecast_requested","requested"),("risk_target","risk_target","forecast_target"),("risk_requested","risk_requested","forecast_requested"),("risk_vs_fixed_target","risk_target","target"),("risk_vs_fixed_requested","risk_requested","requested")):
        rows=[]
        for scale,seed in product(("fine","broad"),map(str,range(1,11))):
            x,y=idx[scale,seed,climate,mode,breeding,t],idx[scale,seed,climate,mode,breeding,b]
            rows.append(dict(climate=climate,mode=mode,breeding=breeding,contrast=label,scale=scale,seed=seed,**{k:float(x[k])-float(y[k]) for k in metrics}))
        paired.extend(rows);contrasts.append(dict(climate=climate,mode=mode,breeding=breeding,contrast=label,n=len(rows),**{k:st.mean(r[k] for r in rows) for k in metrics}))
    for climate,mode,arm in product(("moderate",),("none","joint"),arms):
        rows=[]
        for scale,seed in product(("fine","broad"),map(str,range(1,11))):
            x,y=idx[scale,seed,climate,mode,"1",arm],idx[scale,seed,climate,mode,"0",arm]
            rows.append(dict(climate=climate,mode=mode,breeding="1-0",contrast="breeding_"+arm,scale=scale,seed=seed,**{k:float(x[k])-float(y[k]) for k in metrics}))
        paired.extend(rows);contrasts.append(dict(climate=climate,mode=mode,breeding="1-0",contrast="breeding_"+arm,n=len(rows),**{k:st.mean(r[k] for r in rows) for k in metrics}))
    # The archive has exact regular-weather equivalents for every run.
    regular={}
    for scale in ("fine","broad"):
        for ver in ("035","037"):
            for r in read(Path(f"../alife_v{ver}/comparison_{scale}_moderate/summary.csv")):
                if r["arm"] in arms:regular[key(r)]=r
    weather_by_seed={}
    regular_pairs=[]
    for r in summary:
        assert weather_by_seed.setdefault(r["seed"],r["weather_sequence"])==r["weather_sequence"]
        old=regular[key(r)]
        regular_pairs.append(dict(scale=r["scale"],mode=r["mode"],breeding=r["breeding"],arm=r["arm"],seed=r["seed"],weather_sequence=r["weather_sequence"],survival=r["survival"]-int(old["survived"]=="True"),**{k:float(r[k])-float(old[k]) for k in ("population_ticks","population","births","preservation_expired","preservation_cost")}))
    harsh=[];recovery=[]
    for mode,breeding,arm in product(("none","joint"),("0","1"),arms):
        xs=[r for r in windows if r["mode"]==mode and r["breeding"]==breeding and r["arm"]==arm and r["weather"]=="harsh"];assert len(xs)==40
        living=[r for r in xs if int(r["start_population"])>0]
        row=dict(mode=mode,breeding=breeding,arm=arm,n_scheduled=len(xs),n_start_alive=len(living),n_end_alive=sum(int(r["end_population"])>0 for r in xs),mean_start_population=st.mean(float(r["start_population"]) for r in xs),mean_end_population=st.mean(float(r["end_population"]) for r in xs),mean_retention=st.mean(float(r["retention"]) for r in living) if living else None,starvation_deaths=st.mean(float(r["starvation_deaths"]) for r in xs))
        harsh.append(row)
        following=[]
        for r in xs:
            if int(r["year"])==5:continue
            nxt=next(w for w in windows if key(w)==key(r) and int(w["year"])==int(r["year"])+1 and w["season"]=="summer")
            following.append(nxt)
        live=[r for r in following if int(r["start_population"])>0]
        recovery.append(dict(mode=mode,breeding=breeding,arm=arm,n_scheduled=len(following),n_start_alive=len(live),n_end_alive=sum(int(r["end_population"])>0 for r in following),mean_start_population=st.mean(float(r["start_population"]) for r in following),mean_end_population=st.mean(float(r["end_population"]) for r in following),mean_retention=st.mean(float(r["retention"]) for r in live) if live else None))
    write(Path("regular_vs_variable_paired.csv"),regular_pairs)
    write(Path("harsh_winter_outcomes.csv"),harsh)
    write(Path("post_harsh_summer_outcomes.csv"),recovery)
    for name,rows in (("outcomes.csv",outcomes),("contrasts.csv",contrasts),("paired_deltas.csv",paired),("season_windows.csv",season),("all_windows.csv.gz",windows)):write(Path(name),rows)
if __name__=="__main__":main()
