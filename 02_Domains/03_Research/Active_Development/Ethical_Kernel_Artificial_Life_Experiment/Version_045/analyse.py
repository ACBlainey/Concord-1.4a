"""V045 preregistered amplitude sweep, nested exogenous attempts and transition brackets."""
import argparse,gzip,json
from pathlib import Path
from statistics import mean
from itertools import product
from collections import defaultdict
from compare import read,write,ARMS,SEEDS
LEVELS=(100,80,60,40,20,0)
METRICS=("survival","observed_survival_ticks","population_ticks","population","peak_population","births","starvation_deaths","starvation_per_1000_pop_ticks","mature_cohort_mean_lifespan","survive_age25_pct","survive_age50_pct","survive_age75_pct","low_founder_mean_lifespan","other_founder_mean_lifespan","low_founder_survive75_pct","other_founder_survive75_pct","low_founder_starved_pct","other_founder_starved_pct","transfer_count","energy_transferred","transfer_cost","messages_sent","messages_received","region_novel_reports","remote_plans_started","opportunity_remote_actions","opportunity_recovered","energy_eaten","energy_regrown","renewal_attempts","renewal_blocked","preservation_stock","preservation_cost","preservation_expired","rotation_units","rotation_only_cost","continuity_shortfalls","physical_capacity_conflicts","deferred_activated","deferred_request_fulfilled","deferred_request_lapsed")
CONTRASTS={"aid_personal":("B","A"),"info_independent":("C","A"),"combined":("D","A"),"info_sharers":("D","B"),"aid_informed":("D","C")}
def avg(rows,k):return mean(float(r[k]) for r in rows)
def key(r):return (r["scale"],int(r["seed"]),int(r["amplitude"]),r["arm"])
def outcome(r):
    r["survival"]=int(r["survived"]=="True")
    r["observed_survival_ticks"]=400 if r["survival"] else int(r["extinction_tick"])
    return r
def main():
    p=argparse.ArgumentParser();p.add_argument("--prior",type=Path,default=Path("../V044"));a=p.parse_args()
    rows=[];attempts={};baseline_attempts=[];checks=[]
    for scale in ("fine","broad"):
        d=a.prior/f"comparison_{scale}_expiry"
        baserows=[r for r in read(d/"summary.csv") if r["breeding"]=="0"]
        assert len(baserows)==80
        rows.extend(dict(**r,amplitude=100) for r in baserows)
        prior_samples={(int(r["seed"]),int(r["tick"])):int(r["renewal_attempts"]) for r in read(d/"timeseries.csv.gz") if r["breeding"]=="0" and r["arm"]=="A"}
        for seed in SEEDS:
            q=d/"checkpoints"/f"0_A_{seed}.json.gz"
            with gzip.open(q,"rt") as f:r=json.load(f)
            v=[t["renewal_attempts"] for t in r["history"]]
            assert len(v)==401 and all(v[t]==prior_samples[seed,t] for t in range(0,401,20))
            attempts[scale,100,seed]=v;baseline_attempts.append(dict(scale=scale,amplitude=100,seed=seed,**{str(t):x for t,x in enumerate(v)}))
        for level in LEVELS[1:]:
            d=Path(f"comparison_{scale}_{level:03d}")
            batch=read(d/"summary.csv");assert len(batch)==80
            rows+=batch
            for r in read(d/"renewal_trajectories.csv.gz"):
                seed=int(r["seed"]);attempts[scale,level,seed]=[int(r[str(t)]) for t in range(401)]
        for seed in SEEDS:
            for hi,lo in zip(LEVELS,LEVELS[1:]):
                x,y=attempts[scale,hi,seed],attempts[scale,lo,seed]
                assert all(x[t]-x[t-1]>=y[t]-y[t-1] for t in range(1,401)),(scale,seed,hi,lo)
                checks.append(dict(scale=scale,seed=seed,higher=hi,lower=lo,upper_renewal_attempts=x[-1],lower_renewal_attempts=y[-1],nested_every_tick=1))
    assert len(rows)==960 and len(checks)==200
    ix={key(r):outcome(r) for r in rows};assert len(ix)==960
    for r in rows:assert int(r["renewal_attempts"])==attempts[r["scale"],int(r["amplitude"]),int(r["seed"])][-1]
    out=[];strata=[];contrasts=[];paired=[];interactions=[];adjacent=[];individual=[];brackets=[];reversals=[];margin=[]
    for level,arm in product(LEVELS,ARMS):
        g=[r for r in rows if int(r["amplitude"])==level and r["arm"]==arm];assert len(g)==40
        def summary(g):
            live=sum(r["survival"] for r in g)
            return dict(n=len(g),survived=live,extinct=len(g)-live,**{m:avg(g,m) for m in METRICS})
        out.append(dict(amplitude=level,arm=arm,**summary(g)))
        for scale,ss in product(("fine","broad"),("bridge","holdout")):
            z=[r for r in g if r["scale"]==scale and r["seed_set"]==ss];assert len(z)==10
            strata.append(dict(amplitude=level,arm=arm,scale=scale,seed_set=ss,**summary(z)))
    for scale,seed,level in product(("fine","broad"),SEEDS,LEVELS):
        z={arm:ix[scale,seed,level,arm] for arm in ARMS}
        meta=dict(scale=scale,seed=seed,seed_set=z["A"]["seed_set"],amplitude=level)
        for name,(a,b) in CONTRASTS.items():
            paired.append(dict(**meta,contrast=name,**{m:float(z[a][m])-float(z[b][m]) for m in METRICS}))
        interactions.append(dict(**meta,**{m:float(z["D"][m])-float(z["B"][m])-float(z["C"][m])+float(z["A"][m]) for m in METRICS}))
    for level,name in product(LEVELS,CONTRASTS):
        g=[r for r in paired if r["amplitude"]==level and r["contrast"]==name];assert len(g)==40
        contrasts.append(dict(amplitude=level,contrast=name,n=40,gained_survival=sum(r["survival"]>0 for r in g),lost_survival=sum(r["survival"]<0 for r in g),**{m:avg(g,m) for m in METRICS}))
    for arm in ARMS:
        curve=[next(r["survived"] for r in out if r["amplitude"]==l and r["arm"]==arm) for l in LEVELS]
        for label,condition in (("first_failure",lambda s:s<40),("below_90pct",lambda s:s<36),("below_50pct",lambda s:s<20),("zero_survival",lambda s:s==0)):
            idx=next((i for i,s in enumerate(curve) if condition(s)),None)
            brackets.append(dict(arm=arm,threshold=label,first_crossing_amplitude=LEVELS[idx] if idx is not None else None,previous_amplitude=LEVELS[idx-1] if idx is not None and idx>0 else None,previous_survival=curve[idx-1] if idx is not None and idx>0 else None,crossing_survival=curve[idx] if idx is not None else None,status="crossed" if idx is not None else "not_observed"))
        for j,(hi,lo) in enumerate(zip(LEVELS,LEVELS[1:])):
            n=curve[j+1]-curve[j]
            pairs=[(ix[s,seed,hi,arm],ix[s,seed,lo,arm]) for s,seed in product(("fine","broad"),SEEDS)]
            adjacent.append(dict(arm=arm,higher=hi,lower=lo,higher_survived=curve[j],lower_survived=curve[j+1],lost_survival=sum(x["survival"] and not y["survival"] for x,y in pairs),gained_survival=sum(y["survival"] and not x["survival"] for x,y in pairs),population_ticks_delta=mean(float(y["population_ticks"])-float(x["population_ticks"]) for x,y in pairs)))
            if n>0:reversals.append(dict(arm=arm,higher=hi,lower=lo,survival_increase=n))
        for scale,seed in product(("fine","broad"),SEEDS):
            z=[ix[scale,seed,l,arm]["survival"] for l in LEVELS];first=next((j for j,v in enumerate(z) if not v),None)
            recovered=[LEVELS[j] for j in range(first+1,len(z)) if z[j]] if first is not None else []
            individual.append(dict(scale=scale,seed=seed,arm=arm,**{f"survived_{l}":v for l,v in zip(LEVELS,z)},first_failure_amplitude=LEVELS[first] if first is not None else None,recovered_lower_amplitudes=";".join(map(str,recovered)),reentrant=int(bool(recovered))))
    for level in LEVELS:
        g=[r for r in interactions if r["amplitude"]==level];assert len(g)==40
        margin.append(dict(amplitude=level,n=40,**{m:avg(g,m) for m in METRICS}))
    for name,g in (("outcomes.csv",out),("outcomes_by_stratum.csv",strata),("paired_contrasts.csv",paired),("contrasts.csv",contrasts),("paired_interactions.csv",interactions),("interactions.csv",margin),("adjacent_levels.csv",adjacent),("world_response_curves.csv",individual),("transition_brackets.csv",brackets),("renewal_nesting_checks.csv",checks),("baseline_renewal_trajectories.csv.gz",baseline_attempts),("survival_reversals.csv",reversals)):
        write(Path(name),g)
    for level in LEVELS:
        g=[r for r in out if r["amplitude"]==level]
        print(level,[(r["arm"],r["survived"],round(r["population_ticks"],1),round(r["mature_cohort_mean_lifespan"],2)) for r in g])
    print("reentrant world curves",sum(r["reentrant"] for r in individual),"/",len(individual),"aggregate reversals",reversals)
    print("960 response points; 800 new, 160 archived; 200 matched adjacent nesting checks verified at every tick.")
if __name__=="__main__":main()
