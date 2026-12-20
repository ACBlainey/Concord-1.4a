"""V048 extended dose response and cross-set shape validation."""
import argparse,gzip,json,random
from pathlib import Path
from statistics import mean
from itertools import product
from collections import defaultdict
from compare import read,write,ARMS,SEEDS,BRIDGE,FRESH,LEVELS,DOSES,INFO,arm_for
METRICS=("survival","observed_survival_ticks","population_ticks","population","peak_population","births","starvation_deaths","starvation_per_1000_pop_ticks","mature_cohort_mean_lifespan","survive_age25_pct","survive_age50_pct","survive_age75_pct","low_founder_mean_lifespan","other_founder_mean_lifespan","low_founder_survive75_pct","other_founder_survive75_pct","low_founder_starved_pct","other_founder_starved_pct","transfer_count","energy_transferred","transfer_cost","messages_sent","messages_received","region_novel_reports","remote_plans_started","opportunity_remote_actions","opportunity_recovered","energy_eaten","energy_regrown","renewal_attempts","renewal_blocked","preservation_stock","preservation_cost","preservation_expired","rotation_units","rotation_only_cost","continuity_shortfalls","physical_capacity_conflicts","deferred_activated","deferred_request_fulfilled","deferred_request_lapsed")
CONTRASTS={"aid_personal":("B","A"),"info_independent":("C","A"),"combined":("D","A"),"info_sharers":("D","B"),"aid_informed":("D","C")}
def avg(rows,k):return mean(float(r[k]) for r in rows)
def key(r):return (r["scale"],int(r["seed"]),int(r["amplitude"]),r["information"],int(r["dose"]))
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
def main():
    p=argparse.ArgumentParser();p.add_argument("--prior",type=Path,default=Path("../V047"));a=p.parse_args()
    sets={"bridge":BRIDGE,"fresh":FRESH,"pooled":SEEDS};scales=("fine","broad")
    rows=[];attempts={};checks=[];identical=[];sigchecks=[];signatures={};origin=[]
    for scale,lev,dose in product(scales,LEVELS,DOSES):
        cur=Path(f"comparison_{scale}_{lev:03d}_d{dose}")
        sources=[(cur,FRESH if dose in (0,2,4) else SEEDS,"new")]
        if dose in (0,2,4):sources.append((a.prior/f"comparison_{scale}_{lev:03d}_d{dose}",BRIDGE,"archived"))
        for d,seeds,source in sources:
            relevant=lambda r:int(r["seed"]) in seeds and r["breeding"]=="0" and r["arm"]==arm_for(r["information"],dose)
            batch=[dict(r,dose=str(dose),seed_set="bridge" if int(r["seed"]) in BRIDGE else "fresh",origin=source) for r in read(d/"summary.csv") if relevant(r)]
            assert len(batch)==len(seeds)*2,(d,source,len(batch),len(seeds),dose)
            rows+=batch;origin.append(dict(scale=scale,amplitude=lev,dose=dose,source=source,path=str(d),n=len(batch)))
            for r in read(d/"renewal_trajectories.csv.gz"):
                seed=int(r["seed"])
                if seed in seeds:
                    k=scale,lev,seed;v=[int(r[str(t)]) for t in range(401)]
                    assert attempts.setdefault(k,v)==v,(scale,lev,dose,seed,source)
                    identical.append(dict(scale=scale,amplitude=lev,dose=dose,seed=seed,source=source,same_every_tick=1))
            sig=defaultdict(list)
            for field,cols in (("founders",("id","x","y","initial_local_food","low_opportunity","initial_high_patch")),("episodes",("tick","x","y","input"))):
                for r in read(d/f"{field}.csv.gz"):
                    if relevant(r):sig[field,int(r["seed"]),r["information"]].append(tuple(r[c] for c in cols))
            for r in batch:
                seed=int(r["seed"]);info=r["information"]
                signature=(tuple(sig["founders",seed,info]),tuple(sig["episodes",seed,info]),r["weather_sequence"])
                assert len(signature[0])==60 and len(signature[1])==50
                assert signatures.setdefault((scale,seed),signature)==signature,(scale,lev,dose,seed,info)
                sigchecks.append(dict(scale=scale,amplitude=lev,dose=dose,seed=seed,information=info,source=source,founder_pulse_weather_match=1))
    assert len(rows)==1600 and len(attempts)==160 and len(identical)==800 and len(sigchecks)==1600
    assert sum(r["origin"]=="new" for r in rows)==1120
    ix={key(r):outcome(r) for r in rows};assert len(ix)==1600
    for r in rows:
        dose=int(r["dose"]);cnt=int(r["transfer_count"]);amount=int(r["energy_transferred"]);cost=int(r["transfer_cost"]);assert cost==cnt and cnt<=amount<=dose*cnt
        assert int(r["renewal_attempts"])==attempts[r["scale"],int(r["amplitude"]),int(r["seed"])][-1]
        if r["information"]=="personal":assert int(r["messages_sent"])==0
    for scale,seed in product(scales,SEEDS):
        for hi,lo in zip(LEVELS,LEVELS[1:]):
            x,y=attempts[scale,hi,seed],attempts[scale,lo,seed]
            assert len(x)==len(y)==401 and all(x[t]-x[t-1]>=y[t]-y[t-1] for t in range(1,401)),(scale,seed,hi,lo)
            checks.append(dict(scale=scale,seed=seed,higher=hi,lower=lo,upper_renewal_attempts=x[-1],lower_renewal_attempts=y[-1],nested_every_tick=1))
    assert len(checks)==120
    def summary(g):
        live=sum(r["survival"] for r in g);cnt=sum(int(r["transfer_count"]) for r in g);amount=sum(int(r["energy_transferred"]) for r in g);cost=sum(int(r["transfer_cost"]) for r in g);occ=sum(int(r["population_ticks"]) for r in g)
        return dict(n=len(g),survived=live,extinct=len(g)-live,mean_units_per_gift=(amount/cnt if cnt else None),cost_per_recipient_energy=(cost/amount if amount else None),gift_energy_per_1000_pop_ticks=1000*amount/occ,delivery_cost_per_1000_pop_ticks=1000*cost/occ,**{m:avg(g,m) for m in METRICS})
    out=[];strata=[];paired=[];contrasts=[];interaction=[];paired_int=[];shape_rows=[];truncated=[];pareto=[];boot=[];cross=[];near=[]
    oi={}
    for setname,seeds in sets.items():
        n=len(seeds)*2
        for lev,inf,dose in product(LEVELS,INFO,DOSES):
            g=[ix[s,seed,lev,inf,dose] for s,seed in product(scales,seeds)]
            res=dict(seed_set=setname,amplitude=lev,information=inf,dose=dose,**summary(g));out.append(res);oi[setname,lev,inf,dose]=res
            for scale in scales:strata.append(dict(seed_set=setname,amplitude=lev,information=inf,dose=dose,scale=scale,**summary([r for r in g if r["scale"]==scale])))
            references=[]
            if dose:references.extend((("vs_off",0),("vs_adjacent",DOSES[DOSES.index(dose)-1])))
            if dose!=4:references.append(("vs_nominal",4))
            if dose==2:references.append(("vs_max",8))
            for ref_kind,refdose in references:
                ps=[]
                for scale,seed in product(scales,seeds):
                    x,y=ix[scale,seed,lev,inf,dose],ix[scale,seed,lev,inf,refdose]
                    r=dict(seed_set=setname,scale=scale,seed=seed,amplitude=lev,information=inf,dose=dose,reference=ref_kind,reference_dose=refdose,**{m:float(x[m])-float(y[m]) for m in METRICS})
                    ps.append(r)
                    if setname!="pooled":paired.append(r)
                contrasts.append(dict(seed_set=setname,amplitude=lev,information=inf,dose=dose,reference=ref_kind,reference_dose=refdose,n=n,gained_survival=sum(r["survival"]>0 for r in ps),lost_survival=sum(r["survival"]<0 for r in ps),**{m:avg(ps,m) for m in METRICS}))
        for lev,dose in product(LEVELS,DOSES[1:]):
            ps=[]
            for scale,seed in product(scales,seeds):
                a0=ix[scale,seed,lev,"personal",0];ad=ix[scale,seed,lev,"personal",dose];b0=ix[scale,seed,lev,"truthful",0];bd=ix[scale,seed,lev,"truthful",dose]
                r=dict(seed_set=setname,scale=scale,seed=seed,amplitude=lev,dose=dose,**{m:float(bd[m])-float(b0[m])-float(ad[m])+float(a0[m]) for m in METRICS})
                ps.append(r)
                if setname!="pooled":paired_int.append(r)
            interaction.append(dict(seed_set=setname,amplitude=lev,dose=dose,n=n,**{m:avg(ps,m) for m in METRICS}))
        for lev,inf in product(LEVELS,INFO):
            g=[oi[setname,lev,inf,d] for d in DOSES]
            for m in SHAPE_METRICS:
                ys=[r[m] for r in g];sh=shapes(ys,m);truncated.append(dict(seed_set=setname,amplitude=lev,information=inf,metric=m,dose0=ys[0],dose2=ys[1],dose4=ys[2],**shapes(ys[:3],m,(0,2,4))));shape_rows.append(dict(seed_set=setname,amplitude=lev,information=inf,metric=m,**{f"dose{d}":y for d,y in zip(DOSES,ys)},**sh))
                candidates=[int(x) for x in sh["near_best_doses"].split(";") if x]
                cheapest=min(candidates,key=lambda d:(oi[setname,lev,inf,d]["transfer_cost"],d))
                near.append(dict(seed_set=setname,amplitude=lev,information=inf,metric=m,margin=sh["margin"],best_value=max(ys),near_best_doses=sh["near_best_doses"],min_cost_near_best_dose=cheapest,metric_at_selected=oi[setname,lev,inf,cheapest][m],mean_delivery_cost=oi[setname,lev,inf,cheapest]["transfer_cost"]))
            for d,r in zip(DOSES,g):
                dominated=[]
                for k,q in zip(DOSES,g):
                    if k==d:continue
                    delta=[q[m]-r[m] for m in SHAPE_METRICS]+[r["transfer_cost"]-q["transfer_cost"]]
                    if min(delta)>=-EPS and max(delta)>EPS:dominated.append(k)
                pareto.append(dict(seed_set=setname,amplitude=lev,information=inf,dose=d,**{m:r[m] for m in (*SHAPE_METRICS,"transfer_cost")},nondominated=int(not dominated),dominated_by=";".join(map(str,dominated))))
    for lev,inf,m in product(LEVELS,INFO,SHAPE_METRICS):
        b=next(r for r in shape_rows if (r["seed_set"],r["amplitude"],r["information"],r["metric"])==("bridge",lev,inf,m))
        f=next(r for r in shape_rows if (r["seed_set"],r["amplitude"],r["information"],r["metric"])==("fresh",lev,inf,m))
        shared=lambda k:";".join(sorted(set(b[k].split(";"))&set(f[k].split(";"))-{""}))
        cross.append(dict(amplitude=lev,information=inf,metric=m,**{k:shared(k) for k in ("best_doses","plateau_candidates","interior_peak_candidates","hormetic_candidates","near_best_doses")}))
    rng=random.Random(48001);draws=[[rng.choice(FRESH) for _ in FRESH] for _ in range(2000)]
    for lev,inf,dose,m in product(LEVELS,INFO,DOSES,SHAPE_METRICS):
        refs=[("value",None)]
        if dose:refs.append(("difference_vs_off",0))
        if dose in (2,6,8):refs.append(("difference_vs_nominal",4))
        if dose==2:refs.append(("difference_vs_max",8))
        for kind,refdose in refs:
            vals={seed:mean(float(ix[s,seed,lev,inf,dose][m])-(float(ix[s,seed,lev,inf,refdose][m]) if refdose is not None else 0) for s in scales) for seed in FRESH}
            samples=sorted(sum(vals[z] for z in draw)/len(draw) for draw in draws)
            boot.append(dict(seed_set="fresh",amplitude=lev,information=inf,dose=dose,metric=m,kind=kind,seed_clusters=10,replicates=2000,estimate=mean(vals.values()),p025=samples[49],p975=samples[1949]))
    for name,g in (("outcomes.csv",out),("outcomes_by_stratum.csv",strata),("paired_contrasts.csv",paired),("contrasts.csv",contrasts),("paired_interactions.csv",paired_int),("interactions.csv",interaction),("curve_shapes.csv",shape_rows),("truncated_nominal_shapes.csv",truncated),("cross_set_shapes.csv",cross),("pareto_frontiers.csv",pareto),("near_best_cost.csv",near),("fresh_cluster_bootstrap.csv",boot),("renewal_nesting_checks.csv",checks),("renewal_same_context_checks.csv",identical),("exogenous_signature_checks.csv",sigchecks),("data_origins.csv",origin)):
        write(Path(name),g)
    for setname in sets:
        print(setname)
        for lev,inf in product(LEVELS,INFO):
            g=[oi[setname,lev,inf,d] for d in DOSES]
            print(lev,inf,[(r["survived"],round(r["population_ticks"],1),round(r["mature_cohort_mean_lifespan"],2),round(r["transfer_cost"],1),round(r["mean_units_per_gift"] or 0,2)) for r in g])
    for r in cross:
        if r["plateau_candidates"] or r["interior_peak_candidates"] or r["hormetic_candidates"]:print("cross",r)
    print("1600 signature checks; 800 contexts equal renewal; 120 adjacent per-tick nests")
if __name__=="__main__":main()
