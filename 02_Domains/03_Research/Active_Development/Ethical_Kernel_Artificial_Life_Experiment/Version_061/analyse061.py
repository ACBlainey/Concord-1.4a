"""Matched V061 analysis, including exact V060 bridge and preregistered bootstrap."""
import csv,gzip,json,hashlib
from itertools import product
from pathlib import Path
import numpy as np
from run061 import *
COL={k:i for i,k in enumerate(TRACE)}
def write(path,rows):
    with (gzip.open if path.suffix==".gz" else open)(path,"wt",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def ratio(a,b):return float(a/b) if b else None
def main():
    traces={};sums={};sig={};renew={};pre={};checks=[];bridge=[];man=[]
    for s,amp,p in product(SCALES,AMPLITUDES,POLICIES):
        f=ROOT/"results"/f"{s}_{amp}_{p}.json.gz"
        with gzip.open(f,"rt") as g:rows=json.load(g)
        assert len(rows)==40
        man.append(dict(file=str(f.relative_to(ROOT)),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),bytes=f.stat().st_size,runs=len(rows)))
        for r in rows:
            z=r["summary"];seed=z["seed"];aid=z["aid_cap"];key=s,amp,aid,seed,p
            assert key not in sums
            assert sig.setdefault((s,seed),r["signature"])==r["signature"]
            assert pre.setdefault(key[:4],r["pre"])==r["pre"],key
            t=np.asarray(r["trace"],dtype=np.int64)
            assert t.shape==(401,len(TRACE))
            assert np.array_equal(t[:,0],np.arange(401))
            assert np.array_equal(np.diff(t[:,COL["coverage_population_ticks"]]),t[1:,COL["population"]])
            assert np.all(np.diff(t[:,COL["covered_agent_ticks"]])<=t[1:,COL["population"]])
            assert np.array_equal(renew.setdefault((s,amp,seed),t[:,COL["renewal_attempts"]]),t[:,COL["renewal_attempts"]])
            traces[key]=t;sums[key]=z
            checks.append(dict(scale=s,amplitude=amp,aid_cap=aid,seed=seed,policy=p,signature_match=1,preoutage_match=1,renewal_match=1))
        if p==HEALTHY:
            with open(ROOT/f"bridge_{s}_{amp}.csv") as g:old=list(csv.DictReader(g))
            for z in old:
                seed=int(z["seed"])
                if seed not in BRIDGE:continue
                aid=int(z["aid_cap"]);n=sums[s,amp,aid,seed,p]
                dif=[k for k in z if k!="seed_set" and z[k]!=("" if n[k] is None else str(n[k]))]
                assert not dif,(s,amp,aid,seed,dif)
                bridge.append(dict(scale=s,amplitude=amp,aid_cap=aid,seed=seed,matched_all_summary_fields_except_seed_set=1))
    assert len(traces)==1760 and len(bridge)==80
    for s,seed in product(SCALES,SEEDS):
        assert np.all(np.diff(renew[s,65,seed])>=np.diff(renew[s,55,seed]))
    write(ROOT/"archive_manifest.csv",man);write(ROOT/"verification.csv",checks);write(ROOT/"healthy_bridge_checks.csv",bridge)
    rng=np.random.default_rng(61001);draws=rng.integers(0,len(FRESH),size=(2000,len(FRESH)))
    outcomes=[];curves=[];paired=[];boots=[]
    def calc(a,start,end):
        delta=a[:,end,:]-a[:,start-1,:]
        def get(k):return delta[:,COL[k]]
        pop=get("coverage_population_ticks");covered=get("covered_agent_ticks")
        return dict(pop=pop,covered=covered,uncovered=pop-covered,queries=get("query_attempts"),replies=get("query_replies"),publications=get("publication_attempts"),peer_attempts=get("peer_attempted"),peer_admissions=get("peer_admitted"),peer_drops=get("peer_dropped"),peer_receipts=get("peer_received"),peer_region_receipts=get("peer_region_received"),starvations=get("starvation_deaths"),operations=get("query_attempts")+get("query_replies")+get("publication_attempts")+get("peer_attempted"),alive=(a[:,end,COL["population"]]>0).astype(int))
    def agg(v):
        p=v["pop"].sum()
        return dict(coverage=ratio(v["covered"].sum(),p),eligible_ticks=int(p),uncovered_ticks=int(v["uncovered"].sum()),mean_population_ticks=float(v["pop"].mean()),survival=float(v["alive"].mean()),**{k+"_per_1000":ratio(1000*v[k].sum(),p) for k in ("queries","replies","publications","peer_attempts","peer_admissions","peer_drops","peer_receipts","peer_region_receipts","starvations","operations")})
    for (ss,seeds),amp,aid,dur in product((("bridge",BRIDGE),("fresh",FRESH)),AMPLITUDES,AIDS,DURATIONS):
        end=80+dur;arms=[HEALTHY]+[label(dur,t) for t in TIERS]
        meta=dict(seed_set=ss,amplitude=amp,aid_cap=aid,duration=dur)
        keys={p:[(s,amp,aid,seed,p) for seed in seeds for s in SCALES] for p in arms}
        arr={p:np.stack([traces[k] for k in keys[p]]) for p in arms}
        life={p:np.array([sums[k]["mature_cohort_mean_lifespan"] for k in keys[p]]) for p in arms}
        phases={"pre":(1,80),"outage":(81,end),"last20":(end-19,end),"restoration":(end+1,end+40),"full":(1,400)}
        data={p:{phase:calc(arr[p],a,b) for phase,(a,b) in phases.items()} for p in arms}
        for p in arms:
            for phase,(a,b) in phases.items():
                v=agg(data[p][phase]);base=agg(data[HEALTHY][phase])
                outcomes.append(dict(**meta,policy=p,phase=phase,start=a,end=b,**v,coverage_delta=(v["coverage"]-base["coverage"]) if v["coverage"] is not None and base["coverage"] is not None else None,population_ratio=ratio(v["mean_population_ticks"],base["mean_population_ticks"]),final_survival=float((arr[p][:,-1,COL["population"]]>0).mean()),mature_lifespan=float(life[p].mean())))
            tot=arr[p].sum(axis=0)
            for t in range(1,401):
                delta=tot[t]-tot[t-1]
                curves.append(dict(**meta,policy=p,tick=t,coverage=ratio(delta[COL["covered_agent_ticks"]],delta[COL["coverage_population_ticks"]]),population=float(tot[t,COL["population"]]/len(keys[p]))))
            for base in ([HEALTHY] if p==label(dur,"lost") else ([HEALTHY,label(dur,"lost")] if p!=HEALTHY else [])):
                a=data[p]["outage"];b=data[base]["outage"]
                for i,k in enumerate(keys[p]):
                    paired.append(dict(**meta,scale=k[0],seed=k[3],policy=p,comparator=base,covered=int(a["covered"][i]),eligible=int(a["pop"][i]),base_covered=int(b["covered"][i]),base_eligible=int(b["pop"][i]),population_delta=int(a["pop"][i]-b["pop"][i]),final_survival_delta=int(data[p]["full"]["alive"][i]-data[base]["full"]["alive"][i]),mature_lifespan_delta=float(life[p][i]-life[base][i])))
                if ss=="fresh":
                    def cluster(v):return v.reshape(len(FRESH),2).sum(axis=1)[draws].sum(axis=1)
                    def rates(v,k):return cluster(v[k])/np.maximum(cluster(v["pop"]),1)
                    metrics={"outage_coverage":rates(a,"covered")-rates(b,"covered"),"outage_population_ticks":cluster(a["pop"]-b["pop"])/20,"restoration_coverage":rates(data[p]["restoration"],"covered")-rates(data[base]["restoration"],"covered"),"final_survival":cluster(data[p]["full"]["alive"]-data[base]["full"]["alive"])/20,"mature_lifespan":cluster(life[p]-life[base])/20,"outage_operations_per_1000":1000*(rates(a,"operations")-rates(b,"operations"))}
                    for metric,values in metrics.items():boots.append(dict(**meta,policy=p,comparator=base,metric=metric,bootstrap_mean=float(values.mean()),lower=float(np.quantile(values,.025)),upper=float(np.quantile(values,.975)),resamples=2000))
    write(ROOT/"outcomes061.csv",outcomes);write(ROOT/"phase_curves061.csv.gz",curves);write(ROOT/"paired061.csv.gz",paired);write(ROOT/"bootstrap061.csv",boots)
    print(f"{len(traces)} matched runs; {len(bridge)} exact bridge reproductions; {len(checks)} matched pre-outage and exogenous checks; 40 nested renewal checks.")
    for d in DURATIONS:
        print("DURATION",d)
        for p in [HEALTHY]+[label(d,t) for t in TIERS]:
            a=[r for r in outcomes if r["duration"]==d and r["policy"]==p and r["phase"]=="outage"]
            b=[r for r in outcomes if r["duration"]==d and r["policy"]==p and r["phase"]=="last20"]
            print(p,*[round(float(np.mean(x)),4) for x in ([r["coverage"] for r in a],[r["coverage"] for r in b],[r["operations_per_1000"] for r in a],[r["final_survival"] for r in a],[r["mature_lifespan"] for r in a])])
if __name__=="__main__":main()
