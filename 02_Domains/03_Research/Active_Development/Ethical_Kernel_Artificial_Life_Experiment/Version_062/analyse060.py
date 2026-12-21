"""Registered V060 analysis. Per-tick records, matched phases and seed-cluster bootstrap."""
import csv,gzip,io,tarfile,json
from collections import defaultdict
from itertools import product,combinations
from pathlib import Path
import numpy as np
from compare060 import read,BRIDGE,FRESH,LEVELS,AID_CAPS
from legacy060 import *
from analyse051 import write_union,GATE
HERE=Path(__file__).resolve().parent
SCALES=("fine","broad")
SETS={"bridge":BRIDGE,"fresh":FRESH}
FIELDS=("tick","population","coverage_population_ticks","covered_agent_ticks","fresh_region_age_sum","fresh_region_record_ticks","query_attempts","query_replies","publication_attempts","starvation_deaths","births","region_remote_exploit_harvest","pull_first","pull_fallback","pull_stale","pull_reply_fallback","pull_reply_stale","board_record_ticks","legacy_blocked_stale","legacy_failed","legacy_timer_active")
COL={k:i for i,k in enumerate(FIELDS)}
CUM=FIELDS[2:-2]
def read_data(path):
    if path.exists():return read(path)
    with tarfile.open(path.parent/"trajectories.tar.gz","r:gz") as t:
        with t.extractfile(path.name) as raw:
            with gzip.GzipFile(fileobj=raw) as g:
                return list(csv.DictReader(io.TextIOWrapper(g,newline="")))
def key(r):return (r["scale"],int(r["seed"]),int(r["amplitude"]),int(r["aid_cap"]),r["policy"])
def ratio(a,b):return float(a/b) if b else None
def phase(a,start,end):
    z={k:int(a[end,COL[k]]-a[start-1,COL[k]]) for k in CUM}
    p=a[start:end+1,COL["population"]]
    return dict(**z,population_ticks=int(p.sum()),start_population=int(a[start-1,COL["population"]]),end_population=int(p[-1]),end_survival=int(p[-1]>0),min_population=int(p.min()))
def aggregate(rows):
    n=len(rows);tot={k:sum(x[k] for x in rows) for k in (*CUM,"population_ticks","start_population","end_population","end_survival","min_population")}
    pop=tot["population_ticks"]
    return dict(n=n,coverage=ratio(tot["covered_agent_ticks"],tot["coverage_population_ticks"]),eligible_agent_ticks=tot["coverage_population_ticks"],covered_agent_ticks=tot["covered_agent_ticks"],uncovered_agent_ticks=tot["coverage_population_ticks"]-tot["covered_agent_ticks"],population_ticks=pop/n,start_population=tot["start_population"]/n,end_population=tot["end_population"]/n,end_survival=tot["end_survival"]/n,min_population=tot["min_population"]/n,query_rate=ratio(1000*tot["query_attempts"],pop),reply_rate=ratio(1000*tot["query_replies"],pop),publication_rate=ratio(1000*tot["publication_attempts"],pop),operation_rate=ratio(1000*(tot["query_attempts"]+tot["query_replies"]+tot["publication_attempts"]),pop),starvation_rate=ratio(1000*tot["starvation_deaths"],pop),mean_fresh_age=ratio(tot["fresh_region_age_sum"],tot["fresh_region_record_ticks"]),fallback_share=ratio(tot["pull_fallback"],tot["query_attempts"]),fallback_queries=tot["pull_fallback"],blocked_stale=tot["legacy_blocked_stale"],remote_harvest_rate=ratio(1000*tot["region_remote_exploit_harvest"],pop))
def difference(a,b,k):return a[k]-b[k] if a[k] is not None and b[k] is not None else None
def writegz(path,rows):
    with gzip.open(path,"wt",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
    tr={};summ={};attempts={};signatures={};rep=[];checks=[];nested=[];pre=[]
    fc=("id","x","y","initial_local_food","low_opportunity","initial_high_patch");pc=("tick","x","y","input")
    for s,lev,p in product(SCALES,LEVELS,POLICIES):
        folder=f"comparison_{s}_{lev:03}_{p}";d=HERE/folder
        rows=read(d/"summary.csv");assert len(rows)==40
        for r in rows:
            k=key(r);assert k not in summ;summ[k]=r
        for r in read_data(d/"renewal_trajectories.csv.gz"):
            k=(s,lev,int(r["seed"]));v=tuple(int(r[str(i)]) for i in range(401));assert attempts.setdefault(k,v)==v
        sig=defaultdict(list)
        for name,cols in (("founders",fc),("episodes",pc)):
            for r in read_data(d/(name+".csv.gz")):sig[(name,int(r["seed"]),int(r["aid_cap"]))].append(tuple(r[k] for k in cols))
        phase_rows=defaultdict(list)
        for r in read_data(d/"phase_trajectories.csv.gz"):
            phase_rows[key(r)].append(tuple(int(r[k]) for k in FIELDS))
        assert len(phase_rows)==40
        for r in rows:
            k=key(r);_,seed,_,aid,_=k
            a=np.array(phase_rows[k],dtype=np.int64);assert a.shape==(401,len(FIELDS));assert np.array_equal(a[:,0],np.arange(401))
            tr[k]=a
            signature=(tuple(sig["founders",seed,aid]),tuple(sig["episodes",seed,aid]),r["weather_sequence"])
            assert len(signature[0])==60 and len(signature[1])==50
            assert signatures.setdefault((s,seed),signature)==signature
            assert int(r["renewal_attempts"])==attempts[s,lev,seed][-1]
            assert int(r["message_energy"])==0
            cnt=int(r["transfer_count"]);v=int(r["energy_transferred"])
            assert int(r["transfer_cost"])==cnt and cnt<=v<=aid*cnt
            assert int(r["publication_attempts"])==int(r["publication_updated"])+int(r["publication_no_update"])
            assert int(r["query_attempts"])==int(r["query_empty"])+int(r["query_replies"])
            assert int(r["query_replies"])==int(r["messages_sent"])==int(r["messages_received"])
            assert int(r["messages_dropped"])==0 and int(r["max_total_board_records"])<=384
            assert sum(int(r[k]) for k in ATTEMPT_KEYS)==int(r["query_attempts"])
            assert sum(int(r[k]) for k in REPLY_KEYS)==int(r["query_replies"])
            assert int(r["coverage_population_ticks"])==int(r["population_ticks"])-60
            assert np.all(np.diff(a[:,COL["coverage_population_ticks"]])==a[1:,COL["population"]])
            assert np.all(np.diff(a[:,COL["covered_agent_ticks"]])<=a[1:,COL["population"]])
            for f in CUM:
                if f in r:assert a[-1,COL[f]]==int(r[f]),(k,f)
            if p!=HEALTHY:
                dur,tier=DESIGN[p]
                assert np.all(a[START:START+dur,COL["legacy_failed"]]==1)
                assert np.sum(a[:,COL["legacy_failed"]])==dur
                latency=LATENCY[tier]
                expected=np.array([tier=="hot" or (latency is not None and START+latency<=t<START+dur) for t in range(401)],dtype=int)
                assert np.array_equal(a[:,COL["legacy_timer_active"]],expected)
                assert a[START+dur-1,COL["pull_stale"]]==a[START-1,COL["pull_stale"]]
                assert np.all(np.diff(a[:,COL["pull_fallback"]])[expected[1:]==0]==0)
            checks.append(dict(scale=s,amplitude=lev,aid_cap=aid,seed=seed,policy=p,matched_signature=1,matched_renewal=1,phase_assertions=1))
        if p==HEALTHY:
            old=read(HERE.parent/"V059"/folder/"summary.csv")
            oldix={key(r):r for r in old if int(r["seed"]) in BRIDGE}
            assert len(oldix)==20
            for k,r in oldix.items():
                current=summ[k]
                differ=[f for f in r if f!="seed_set" and current[f]!=r[f]]
                assert not differ,(k,differ)
                rep.append(dict(scale=s,amplitude=lev,aid_cap=k[3],seed=k[1],matched_all_summary_fields_except_seed_set=1))
    assert len(summ)==len(tr)==1440 and len(rep)==80 and len(attempts)==80
    for s,seed in product(SCALES,BRIDGE+FRESH):
        h,l=attempts[s,LEVELS[0],seed],attempts[s,LEVELS[1],seed]
        assert all(h[i]-h[i-1]>=l[i]-l[i-1] for i in range(1,401));nested.append(dict(scale=s,seed=seed,nested_every_tick=1))
    # Before the outage, no physical/communication action may differ.
    neutral=[COL[k] for k in FIELDS if k not in ("pull_fallback","pull_stale","pull_reply_fallback","pull_reply_stale","legacy_failed","legacy_timer_active","legacy_blocked_stale")]
    for k,a in tr.items():
        assert np.array_equal(a[:81,neutral],tr[(*k[:4],HEALTHY)][:81,neutral]),k
        pre.append(dict(scale=k[0],seed=k[1],amplitude=k[2],aid_cap=k[3],policy=k[4],preoutage_equal=1))
    print("Verified",len(summ),"new matched runs;",len(rep),"exact V059 healthy reference checks;",len(nested),"nested renewal checks;",len(pre),"pre-outage matches.",flush=True)
    outcomes=[];bywindow=[];curves=[];recovery=[];contrasts=[];paired=[];boot=[];summary=[]
    rng=np.random.default_rng(60001);draws=rng.integers(0,len(FRESH),size=(2000,len(FRESH)))
    for sn,seeds in SETS.items():
      for lev,aid,dur in product(LEVELS,AID_CAPS,DURATIONS):
        end=80+dur;phases={"pre":(1,80),"outage":(81,end),"restoration":(end+1,end+40),"later":(end+41,400),"full":(1,400)}
        arms=[HEALTHY]+[label(dur,t) for t in TIERS]
        meta=dict(seed_set=sn,amplitude=lev,aid_cap=aid,duration=dur)
        ks={p:[(s,seed,lev,aid,p) for seed in seeds for s in SCALES] for p in arms}
        aa={p:np.stack([tr[k] for k in ks[p]]) for p in arms}
        pvals={p:{ph:[phase(x,a,b) for x in aa[p]] for ph,(a,b) in phases.items()} for p in arms}
        ag={p:{ph:aggregate(v) for ph,v in maps.items()} for p,maps in pvals.items()}
        windows={p:[] for p in arms}
        for p in arms:
            for ph,(a,b) in phases.items():
                z=ag[p][ph];base=ag[HEALTHY][ph]
                outcomes.append(dict(**meta,policy=p,tier=DESIGN[p][1],phase=ph,start=a,end=b,**z,coverage_delta=difference(z,base,"coverage"),population_ratio=ratio(z["population_ticks"],base["population_ticks"]),uncovered_delta=z["uncovered_agent_ticks"]-base["uncovered_agent_ticks"]))
            for a in range(1,401,20):
                b=a+19;z=aggregate([phase(x,a,b) for x in aa[p]]);windows[p].append(z)
                bywindow.append(dict(**meta,policy=p,start=a,end=b,**z))
            total=aa[p].sum(axis=0)
            # Time-series cohort coverage, cumulative alive/mortality snapshots, clipped after extinction.
            for t in range(1,401):
                delta=total[t]-total[t-1]
                curves.append(dict(**meta,policy=p,tick=t,coverage=ratio(delta[COL["covered_agent_ticks"]],delta[COL["coverage_population_ticks"]]),population=total[t,COL["population"]]/len(ks[p]),queries=delta[COL["query_attempts"]]/len(ks[p]),replies=delta[COL["query_replies"]]/len(ks[p]),publications=delta[COL["publication_attempts"]]/len(ks[p]),fallback_queries=delta[COL["pull_fallback"]]/len(ks[p]),starvations=delta[COL["starvation_deaths"]]/len(ks[p])))
            q=ag[p]["outage"];h=ag[HEALTHY]["outage"];lost=ag[label(dur,"lost")]["outage"]
            if h["coverage"] is not None and lost["coverage"] is not None and h["coverage"]>lost["coverage"] and q["coverage"] is not None:rescue=(q["coverage"]-lost["coverage"])/(h["coverage"]-lost["coverage"])
            else:rescue=None
            rec=None;pr=None;cov=None
            for i in range(end//20,20):
                x,y=windows[p][i],windows[HEALTHY][i]
                if x["coverage"] is not None and y["coverage"] is not None and y["coverage"]>0 and x["coverage"]>=.95*y["coverage"]:
                    rec=(i+1)*20-end;pr=ratio(x["population_ticks"],y["population_ticks"]);cov=ratio(x["coverage"],y["coverage"]);break
            indices=range(80//20,end//20)
            mincov=min((windows[p][i]["coverage"] for i in indices if windows[p][i]["coverage"] is not None),default=None)
            worstpop=min((ratio(windows[p][i]["population_ticks"],windows[HEALTHY][i]["population_ticks"]) for i in indices if windows[HEALTHY][i]["population_ticks"]>0),default=None)
            final=[summ[k] for k in ks[p]]
            life=np.mean([float(r["mature_cohort_mean_lifespan"]) for r in final])
            survival=np.mean([r["survived"]=="True" for r in final])
            recovery.append(dict(**meta,policy=p,tier=DESIGN[p][1],coverage_rescue_fraction=rescue,min_outage_window_coverage=mincov,worst_outage_window_population_ratio=worstpop,recovery_ticks=rec,recovery_censored=int(rec is None),censor_at=400-end,recovery_window_population_ratio=pr,recovery_window_coverage_ratio=cov,final_survival=survival,mature_lifespan=life,final_population=ag[p]["full"]["end_population"]))
            summary.append(dict(**meta,policy=p,tier=DESIGN[p][1],outage_coverage=q["coverage"],outage_coverage_delta=difference(q,h,"coverage"),outage_query_rate=q["query_rate"],outage_reply_rate=q["reply_rate"],outage_publication_rate=q["publication_rate"],outage_population_ratio=ratio(q["population_ticks"],h["population_ticks"]),outage_starvation_rate=q["starvation_rate"],outage_survival=q["end_survival"],outage_uncovered_agent_ticks=q["uncovered_agent_ticks"],outage_uncovered_delta=q["uncovered_agent_ticks"]-h["uncovered_agent_ticks"],outage_fallback_share=q["fallback_share"],outage_blocked_stale=q["blocked_stale"],restoration_coverage=ag[p]["restoration"]["coverage"],restoration_population_ratio=ratio(ag[p]["restoration"]["population_ticks"],ag[HEALTHY]["restoration"]["population_ticks"]),full_coverage=ag[p]["full"]["coverage"],full_query_rate=ag[p]["full"]["query_rate"],full_operation_rate=ag[p]["full"]["operation_rate"],full_population_ratio=ratio(ag[p]["full"]["population_ticks"],ag[HEALTHY]["full"]["population_ticks"]),final_survival=survival,mature_lifespan=life))
        # Every legacy pair, and each versus matched healthy.
        pairs=[(p,HEALTHY) for p in arms[1:]]+[(b,a) for a,b in combinations(arms[1:],2)]
        def bootcols(p):
            rows=[]
            for j,k in enumerate(ks[p]):
                x=pvals[p]["outage"][j];y=pvals[p]["restoration"][j];r=summ[k]
                rows.append([x["covered_agent_ticks"],x["coverage_population_ticks"],x["population_ticks"],y["covered_agent_ticks"],y["coverage_population_ticks"],int(r["survived"]=="True"),float(r["mature_cohort_mean_lifespan"]),x["query_attempts"]])
            return np.array(rows).reshape(len(seeds),2,8).sum(axis=1)
        bc={p:bootcols(p) for p in arms}
        def vec(v,n):
            with np.errstate(divide="ignore",invalid="ignore"):
                return np.stack((v[...,0]/v[...,1],v[...,2]/n,v[...,3]/v[...,4],v[...,5]/n,v[...,6]/n,1000*v[...,7]/v[...,2]),axis=-1)
        metrics=("outage_coverage","outage_population_ticks","restoration_coverage","final_survival","mature_lifespan","outage_query_rate")
        for p,ref in pairs:
            diff=vec(bc[p].sum(axis=0),len(ks[p]))-vec(bc[ref].sum(axis=0),len(ks[ref]))
            row=dict(**meta,policy=p,reference=ref,**dict(zip(metrics,diff)))
            contrasts.append(row)
            for i,(k,j) in enumerate(zip(ks[p],ks[ref])):
                x,y=pvals[p]["outage"][i],pvals[ref]["outage"][i];u,v=pvals[p]["restoration"][i],pvals[ref]["restoration"][i]
                x1,y1=ratio(x["covered_agent_ticks"],x["coverage_population_ticks"]),ratio(y["covered_agent_ticks"],y["coverage_population_ticks"])
                u1,v1=ratio(u["covered_agent_ticks"],u["coverage_population_ticks"]),ratio(v["covered_agent_ticks"],v["coverage_population_ticks"])
                paired.append(dict(**meta,policy=p,reference=ref,scale=k[0],seed=k[1],outage_coverage_difference=x1-y1 if x1 is not None and y1 is not None else None,outage_population_ticks_difference=x["population_ticks"]-y["population_ticks"],restoration_coverage_difference=u1-v1 if u1 is not None and v1 is not None else None,final_survival_difference=int(summ[k]["survived"]=="True")-int(summ[j]["survived"]=="True"),lifespan_difference=float(summ[k]["mature_cohort_mean_lifespan"])-float(summ[j]["mature_cohort_mean_lifespan"])))
            if sn=="fresh" and (ref==HEALTHY or ref==label(dur,"lost")):
                dv=vec(bc[p][draws].sum(axis=1),len(ks[p]))-vec(bc[ref][draws].sum(axis=1),len(ks[ref]))
                for i,m in enumerate(metrics):
                    v=dv[:,i];v=v[np.isfinite(v)]
                    lo,hi=np.quantile(v,[.025,.975]) if len(v) else (None,None)
                    boot.append(dict(**meta,policy=p,reference=ref,metric=m,difference=diff[i],lower=lo,upper=hi,resamples=len(v),clusters=len(seeds)))
    for name,rows in (("outcomes.csv",summary),("phase_outcomes.csv",outcomes),("window_outcomes.csv",bywindow),("recovery.csv",recovery),("contrasts.csv",contrasts),("fresh_cluster_bootstrap.csv",boot),("exogenous_signature_checks.csv",checks),("renewal_nesting_checks.csv",nested),("preoutage_checks.csv",pre),("healthy_bridge_reproduction.csv",rep)):
        write_union(HERE/name,rows)
    writegz(HERE/"phase_curves.csv.gz",curves);writegz(HERE/"paired_contrasts.csv.gz",paired)
    print("Completed every registered phase, matched comparison and bootstrap.",flush=True)
if __name__=="__main__":main()
