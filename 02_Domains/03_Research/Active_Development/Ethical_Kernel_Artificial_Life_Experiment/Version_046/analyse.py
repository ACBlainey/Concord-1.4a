"""V046 fine amplitude refinement: independent seed-set comparisons and planning margins."""
import argparse,gzip,json,random
from pathlib import Path
from statistics import mean
from itertools import product
from collections import defaultdict
from compare import read,write,ARMS,SEEDS,BRIDGE,FRESH,LEVELS,ENDPOINTS
METRICS=("survival","observed_survival_ticks","population_ticks","population","peak_population","births","starvation_deaths","starvation_per_1000_pop_ticks","mature_cohort_mean_lifespan","survive_age25_pct","survive_age50_pct","survive_age75_pct","low_founder_mean_lifespan","other_founder_mean_lifespan","low_founder_survive75_pct","other_founder_survive75_pct","low_founder_starved_pct","other_founder_starved_pct","transfer_count","energy_transferred","transfer_cost","messages_sent","messages_received","region_novel_reports","remote_plans_started","opportunity_remote_actions","opportunity_recovered","energy_eaten","energy_regrown","renewal_attempts","renewal_blocked","preservation_stock","preservation_cost","preservation_expired","rotation_units","rotation_only_cost","continuity_shortfalls","physical_capacity_conflicts","deferred_activated","deferred_request_fulfilled","deferred_request_lapsed")
CONTRASTS={"aid_personal":("B","A"),"info_independent":("C","A"),"combined":("D","A"),"info_sharers":("D","B"),"aid_informed":("D","C")}
def avg(rows,k):return mean(float(r[k]) for r in rows)
def key(r):return (r["scale"],int(r["seed"]),int(r["amplitude"]),r["arm"])
def outcome(r):
    r["survival"]=int(r["survived"]=="True")
    r["observed_survival_ticks"]=400 if r["survival"] else int(r["extinction_tick"])
    return r
def main():
    p=argparse.ArgumentParser();p.add_argument("--prior",type=Path,default=Path("../V045"));p.add_argument("--baseline",type=Path,default=Path("../V044"));a=p.parse_args()
    sets={"bridge":BRIDGE,"fresh":FRESH,"pooled":SEEDS}
    scales=("fine","broad")
    rows=[];attempts={};checks=[];signatures={};sigchecks=[];origin=[]
    for scale in scales:
        for lev in LEVELS:
            cur=Path(f"comparison_{scale}_{lev:03d}")
            sources=[(cur,FRESH if lev in ENDPOINTS else SEEDS,"new")]
            if lev in ENDPOINTS:
                prior=a.baseline/f"comparison_{scale}_expiry" if lev==100 else a.prior/f"comparison_{scale}_{lev:03d}"
                sources.append((prior,BRIDGE,"archived"))
            for d,seeds,source in sources:
                relevant=lambda r:int(r["seed"]) in seeds and r["breeding"]=="0"
                batch=[dict(r,amplitude=str(lev),seed_set="bridge" if int(r["seed"]) in BRIDGE else "fresh",origin=source) for r in read(d/"summary.csv") if relevant(r)]
                assert len(batch)==len(seeds)*4,(d,len(batch),len(seeds))
                rows+=batch;origin.append(dict(scale=scale,amplitude=lev,source=source,path=str(d),n=len(batch)))
                fp=a.prior/"baseline_renewal_trajectories.csv.gz" if source=="archived" and lev==100 else d/"renewal_trajectories.csv.gz"
                for r in read(fp):
                    if int(r["seed"]) in seeds and r["scale"]==scale:
                        k=scale,lev,int(r["seed"]); assert k not in attempts
                        attempts[k]=[int(r[str(t)]) for t in range(401)]
                # Compare founder and pulse inputs across scale/seed/arm/level.
                sig=defaultdict(list)
                for field,cols in (("founders",("id","x","y","initial_local_food","low_opportunity","initial_high_patch")),("episodes",("tick","x","y","input"))):
                    for r in read(d/f"{field}.csv.gz"):
                        if relevant(r):sig[field,int(r["seed"]),r["arm"]].append(tuple(r[c] for c in cols))
                for r in batch:
                    seed=int(r["seed"]);arm=r["arm"]
                    signature=(tuple(sig["founders",seed,arm]),tuple(sig["episodes",seed,arm]),r["weather_sequence"])
                    assert len(signature[0])==60 and len(signature[1])==50,(scale,lev,seed,arm)
                    assert signatures.setdefault((scale,seed),signature)==signature,(scale,lev,seed,arm)
                    sigchecks.append(dict(scale=scale,amplitude=lev,seed=seed,arm=arm,source=source,founder_pulse_weather_match=1))
    assert len(rows)==2400 and len(attempts)==600 and len(sigchecks)==2400
    assert sum(r["origin"]=="new" for r in rows)==1920
    ix={key(r):outcome(r) for r in rows};assert len(ix)==2400
    for r in rows:assert int(r["renewal_attempts"])==attempts[r["scale"],int(r["amplitude"]),int(r["seed"])][-1]
    for scale,seed in product(scales,SEEDS):
        for hi,lo in zip(LEVELS,LEVELS[1:]):
            x,y=attempts[scale,hi,seed],attempts[scale,lo,seed]
            assert len(x)==len(y)==401 and all(x[t]-x[t-1]>=y[t]-y[t-1] for t in range(1,401)),(scale,seed,hi,lo)
            checks.append(dict(scale=scale,seed=seed,higher=hi,lower=lo,upper_renewal_attempts=x[-1],lower_renewal_attempts=y[-1],nested_every_tick=1))
    assert len(checks)==560
    out=[];strata=[];paired=[];contrasts=[];introws=[];interactions=[];adjacent=[];individual=[];brackets=[];reversals=[];tails=[];boot=[]
    def summary(g):
        live=sum(r["survival"] for r in g)
        return dict(n=len(g),survived=live,extinct=len(g)-live,**{m:avg(g,m) for m in METRICS})
    for setname,seeds in sets.items():
        n=len(seeds)*2
        for lev,arm in product(LEVELS,ARMS):
            g=[ix[s,seed,lev,arm] for s,seed in product(scales,seeds)]
            out.append(dict(seed_set=setname,amplitude=lev,arm=arm,**summary(g)))
            for scale in scales:
                strata.append(dict(seed_set=setname,amplitude=lev,arm=arm,scale=scale,**summary([r for r in g if r["scale"]==scale])))
        for level in LEVELS:
            for scale,seed in product(scales,seeds):
                z={arm:ix[scale,seed,level,arm] for arm in ARMS};meta=dict(seed_set=setname,scale=scale,seed=seed,amplitude=level)
                if setname!="pooled":
                    for name,(a,b) in CONTRASTS.items():
                        paired.append(dict(**meta,contrast=name,**{m:float(z[a][m])-float(z[b][m]) for m in METRICS}))
                    introws.append(dict(**meta,**{m:float(z["D"][m])-float(z["B"][m])-float(z["C"][m])+float(z["A"][m]) for m in METRICS}))
            for name,(a,b) in CONTRASTS.items():
                g=[r for r in paired if r["amplitude"]==level and r["contrast"]==name and int(r["seed"]) in seeds];assert len(g)==n
                contrasts.append(dict(seed_set=setname,amplitude=level,contrast=name,n=n,gained_survival=sum(r["survival"]>0 for r in g),lost_survival=sum(r["survival"]<0 for r in g),**{m:avg(g,m) for m in METRICS}))
            g=[r for r in introws if r["amplitude"]==level and int(r["seed"]) in seeds];assert len(g)==n
            interactions.append(dict(seed_set=setname,amplitude=level,n=n,**{m:avg(g,m) for m in METRICS}))
        for arm in ARMS:
            curve=[next(r["survived"] for r in out if r["seed_set"]==setname and r["amplitude"]==l and r["arm"]==arm) for l in LEVELS]
            for label,cond in (("first_failure",lambda s:s<n),("below_90pct",lambda s:s<.9*n),("below_50pct",lambda s:s<.5*n),("zero_survival",lambda s:s==0)):
                j=next((i for i,v in enumerate(curve) if cond(v)),None)
                brackets.append(dict(seed_set=setname,arm=arm,threshold=label,n=n,first_crossing_amplitude=LEVELS[j] if j is not None else None,previous_amplitude=LEVELS[j-1] if j is not None and j>0 else None,previous_survival=curve[j-1] if j is not None and j>0 else None,crossing_survival=curve[j] if j is not None else None,status="crossed" if j is not None else "not_observed"))
            for threshold in (.9,.5):
                valid=[l for j,l in enumerate(LEVELS) if min(curve[:j+1])>=threshold*n]
                tails.append(dict(seed_set=setname,arm=arm,target_survival=threshold,n=n,lowest_tested_tail_amplitude=min(valid) if valid else None))
            for j,(hi,lo) in enumerate(zip(LEVELS,LEVELS[1:])):
                pairs=[(ix[s,seed,hi,arm],ix[s,seed,lo,arm]) for s,seed in product(scales,seeds)]
                adjacent.append(dict(seed_set=setname,arm=arm,higher=hi,lower=lo,higher_survived=curve[j],lower_survived=curve[j+1],lost_survival=sum(x["survival"] and not y["survival"] for x,y in pairs),gained_survival=sum(y["survival"] and not x["survival"] for x,y in pairs),population_ticks_delta=mean(float(y["population_ticks"])-float(x["population_ticks"]) for x,y in pairs)))
                if curve[j+1]>curve[j]:reversals.append(dict(seed_set=setname,arm=arm,higher=hi,lower=lo,survival_increase=curve[j+1]-curve[j]))
            if setname!="pooled":
                for scale,seed in product(scales,seeds):
                    z=[ix[scale,seed,l,arm]["survival"] for l in LEVELS];first=next((j for j,v in enumerate(z) if not v),None)
                    recovered=[LEVELS[j] for j in range(first+1,len(z)) if z[j]] if first is not None else []
                    individual.append(dict(seed_set=setname,scale=scale,seed=seed,arm=arm,**{f"survived_{l}":v for l,v in zip(LEVELS,z)},first_failure_amplitude=LEVELS[first] if first is not None else None,recovered_lower_amplitudes=";".join(map(str,recovered)),reentrant=int(bool(recovered))))
    # Cluster bootstrap: one seed contributes both scale observations; same resamples for contrasts.
    rng=random.Random(46001);resamples=[[rng.choice(FRESH) for _ in FRESH] for _ in range(2000)]
    for lev,arm in product(LEVELS,ARMS):
        for kind in ("survival","difference_vs_A"):
            if kind=="difference_vs_A" and arm=="A":continue
            vals={seed:mean(ix[s,seed,lev,arm]["survival"]-(ix[s,seed,lev,"A"]["survival"] if kind=="difference_vs_A" else 0) for s in scales) for seed in FRESH}
            samples=sorted(mean(vals[seed] for seed in draw) for draw in resamples)
            boot.append(dict(seed_set="fresh",amplitude=lev,arm=arm,metric=kind,seed_clusters=10,replicates=2000,estimate=mean(vals.values()),p025=samples[49],p975=samples[1949]))
    for name,g in (("outcomes.csv",out),("outcomes_by_stratum.csv",strata),("paired_contrasts.csv",paired),("contrasts.csv",contrasts),("paired_interactions.csv",introws),("interactions.csv",interactions),("adjacent_levels.csv",adjacent),("world_response_curves.csv",individual),("transition_brackets.csv",brackets),("renewal_nesting_checks.csv",checks),("survival_reversals.csv",reversals),("tested_tail_margins.csv",tails),("fresh_cluster_bootstrap.csv",boot),("exogenous_signature_checks.csv",sigchecks),("data_origins.csv",origin)):
        write(Path(name),g)
    for setname in sets:
        print(setname)
        for lev in LEVELS:
            g=[r for r in out if r["seed_set"]==setname and r["amplitude"]==lev]
            print(lev,[(r["arm"],r["survived"],round(r["population_ticks"],1),round(r["mature_cohort_mean_lifespan"],2)) for r in g])
        if setname!="pooled":print("reentrant",sum(r["reentrant"] for r in individual if r["seed_set"]==setname),"/80")
    print("aggregate reversals",len(reversals),"560 nesting checks; 2400 signature checks")
if __name__=="__main__":main()
