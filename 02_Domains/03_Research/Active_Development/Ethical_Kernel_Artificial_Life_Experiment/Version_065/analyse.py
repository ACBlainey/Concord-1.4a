"""V050 conditional reporting and traffic-aware matched evaluation."""
import argparse,gzip,json,random
from pathlib import Path
from statistics import mean
from itertools import product
from collections import defaultdict
from compare import read,write,ARMS,SEEDS,BRIDGE,FRESH,LEVELS,DOSES,INFO,arm_for,FREQS,PERIODS,AID_CAPS,POLICIES
METRICS=("survival","observed_survival_ticks","population_ticks","population","peak_population","births","starvation_deaths","starvation_per_1000_pop_ticks","mature_cohort_mean_lifespan","survive_age25_pct","survive_age50_pct","survive_age75_pct","low_founder_mean_lifespan","other_founder_mean_lifespan","low_founder_survive75_pct","other_founder_survive75_pct","low_founder_starved_pct","other_founder_starved_pct","transfer_count","energy_transferred","transfer_cost","messages_sent","messages_received","messages_dropped","message_energy","region_reports_sent","region_reports_received","region_novel_reports","opportunity_reports_sent","opportunity_reports_received","opportunity_reports_used","remote_plans_started","opportunity_remote_actions","opportunity_recovered","energy_eaten","energy_regrown","renewal_attempts","renewal_blocked","preservation_stock","preservation_cost","preservation_expired","rotation_units","rotation_only_cost","continuity_shortfalls","physical_capacity_conflicts","deferred_activated","deferred_request_fulfilled","deferred_request_lapsed")
CONTRASTS={"aid_personal":("B","A"),"info_independent":("C","A"),"combined":("D","A"),"info_sharers":("D","B"),"aid_informed":("D","C")}
def avg(rows,k):return mean(float(r[k]) for r in rows)
def key(r):return (r["scale"],int(r["seed"]),int(r["amplitude"]),int(r["aid_cap"]),r["policy"])
def outcome(r):
    r["survival"]=int(r["survived"]=="True")
    r["observed_survival_ticks"]=400 if r["survival"] else int(r["extinction_tick"])
    return r
SHAPE_METRICS=("survival","population_ticks","mature_cohort_mean_lifespan")
EPS=1e-10
def shapes(ys,m,doses=DOSES):
    assert len(ys)==len(doses) and doses[0]==0 and len(doses)>=3
    margin=.05 if m=="survival" else .05*ys[0]
    ge=lambda a,b:a>=b-EPS
    best=max(ys)
    peaked=[doses[i] for i in range(1,len(doses)-1) if ge(ys[i]-ys[0],margin) and ge(ys[i]-ys[-1],margin)]
    hormetic=[d for d in peaked if ge(ys[0]-ys[-1],margin)]
    plateau=[doses[i] for i in range(1,len(doses)-1) if ge(ys[i]-ys[0],margin) and all(abs(y-ys[i])<margin-EPS for y in ys[i+1:])]
    return dict(margin=margin,best_doses=";".join(str(d) for d,y in zip(doses,ys) if abs(y-best)<=EPS),plateau_candidates=";".join(map(str,plateau)),interior_peak_candidates=";".join(map(str,peaked)),hormetic_candidates=";".join(map(str,hormetic)),monotone_nondecreasing=int(all(ge(b,a) for a,b in zip(ys,ys[1:]))),monotone_nonincreasing=int(all(ge(a,b) for a,b in zip(ys,ys[1:]))),near_best_doses=";".join(str(d) for d,y in zip(doses,ys) if ge(margin,best-y)))
def aid_for(arm):return 0 if arm in ("A","C") else 4
def ratio(a,b):return a/b if b else None
def main():
    p=argparse.ArgumentParser();p.add_argument("--prior",type=Path,default=Path("../V049"));a=p.parse_args()
    sets={"bridge":BRIDGE,"fresh":FRESH,"pooled":SEEDS};scales=("fine","broad")
    rows=[];attempts={};checks=[];identical=[];sigchecks=[];signatures={};origin=[]
    gatekeys=("slots","energy_blocked","no_payload","no_change","triggered","no_recipient","attempted","admitted","dropped","opportunity_new","opportunity_change","opportunity_refresh","region_new","region_change","region_refresh")
    for scale,lev,policy in product(scales,LEVELS,POLICIES):
        f=int(policy[1:]);cond=policy.startswith("C");cur=Path(f"comparison_{scale}_{lev:03d}_{policy}")
        sources=[(cur,SEEDS if cond else FRESH,"new")]
        if not cond:sources.append((a.prior/f"comparison_{scale}_{lev:03d}_f{f:03d}",BRIDGE,"archived"))
        for d,seeds,source in sources:
            relevant=lambda r:int(r["seed"]) in seeds and r["breeding"]=="0" and r["information"]==("personal" if f==0 else "truthful")
            batch=[dict(r,policy=policy,frequency=str(f),aid_cap=str(aid_for(r["arm"])),seed_set="bridge" if int(r["seed"]) in BRIDGE else "fresh",origin=source) for r in read(d/"summary.csv") if relevant(r)]
            assert len(batch)==len(seeds)*2,(d,source,len(batch),len(seeds),policy)
            rows+=batch;origin.append(dict(scale=scale,amplitude=lev,policy=policy,source=source,path=str(d),n=len(batch)))
            for r in read(d/"renewal_trajectories.csv.gz"):
                seed=int(r["seed"])
                if seed in seeds:
                    k=scale,lev,seed;v=[int(r[str(t)]) for t in range(401)]
                    assert attempts.setdefault(k,v)==v,(scale,lev,policy,seed,source)
                    identical.append(dict(scale=scale,amplitude=lev,policy=policy,seed=seed,source=source,same_every_tick=1))
            sig=defaultdict(list)
            for field,cols in (("founders",("id","x","y","initial_local_food","low_opportunity","initial_high_patch")),("episodes",("tick","x","y","input"))):
                for r in read(d/f"{field}.csv.gz"):
                    if relevant(r):sig[field,int(r["seed"]),aid_for(r["arm"])].append(tuple(r[c] for c in cols))
            for r in batch:
                seed=int(r["seed"]);aid=int(r["aid_cap"])
                signature=(tuple(sig["founders",seed,aid]),tuple(sig["episodes",seed,aid]),r["weather_sequence"])
                assert len(signature[0])==60 and len(signature[1])==50
                assert signatures.setdefault((scale,seed),signature)==signature,(scale,lev,policy,seed,aid)
                sigchecks.append(dict(scale=scale,amplitude=lev,policy=policy,seed=seed,aid_cap=aid,source=source,founder_pulse_weather_match=1))
    assert len(rows)==1920 and len(attempts)==120 and len(identical)==960 and len(sigchecks)==1920,(len(rows),len(attempts),len(identical),len(sigchecks))
    assert sum(r["origin"]=="new" for r in rows)==1200
    ix={key(r):outcome(r) for r in rows};assert len(ix)==1920
    for r in rows:
        aid=int(r["aid_cap"]);f=int(r["frequency"]);cnt=int(r["transfer_count"]);amount=int(r["energy_transferred"]);cost=int(r["transfer_cost"])
        assert cost==cnt and cnt<=amount<=aid*cnt
        assert int(r["renewal_attempts"])==attempts[r["scale"],int(r["amplitude"]),int(r["seed"])][-1]
        assert int(r["message_energy"])==0
        if f==0:assert all(int(r[k])==0 for k in ("messages_sent","messages_received","messages_dropped","region_novel_reports","remote_plans_started","opportunity_remote_actions"))
        assert int(r["messages_received"])+int(r["messages_dropped"])<=int(r["messages_sent"])
        if r["policy"].startswith("C"):
            g={k:int(r["gate_"+k]) for k in gatekeys}
            assert g["slots"]==sum(g[k] for k in ("energy_blocked","no_payload","no_change","triggered"))
            assert g["triggered"]==g["attempted"]+g["no_recipient"]==sum(g[k] for k in gatekeys[9:])
            assert g["attempted"]==int(r["messages_sent"])==g["admitted"]+g["dropped"]
            assert g["dropped"]==int(r["messages_dropped"])
            assert int(r["max_region_ledger"])<=8 and int(r["max_opportunity_ledger"])<=8
    for scale,seed in product(scales,SEEDS):
        for hi,lo in zip(LEVELS,LEVELS[1:]):
            x,y=attempts[scale,hi,seed],attempts[scale,lo,seed]
            assert len(x)==len(y)==401 and all(x[t]-x[t-1]>=y[t]-y[t-1] for t in range(1,401)),(scale,seed,hi,lo)
            checks.append(dict(scale=scale,seed=seed,higher=hi,lower=lo,upper_renewal_attempts=x[-1],lower_renewal_attempts=y[-1],nested_every_tick=1))
    assert len(checks)==80
    ratecols=("messages_sent","messages_received","messages_dropped","region_novel_reports","region_reports_received","opportunity_reports_received","opportunity_reports_used","remote_plans_started","opportunity_remote_actions")
    ratekeys=tuple(m+"_per_1000_pop_ticks" for m in ratecols)
    def summary(g):
        live=sum(r["survival"] for r in g);z={m:sum(float(r[m]) for r in g) for m in ("population_ticks",*ratecols)}
        rates={m+"_per_1000_pop_ticks":1000*z[m]/z["population_ticks"] for m in ratecols}
        return dict(n=len(g),survived=live,extinct=len(g)-live,**rates,drop_per_attempt=ratio(z["messages_dropped"],z["messages_sent"]),receipt_per_attempt=ratio(z["messages_received"],z["messages_sent"]),novel_per_region_received=ratio(z["region_novel_reports"],z["region_reports_received"]),novel_per_attempt=ratio(z["region_novel_reports"],z["messages_sent"]),opportunity_use_per_received=ratio(z["opportunity_reports_used"],z["opportunity_reports_received"]),**{m:avg(g,m) for m in METRICS})
    out=[];strata=[];gate_rows=[];matched=[];contrasts=[];paired=[];candidates=[];repeated=[];boot=[];oi={}
    for setname,seeds in sets.items():
        for lev,aid,policy in product(LEVELS,AID_CAPS,POLICIES):
            g=[ix[s,seed,lev,aid,policy] for s,seed in product(scales,seeds)]
            meta=dict(seed_set=setname,amplitude=lev,aid_cap=aid,policy=policy,frequency=int(policy[1:]))
            res=dict(**meta,**summary(g));out.append(res);oi[setname,lev,aid,policy]=res
            for scale in scales:strata.append(dict(**meta,scale=scale,**summary([r for r in g if r["scale"]==scale])))
            if policy.startswith("C"):
                totals={k:sum(int(r["gate_"+k]) for r in g) for k in gatekeys}
                gate_rows.append(dict(**meta,n=len(g),**totals,suppressed_no_payload_or_change_per_slot=ratio(totals["no_payload"]+totals["no_change"],totals["slots"]),triggered_per_slot=ratio(totals["triggered"],totals["slots"]),max_region_ledger=max(int(r["max_region_ledger"]) for r in g),max_opportunity_ledger=max(int(r["max_opportunity_ledger"]) for r in g)))
    rng=random.Random(50001);draws=[[rng.choice(FRESH) for _ in FRESH] for _ in range(2000)]
    for setname,seeds in sets.items():
        n=len(seeds)*2
        for lev,aid,policy in product(LEVELS,AID_CAPS,("C100","C500")):
            meta=dict(seed_set=setname,amplitude=lev,aid_cap=aid,policy=policy);c=oi[setname,lev,aid,policy];rate=c["messages_sent_per_1000_pop_ticks"]
            pos=[p for p in POLICIES if p.startswith("P") and p!="P000"]
            pr={p:oi[setname,lev,aid,p]["messages_sent_per_1000_pop_ticks"] for p in pos}
            close=min(pos,key=lambda p:(abs(pr[p]-rate),int(p[1:])))
            lower=max((p for p in pos if pr[p]<=rate+EPS),key=lambda p:pr[p],default=None)
            upper=min((p for p in pos if pr[p]>=rate-EPS),key=lambda p:pr[p],default=None)
            same="P"+policy[1:]
            matched.append(dict(**meta,conditional_rate=rate,closest=close,closest_rate=pr[close],rate_difference=rate-pr[close],lower=lower,lower_rate=pr[lower] if lower else None,upper=upper,upper_rate=pr[upper] if upper else None,within_range=int(lower is not None and upper is not None)))
            refs=[("same_schedule",same),("closest_traffic",close),("off","P000")]
            if lower:refs.append(("lower_traffic",lower))
            if upper:refs.append(("upper_traffic",upper))
            for ref_kind,ref in refs:
                r=oi[setname,lev,aid,ref]
                ps=[]
                for scale,seed in product(scales,seeds):
                    x,y=ix[scale,seed,lev,aid,policy],ix[scale,seed,lev,aid,ref]
                    z=dict(**meta,reference_kind=ref_kind,reference_policy=ref,scale=scale,seed=seed,**{m:float(x[m])-float(y[m]) for m in METRICS})
                    ps.append(z)
                    if setname!="pooled":paired.append(z)
                rr=r["messages_sent_per_1000_pop_ticks"];red=1-rate/rr if rr else None
                contrasts.append(dict(**meta,reference_kind=ref_kind,reference_policy=ref,n=n,gained_survival=sum(x["survival"]>0 for x in ps),lost_survival=sum(x["survival"]<0 for x in ps),conditional_traffic_rate=rate,reference_traffic_rate=rr,traffic_reduction=red,**{"delta_"+k:c[k]-r[k] for k in ratekeys},delta_novel_per_attempt=(c["novel_per_attempt"]-r["novel_per_attempt"] if c["novel_per_attempt"] is not None and r["novel_per_attempt"] is not None else None),**{m:avg(ps,m) for m in METRICS}))
                if ref_kind=="same_schedule":
                    passes=[red is not None and red>=.2-EPS,c["survival"]>=r["survival"]-.05-EPS,c["population_ticks"]>=.95*r["population_ticks"]-EPS,c["mature_cohort_mean_lifespan"]>=.95*r["mature_cohort_mean_lifespan"]-EPS]
                    candidates.append(dict(**meta,reference_policy=ref,traffic_reduction=red,survival_delta=c["survival"]-r["survival"],population_ratio=c["population_ticks"]/r["population_ticks"],lifespan_ratio=c["mature_cohort_mean_lifespan"]/r["mature_cohort_mean_lifespan"],traffic_pass=int(passes[0]),survival_pass=int(passes[1]),population_pass=int(passes[2]),lifespan_pass=int(passes[3]),joint_candidate=int(all(passes))))
                if setname=="fresh":
                    for m in (*SHAPE_METRICS,"messages_sent_per_1000_pop_ticks"):
                        if m=="messages_sent_per_1000_pop_ticks":
                            vals={seed:tuple(sum(float(ix[s,seed,lev,aid,p][k]) for s in scales) for p in (policy,ref) for k in ("messages_sent","population_ticks")) for seed in FRESH}
                            def effect(draw):
                                n1,e1,n2,e2=(sum(vals[z][j] for z in draw) for j in range(4));return 1000*(n1/e1-n2/e2)
                            estimate=effect(FRESH);samples=sorted(effect(draw) for draw in draws)
                        else:
                            vals={seed:mean(float(ix[s,seed,lev,aid,policy][m])-float(ix[s,seed,lev,aid,ref][m]) for s in scales) for seed in FRESH}
                            estimate=mean(vals.values());samples=sorted(mean(vals[z] for z in draw) for draw in draws)
                        boot.append(dict(**meta,reference_kind=ref_kind,reference_policy=ref,metric=m,seed_clusters=10,replicates=2000,estimate=estimate,p025=samples[49],p975=samples[1949]))
    for lev,aid,policy in product(LEVELS,AID_CAPS,("C100","C500")):
        b=next(r for r in candidates if (r["seed_set"],r["amplitude"],r["aid_cap"],r["policy"])==("bridge",lev,aid,policy))
        f=next(r for r in candidates if (r["seed_set"],r["amplitude"],r["aid_cap"],r["policy"])==("fresh",lev,aid,policy))
        repeated.append(dict(amplitude=lev,aid_cap=aid,policy=policy,bridge_candidate=b["joint_candidate"],fresh_candidate=f["joint_candidate"],shared_candidate=int(b["joint_candidate"] and f["joint_candidate"])))
    for name,g in (("outcomes.csv",out),("outcomes_by_stratum.csv",strata),("gate_telemetry.csv",gate_rows),("traffic_matches.csv",matched),("contrasts.csv",contrasts),("paired_contrasts.csv",paired),("planning_candidates.csv",candidates),("shared_candidates.csv",repeated),("fresh_cluster_bootstrap.csv",boot),("renewal_nesting_checks.csv",checks),("renewal_same_context_checks.csv",identical),("exogenous_signature_checks.csv",sigchecks),("data_origins.csv",origin)):
        write(Path(name),g)
    for setname in sets:
        print(setname)
        for lev,aid in product(LEVELS,AID_CAPS):
            g=[oi[setname,lev,aid,p] for p in POLICIES]
            print(lev,aid,[(r["survived"],round(r["population_ticks"],1),round(r["mature_cohort_mean_lifespan"],2),round(r["messages_sent_per_1000_pop_ticks"],1),round(r["region_novel_reports_per_1000_pop_ticks"],2),round(r["novel_per_attempt"] or 0,3),round(r["remote_plans_started_per_1000_pop_ticks"],2)) for r in g])
    print("Shared same-schedule candidates",repeated)
    print("1920 signatures; 960 same-environment renewal records; 80 adjacent per-tick nesting checks.")
if __name__=="__main__":main()
