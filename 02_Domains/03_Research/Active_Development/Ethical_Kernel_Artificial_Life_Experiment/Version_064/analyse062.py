"""Preregistered V062 phase, contrast and cluster-bootstrap analysis."""
import csv,gzip,json,hashlib
from itertools import product
import numpy as np
from run062 import *
COL={k:i for i,k in enumerate(TRACE)}
def write(path,rows):
    with (gzip.open if path.suffix==".gz" else open)(path,"wt",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def ratio(a,b):return float(a/b) if b else None
CONTRASTS=(("peer","board"),("none","board"),("none","peer"),("board_outage","board"),("peer_outage","peer"),("peer_outage","board_outage"))
PHASES={"full":(1,400),"pre":(1,79),"outage":(81,160),"last20":(141,160),"restoration":(161,200)}
def main():
    traces={};summ={};witness={};sig={};renew={};manifest=[];checks=[];rep=[];pre=[];nested=[]
    for s,amp,p in product(SCALES,AMPLITUDES,POLICIES):
        f=ROOT/"results"/f"{s}_{amp}_{p}.json.gz"
        with gzip.open(f,"rt") as g:rows=json.load(g)
        assert len(rows)==40
        manifest.append(dict(file=str(f.relative_to(ROOT)),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),bytes=f.stat().st_size,runs=len(rows)))
        for r in rows:
            z=r["summary"];seed=z["seed"];aid=z["aid_cap"];key=s,amp,aid,seed,p
            assert key not in summ and sig.setdefault((s,seed),r["signature"])==r["signature"]
            t=np.asarray(r["trace"],dtype=np.int64)
            assert t.shape==(401,len(TRACE)) and np.array_equal(t[:,0],np.arange(401))
            assert np.array_equal(np.diff(t[:,COL["coverage_population_ticks"]]),t[1:,COL["population"]])
            assert np.all(np.diff(t[:,COL["covered_agent_ticks"]])<=t[1:,COL["population"]])
            assert np.array_equal(renew.setdefault((s,amp,seed),t[:,COL["renewal_attempts"]]),t[:,COL["renewal_attempts"]])
            if p.startswith("board"):assert np.array_equal(t[:,COL["messages_sent"]],t[:,COL["query_replies"]])
            if p.startswith("peer"):assert not t[:,COL["query_attempts"]].any()
            if p=="none":assert not t[:,COL["messages_sent"]].any()
            summ[key]=z;traces[key]=t;witness[key]=(r["pre79"],r["pre80"])
            checks.append(dict(scale=s,amplitude=amp,aid_cap=aid,seed=seed,policy=p,signature_match=1,renewal_match=1,trace_checked=1))
    assert len(traces)==800
    with gzip.open(ROOT/"bridge062.json.gz","rt") as g:old=json.load(g)["summaries"]
    for z in old:
        p={"T21Foff":"board","D80_lost":"board_outage"}[z["policy"]]
        key=z["scale"],z["amplitude"],z["aid_cap"],z["seed"],p
        n=summ[key];diff=[k for k,v in z.items() if k not in ("seed_set","policy") and n[k]!=v]
        assert not diff,(key,diff)
        rep.append(dict(scale=key[0],amplitude=key[1],aid_cap=key[2],seed=key[3],policy=p,matched_all_summary_fields_except_policy_seed_set=1))
    assert len(rep)==160
    for s,seed in product(SCALES,SEEDS):
        assert np.all(np.diff(renew[s,65,seed])>=np.diff(renew[s,55,seed]))
        nested.append(dict(scale=s,seed=seed,nested_every_tick=1))
    for s,amp,aid,seed in product(SCALES,AMPLITUDES,AIDS,SEEDS):
        for policy,parent,index,tick in (("board_outage","board",1,80),("peer_outage","peer",0,79)):
            k=s,amp,aid,seed,policy; c=s,amp,aid,seed,parent
            assert witness[k][index]==witness[c][index],k
            pre.append(dict(scale=s,amplitude=amp,aid_cap=aid,seed=seed,policy=policy,matched_through=tick,matched=1))
    write(ROOT/"archive_manifest.csv",manifest);write(ROOT/"verification.csv",checks);write(ROOT/"healthy_and_fault_bridge_checks.csv",rep);write(ROOT/"preoutage_checks.csv",pre);write(ROOT/"nested_renewal_checks.csv",nested)
    rng=np.random.default_rng(62001);draws=rng.integers(0,len(FRESH),size=(2000,len(FRESH)))
    outcomes=[];curves=[];paired=[];boots=[]
    def calc(a,p,start,end):
        delta=a[:,end,:]-a[:,start-1,:]
        def get(k):return delta[:,COL[k]]
        pop=get("coverage_population_ticks");covered=get("covered_agent_ticks")
        ops=get("query_attempts")+get("query_replies")+get("publication_attempts") if p.startswith("board") else get("messages_sent")
        return dict(pop=pop,covered=covered,uncovered=pop-covered,queries=get("query_attempts"),replies=get("query_replies"),publications=get("publication_attempts"),peer_attempts=get("messages_sent") if p.startswith("peer") else np.zeros_like(pop),peer_receipts=get("messages_received") if p.startswith("peer") else np.zeros_like(pop),region_received=get("region_reports_received"),novel=get("region_novel_reports"),plans=get("remote_plans_started"),remote_harvest=get("region_remote_exploit_harvest"),starvations=get("starvation_deaths"),operations=ops,alive=(a[:,end,COL["population"]]>0).astype(int))
    def agg(v):
        p=v["pop"].sum();ops=v["operations"].sum()
        return dict(coverage=ratio(v["covered"].sum(),p),eligible_ticks=int(p),uncovered_ticks=int(v["uncovered"].sum()),mean_population_ticks=float(v["pop"].mean()),survival=float(v["alive"].mean()),covered_ticks_per_1000_operations=ratio(1000*v["covered"].sum(),ops),**{k+"_per_1000":ratio(1000*v[k].sum(),p) for k in ("queries","replies","publications","peer_attempts","peer_receipts","region_received","novel","plans","remote_harvest","starvations","operations")})
    for (ss,seeds),amp,aid in product((("bridge",BRIDGE),("fresh",FRESH)),AMPLITUDES,AIDS):
        meta=dict(seed_set=ss,amplitude=amp,aid_cap=aid)
        keys={p:[(s,amp,aid,seed,p) for seed in seeds for s in SCALES] for p in POLICIES}
        arr={p:np.stack([traces[k] for k in keys[p]]) for p in POLICIES}
        life={p:np.array([summ[k]["mature_cohort_mean_lifespan"] for k in keys[p]]) for p in POLICIES}
        data={p:{phase:calc(arr[p],p,a,b) for phase,(a,b) in PHASES.items()} for p in POLICIES}
        for p in POLICIES:
            for phase,(a,b) in PHASES.items():
                v=agg(data[p][phase])
                outcomes.append(dict(**meta,policy=p,phase=phase,start=a,end=b,**v,final_survival=float(data[p]["full"]["alive"].mean()),mature_lifespan=float(life[p].mean())))
            tot=arr[p].sum(axis=0)
            for t in range(1,401):
                delta=tot[t]-tot[t-1]
                curves.append(dict(**meta,policy=p,tick=t,coverage=ratio(delta[COL["covered_agent_ticks"]],delta[COL["coverage_population_ticks"]]),population=float(tot[t,COL["population"]]/len(keys[p]))))
        for p,base in CONTRASTS:
            for phase in PHASES:
                a=data[p][phase];b=data[base][phase]
                for i,k in enumerate(keys[p]):
                    paired.append(dict(**meta,phase=phase,scale=k[0],seed=k[3],policy=p,comparator=base,covered=int(a["covered"][i]),eligible=int(a["pop"][i]),base_covered=int(b["covered"][i]),base_eligible=int(b["pop"][i]),operations_delta=int(a["operations"][i]-b["operations"][i]),population_delta=int(a["pop"][i]-b["pop"][i]),final_survival_delta=int(data[p]["full"]["alive"][i]-data[base]["full"]["alive"][i]),mature_lifespan_delta=float(life[p][i]-life[base][i])))
                if ss=="fresh":
                    def cluster(v):return v.reshape(len(FRESH),2).sum(axis=1)[draws].sum(axis=1)
                    def rates(v,k):
                        num=cluster(v[k]);den=cluster(v["pop"]);return np.divide(num,den,out=np.full(num.shape,np.nan),where=den>0)
                    metrics={"coverage":rates(a,"covered")-rates(b,"covered"),"population_ticks":cluster(a["pop"]-b["pop"])/20,"final_survival":cluster(data[p]["full"]["alive"]-data[base]["full"]["alive"])/20,"mature_lifespan":cluster(life[p]-life[base])/20,**{k+"_per_1000":1000*(rates(a,k)-rates(b,k)) for k in ("operations","plans","remote_harvest","starvations")}}
                    for metric,values in metrics.items():
                        v=values[np.isfinite(values)]
                        boots.append(dict(**meta,phase=phase,policy=p,comparator=base,metric=metric,bootstrap_mean=float(v.mean()) if len(v) else None,lower=float(np.quantile(v,.025)) if len(v) else None,upper=float(np.quantile(v,.975)) if len(v) else None,resamples=2000,valid_resamples=len(v)))
    write(ROOT/"outcomes062.csv",outcomes);write(ROOT/"phase_curves062.csv.gz",curves);write(ROOT/"paired062.csv.gz",paired);write(ROOT/"bootstrap062.csv",boots)
    print(f"{len(traces)} matched runs; {len(rep)} exact bridge reproductions; {len(pre)} paired pre-fault checks; {len(nested)} nested renewal checks.")
    for phase in PHASES:
        print("PHASE",phase)
        for p in POLICIES:
            a=[r for r in outcomes if r["phase"]==phase and r["policy"]==p]
            print(p,*[round(float(np.mean([r[k] for r in a])),4) for k in ("coverage","operations_per_1000","plans_per_1000","remote_harvest_per_1000","starvations_per_1000","mean_population_ticks","final_survival","mature_lifespan")])
if __name__=="__main__":main()
