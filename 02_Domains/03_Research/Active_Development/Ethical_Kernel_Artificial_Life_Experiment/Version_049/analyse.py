"""V049 communication cadence, information-flow, and response validation."""
import argparse,gzip,json,random
from pathlib import Path
from statistics import mean
from itertools import product
from collections import defaultdict
from compare import read,write,ARMS,SEEDS,BRIDGE,FRESH,LEVELS,DOSES,INFO,arm_for,FREQS,PERIODS,AID_CAPS
METRICS=("survival","observed_survival_ticks","population_ticks","population","peak_population","births","starvation_deaths","starvation_per_1000_pop_ticks","mature_cohort_mean_lifespan","survive_age25_pct","survive_age50_pct","survive_age75_pct","low_founder_mean_lifespan","other_founder_mean_lifespan","low_founder_survive75_pct","other_founder_survive75_pct","low_founder_starved_pct","other_founder_starved_pct","transfer_count","energy_transferred","transfer_cost","messages_sent","messages_received","messages_dropped","message_energy","region_reports_sent","region_reports_received","region_novel_reports","opportunity_reports_sent","opportunity_reports_received","opportunity_reports_used","remote_plans_started","opportunity_remote_actions","opportunity_recovered","energy_eaten","energy_regrown","renewal_attempts","renewal_blocked","preservation_stock","preservation_cost","preservation_expired","rotation_units","rotation_only_cost","continuity_shortfalls","physical_capacity_conflicts","deferred_activated","deferred_request_fulfilled","deferred_request_lapsed")
CONTRASTS={"aid_personal":("B","A"),"info_independent":("C","A"),"combined":("D","A"),"info_sharers":("D","B"),"aid_informed":("D","C")}
def avg(rows,k):return mean(float(r[k]) for r in rows)
def key(r):return (r["scale"],int(r["seed"]),int(r["amplitude"]),int(r["aid_cap"]),int(r["frequency"]))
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
    p=argparse.ArgumentParser();p.add_argument("--prior",type=Path,default=Path("../V048"));a=p.parse_args()
    sets={"bridge":BRIDGE,"fresh":FRESH,"pooled":SEEDS};scales=("fine","broad")
    rows=[];attempts={};checks=[];identical=[];sigchecks=[];signatures={};origin=[];logical=set()
    for scale,lev,f in product(scales,LEVELS,FREQS):
        cur=Path(f"comparison_{scale}_{lev:03d}_f{f:03d}")
        sources=[(cur,FRESH if f in (0,100) else SEEDS,"new",AID_CAPS)]
        if f in (0,100):
            sources.extend((a.prior/f"comparison_{scale}_{lev:03d}_d{aid}",BRIDGE,"archived",(aid,)) for aid in AID_CAPS)
        for d,seeds,source,aids in sources:
            relevant=lambda r:int(r["seed"]) in seeds and r["breeding"]=="0" and aid_for(r["arm"]) in aids and r["information"]==("personal" if f==0 else "truthful")
            batch=[dict(r,frequency=str(f),aid_cap=str(aid_for(r["arm"])),seed_set="bridge" if int(r["seed"]) in BRIDGE else "fresh",origin=source) for r in read(d/"summary.csv") if relevant(r)]
            assert len(batch)==len(seeds)*len(aids),(d,source,len(batch),len(seeds),f)
            rows+=batch;origin.append(dict(scale=scale,amplitude=lev,frequency=f,aid_caps=";".join(map(str,aids)),source=source,path=str(d),n=len(batch)))
            for r in read(d/"renewal_trajectories.csv.gz"):
                seed=int(r["seed"])
                if seed in seeds:
                    k=scale,lev,seed;v=[int(r[str(t)]) for t in range(401)]
                    assert attempts.setdefault(k,v)==v,(scale,lev,f,seed,source)
                    logical.add((scale,lev,f,seed))
                    identical.append(dict(scale=scale,amplitude=lev,frequency=f,seed=seed,source=source,aid_caps=";".join(map(str,aids)),same_every_tick=1))
            sig=defaultdict(list)
            for field,cols in (("founders",("id","x","y","initial_local_food","low_opportunity","initial_high_patch")),("episodes",("tick","x","y","input"))):
                for r in read(d/f"{field}.csv.gz"):
                    if relevant(r):sig[field,int(r["seed"]),aid_for(r["arm"])].append(tuple(r[c] for c in cols))
            for r in batch:
                seed=int(r["seed"]);aid=int(r["aid_cap"])
                signature=(tuple(sig["founders",seed,aid]),tuple(sig["episodes",seed,aid]),r["weather_sequence"])
                assert len(signature[0])==60 and len(signature[1])==50
                assert signatures.setdefault((scale,seed),signature)==signature,(scale,lev,f,seed,aid)
                sigchecks.append(dict(scale=scale,amplitude=lev,frequency=f,seed=seed,aid_cap=aid,source=source,founder_pulse_weather_match=1))
    assert len(rows)==1920 and len(attempts)==160 and len(logical)==960 and len(identical)==1120 and len(sigchecks)==1920,(len(rows),len(attempts),len(logical),len(identical),len(sigchecks))
    assert sum(r["origin"]=="new" for r in rows)==1600
    ix={key(r):outcome(r) for r in rows};assert len(ix)==1920
    for r in rows:
        aid=int(r["aid_cap"]);freq=int(r["frequency"]);cnt=int(r["transfer_count"]);amount=int(r["energy_transferred"]);cost=int(r["transfer_cost"])
        assert cost==cnt and cnt<=amount<=aid*cnt
        assert int(r["renewal_attempts"])==attempts[r["scale"],int(r["amplitude"]),int(r["seed"])][-1]
        assert int(r["message_energy"])==0
        if freq==0: assert all(int(r[k])==0 for k in ("messages_sent","messages_received","messages_dropped","region_novel_reports","remote_plans_started","opportunity_remote_actions"))
        assert int(r["messages_received"])+int(r["messages_dropped"])<=int(r["messages_sent"])
    for scale,seed in product(scales,SEEDS):
        for hi,lo in zip(LEVELS,LEVELS[1:]):
            x,y=attempts[scale,hi,seed],attempts[scale,lo,seed]
            assert len(x)==len(y)==401 and all(x[t]-x[t-1]>=y[t]-y[t-1] for t in range(1,401)),(scale,seed,hi,lo)
            checks.append(dict(scale=scale,seed=seed,higher=hi,lower=lo,upper_renewal_attempts=x[-1],lower_renewal_attempts=y[-1],nested_every_tick=1))
    assert len(checks)==120
    def summary(g):
        live=sum(r["survival"] for r in g)
        cols=("population_ticks","messages_sent","messages_received","messages_dropped","region_novel_reports","region_reports_received","opportunity_reports_received","opportunity_reports_used","remote_plans_started","opportunity_remote_actions")
        z={m:sum(float(r[m]) for r in g) for m in cols}
        scale_rate={m+"_per_1000_pop_ticks":1000*z[m]/z["population_ticks"] for m in cols[1:]}
        return dict(n=len(g),survived=live,extinct=len(g)-live,**scale_rate,drop_per_attempt=ratio(z["messages_dropped"],z["messages_sent"]),receipt_per_attempt=ratio(z["messages_received"],z["messages_sent"]),novel_per_region_received=ratio(z["region_novel_reports"],z["region_reports_received"]),opportunity_use_per_received=ratio(z["opportunity_reports_used"],z["opportunity_reports_received"]),**{m:avg(g,m) for m in METRICS})
    out=[];strata=[];paired=[];contrasts=[];interaction=[];paired_int=[];shape_rows=[];pareto=[];boot=[];cross=[];near=[];flow=[]
    oi={}
    for setname,seeds in sets.items():
        n=len(seeds)*2
        for lev,aid,f in product(LEVELS,AID_CAPS,FREQS):
            g=[ix[s,seed,lev,aid,f] for s,seed in product(scales,seeds)]
            res=dict(seed_set=setname,amplitude=lev,aid_cap=aid,frequency=f,period=PERIODS[f],**summary(g));out.append(res);oi[setname,lev,aid,f]=res
            for scale in scales:strata.append(dict(seed_set=setname,amplitude=lev,aid_cap=aid,frequency=f,period=PERIODS[f],scale=scale,**summary([r for r in g if r["scale"]==scale])))
            refs=[]
            if f:refs.extend((("vs_off",0),("vs_adjacent",FREQS[FREQS.index(f)-1])))
            if f!=100:refs.append(("vs_nominal",100))
            for kind,ref in refs:
                ps=[]
                for scale,seed in product(scales,seeds):
                    x,y=ix[scale,seed,lev,aid,f],ix[scale,seed,lev,aid,ref]
                    r=dict(seed_set=setname,scale=scale,seed=seed,amplitude=lev,aid_cap=aid,frequency=f,reference=kind,reference_frequency=ref,**{m:float(x[m])-float(y[m]) for m in METRICS})
                    ps.append(r)
                    if setname!="pooled":paired.append(r)
                contrasts.append(dict(seed_set=setname,amplitude=lev,aid_cap=aid,frequency=f,reference=kind,reference_frequency=ref,n=n,gained_survival=sum(r["survival"]>0 for r in ps),lost_survival=sum(r["survival"]<0 for r in ps),**{m:avg(ps,m) for m in METRICS}))
        for lev,f in product(LEVELS,FREQS[1:]):
            ps=[]
            for scale,seed in product(scales,seeds):
                a0=ix[scale,seed,lev,0,0];ad=ix[scale,seed,lev,0,f];b0=ix[scale,seed,lev,4,0];bd=ix[scale,seed,lev,4,f]
                r=dict(seed_set=setname,scale=scale,seed=seed,amplitude=lev,frequency=f,**{m:float(bd[m])-float(b0[m])-float(ad[m])+float(a0[m]) for m in METRICS})
                ps.append(r)
                if setname!="pooled":paired_int.append(r)
            interaction.append(dict(seed_set=setname,amplitude=lev,frequency=f,n=n,**{m:avg(ps,m) for m in METRICS}))
        for lev,aid in product(LEVELS,AID_CAPS):
            g=[oi[setname,lev,aid,f] for f in FREQS]
            for m in SHAPE_METRICS:
                ys=[r[m] for r in g];sh=shapes(ys,m,FREQS);shape_rows.append(dict(seed_set=setname,amplitude=lev,aid_cap=aid,metric=m,**{f"freq{f}":y for f,y in zip(FREQS,ys)},**sh))
                candidates=[int(x) for x in sh["near_best_doses"].split(";") if x]
                cheapest=min(candidates,key=lambda f:(oi[setname,lev,aid,f]["messages_sent"],f))
                near.append(dict(seed_set=setname,amplitude=lev,aid_cap=aid,metric=m,margin=sh["margin"],best_value=max(ys),near_best_frequencies=sh["near_best_doses"],min_traffic_near_best_frequency=cheapest,metric_at_selected=oi[setname,lev,aid,cheapest][m],mean_messages_sent=oi[setname,lev,aid,cheapest]["messages_sent"]))
            for m in ("messages_sent_per_1000_pop_ticks","region_novel_reports_per_1000_pop_ticks","remote_plans_started_per_1000_pop_ticks","opportunity_remote_actions_per_1000_pop_ticks","novel_per_region_received","opportunity_use_per_received"):
                ys=[r[m] for r in g];finite=[y for y in ys if y is not None];flow.append(dict(seed_set=setname,amplitude=lev,aid_cap=aid,metric=m,**{f"freq{f}":v for f,v in zip(FREQS,ys)},monotone_nondecreasing=int(all(b>=a-EPS for a,b in zip(finite,finite[1:]))),monotone_nonincreasing=int(all(b<=a+EPS for a,b in zip(finite,finite[1:])))))
            for f,r in zip(FREQS,g):
                dominated=[]
                for qf,q in zip(FREQS,g):
                    if qf==f:continue
                    delta=[q[m]-r[m] for m in SHAPE_METRICS]+[r["messages_sent"]-q["messages_sent"]]
                    if min(delta)>=-EPS and max(delta)>EPS:dominated.append(qf)
                pareto.append(dict(seed_set=setname,amplitude=lev,aid_cap=aid,frequency=f,**{m:r[m] for m in (*SHAPE_METRICS,"messages_sent")},nondominated=int(not dominated),dominated_by=";".join(map(str,dominated))))
    for lev,aid,m in product(LEVELS,AID_CAPS,SHAPE_METRICS):
        b=next(r for r in shape_rows if (r["seed_set"],r["amplitude"],r["aid_cap"],r["metric"])==("bridge",lev,aid,m))
        f=next(r for r in shape_rows if (r["seed_set"],r["amplitude"],r["aid_cap"],r["metric"])==("fresh",lev,aid,m))
        shared=lambda k:";".join(sorted(set(b[k].split(";"))&set(f[k].split(";"))-{""},key=int))
        cross.append(dict(amplitude=lev,aid_cap=aid,metric=m,**{k:shared(k) for k in ("best_doses","plateau_candidates","interior_peak_candidates","hormetic_candidates","near_best_doses")}))
    rng=random.Random(49001);draws=[[rng.choice(FRESH) for _ in FRESH] for _ in range(2000)]
    for lev,aid,f,m in product(LEVELS,AID_CAPS,FREQS,SHAPE_METRICS):
        refs=[("value",None)]
        if f:refs.append(("difference_vs_off",0))
        if f!=100:refs.append(("difference_vs_nominal",100))
        for kind,ref in refs:
            vals={seed:mean(float(ix[s,seed,lev,aid,f][m])-(float(ix[s,seed,lev,aid,ref][m]) if ref is not None else 0) for s in scales) for seed in FRESH}
            samples=sorted(sum(vals[z] for z in draw)/len(draw) for draw in draws)
            boot.append(dict(seed_set="fresh",amplitude=lev,aid_cap=aid,frequency=f,metric=m,kind=kind,seed_clusters=10,replicates=2000,estimate=mean(vals.values()),p025=samples[49],p975=samples[1949]))
    for name,g in (("outcomes.csv",out),("outcomes_by_stratum.csv",strata),("paired_contrasts.csv",paired),("contrasts.csv",contrasts),("paired_interactions.csv",paired_int),("interactions.csv",interaction),("curve_shapes.csv",shape_rows),("cross_set_shapes.csv",cross),("pareto_frontiers.csv",pareto),("near_best_traffic.csv",near),("flow_curves.csv",flow),("fresh_cluster_bootstrap.csv",boot),("renewal_nesting_checks.csv",checks),("renewal_same_context_checks.csv",identical),("exogenous_signature_checks.csv",sigchecks),("data_origins.csv",origin)):
        write(Path(name),g)
    for setname in sets:
        print(setname)
        for lev,aid in product(LEVELS,AID_CAPS):
            g=[oi[setname,lev,aid,f] for f in FREQS]
            print(lev,aid,[(r["survived"],round(r["population_ticks"],1),round(r["mature_cohort_mean_lifespan"],2),round(r["messages_sent_per_1000_pop_ticks"],1),round(r["region_novel_reports_per_1000_pop_ticks"],2),round(r["remote_plans_started_per_1000_pop_ticks"],2)) for r in g])
    for r in cross:
        if r["plateau_candidates"] or r["interior_peak_candidates"] or r["hormetic_candidates"]:print("cross",r)
    print("1920 signature checks; 960 logical matching frequency contexts, 1120 input renewal records; 120 adjacent per-tick nests")
if __name__=="__main__":main()
