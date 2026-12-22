"""Pre-specified paired fresh/bridge analysis of adaptive scope."""
import csv,gzip,json,hashlib
from itertools import product,combinations
import numpy as np
from run064 import *
from analyse063 import write,ratio,PHASES
from run063 import TRACE as PARENT_TRACE
COL={k:i for i,k in enumerate(TRACE)}
CONTRASTS=tuple(product(ADAPTIVE,FIXED))+tuple(combinations(ADAPTIVE,2))
def main():
    traces={};summ={};founders={};exog={};renew={};manifest=[];checks=[];rep=[]
    refdir=ROOT.parent/"Version_063"
    if not refdir.exists():refdir=ROOT.parent/"v063"
    with open(refdir/"archive_manifest.csv") as f:refhash={r["file"]:r["sha256"] for r in csv.DictReader(f)}
    bridge=[]
    for s,pop,p in product(SCALES,POPS,POLICIES):
        f=ROOT/"results"/f"{s}_{pop}_{p}.json.gz"
        with gzip.open(f,"rt") as g:rows=json.load(g)
        assert len(rows)==20
        manifest.append(dict(file=str(f.relative_to(ROOT)),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),bytes=f.stat().st_size,runs=len(rows)))
        if p in FIXED:
            ref=refdir/"results"/f.name
            assert hashlib.sha256(ref.read_bytes()).hexdigest()==refhash[str(ref.relative_to(refdir))]
            with gzip.open(ref,"rt") as g:old={r["summary"]["seed"]:r for r in json.load(g)}
        for r in rows:
            z=r["summary"];seed=z["seed"];key=s,pop,seed,p
            assert key not in summ and founders.setdefault((s,pop,seed),r["founder_signature"])==r["founder_signature"]
            assert exog.setdefault((s,seed),r["exogenous_signature"])==r["exogenous_signature"]
            t=np.asarray(r["trace"],dtype=np.int64)
            assert t.shape==(401,len(TRACE)) and np.array_equal(t[:,0],np.arange(401))
            assert np.array_equal(np.diff(t[:,COL["coverage_population_ticks"]]),t[1:,COL["population"]])
            assert np.all(np.diff(t[:,COL["covered_agent_ticks"]])<=t[1:,COL["population"]])
            assert np.array_equal(renew.setdefault((s,seed),t[:,COL["renewal_attempts"]]),t[:,COL["renewal_attempts"]])
            assert np.array_equal(t[:,COL["contact_covered_ticks"]]+t[:,COL["isolated_covered_ticks"]],t[:,COL["covered_agent_ticks"]])
            assert np.all(t[:,COL["contact_actor_ticks"]]<=t[:,COL["coverage_population_ticks"]])
            assert not t[:,COL["query_attempts"]].any()
            assert np.array_equal(t[:,COL["scope_slots"]],sum(t[:,COL[f"scope_r{rad}"]] for rad in PEER_RANGES))
            if p in FIXED and seed in BRIDGE:
                o=old[seed];diff=[k for k,v in o["summary"].items() if k!="seed_set" and z[k]!=v]
                assert not diff,(key,diff)
                assert np.array_equal(t[:,[COL[k] for k in PARENT_TRACE]],np.array(o["trace"]))
                assert r["founder_signature"]==o["founder_signature"] and r["exogenous_signature"]==o["exogenous_signature"]
                bridge.append(dict(summary=o["summary"],trace=o["trace"],founder_signature=o["founder_signature"],exogenous_signature=o["exogenous_signature"]))
                rep.append(dict(scale=s,founding_population=pop,seed=seed,policy=p,summary_exact=1,trace_exact=1,reference_sha256=refhash[str(ref.relative_to(refdir))]))
            summ[key]=z;traces[key]=t
            checks.append(dict(scale=s,founding_population=pop,seed=seed,policy=p,founders_match=1,exogenous_match=1,renewal_match=1,trace_checked=1))
    assert len(traces)==840 and len(rep)==240 and len(exog)==40 and len(founders)==120
    with gzip.open(ROOT/"bridge064.json.gz","wt",compresslevel=5) as f:json.dump(dict(parent="V063",trace_fields=PARENT_TRACE,runs=bridge),f,separators=(",",":"))
    write(ROOT/"archive_manifest.csv",manifest);write(ROOT/"verification.csv",checks);write(ROOT/"bridge_checks.csv",rep)
    rng=np.random.default_rng(64001);draws=rng.integers(0,len(FRESH),size=(2000,len(FRESH)))
    outcomes=[];windows=[];boots=[];paired=[]
    mapping=dict(pop="coverage_population_ticks",covered="covered_agent_ticks",contact="contact_actor_ticks",incidence="contact_incidence_ticks",operations="messages_sent",distance="send_distance_sum",plans="remote_plans_started",remote_harvest="region_remote_exploit_harvest",total_harvest="energy_eaten",starvations="starvation_deaths",receipts="region_reports_received",age_sum="fresh_region_age_sum",record_ticks="fresh_region_record_ticks",**{k:k for k in NEW_SLOT})
    rate_keys=("operations","plans","remote_harvest","total_harvest","starvations","receipts")
    def calc(a,start,end):
        d=a[:,end,:]-a[:,start-1,:]
        return dict(**{n:d[:,COL[k]] for n,k in mapping.items()},alive=(a[:,end,COL["population"]]>0).astype(int))
    def agg(v,span):
        totals={k:np.sum(a) for k,a in v.items()};t=totals;pop=t["pop"];slots=t["scope_slots"]
        return dict(coverage=ratio(t["covered"],pop),contact_fraction=ratio(t["contact"],pop),mean_population=float(v["pop"].mean()/span),phase_survival=float(v["alive"].mean()),eligible_ticks=int(pop),
          mean_attempted_distance=ratio(t["distance"],t["operations"]),mean_report_age=ratio(t["age_sum"],t["record_ticks"]),
          mean_selected_radius=ratio(t["scope_radius_sum"],slots),probes_per_slot=ratio(t["scope_probes"],slots),target_met_fraction=ratio(t["scope_target_met"],slots) if t["scope_target_sum"] else None,
          **{f"r{r}_fraction":ratio(t[f"scope_r{r}"],slots) for r in PEER_RANGES},**{f"target{r}_fraction":ratio(t[f"scope_target{r}"],slots) if t["scope_target_sum"] else None for r in (1,2,4)},
          **{k+"_per_1000":ratio(1000*t[k],pop) for k in rate_keys})
    def cluster(v):return v.reshape(len(FRESH),2).sum(axis=1)[draws].sum(axis=1)
    def rates(v,k,den="pop"):
        num=cluster(v[k]);d=cluster(v[den]);return np.divide(num,d,out=np.full(num.shape,np.nan),where=d>0)
    for ss,seeds in (("bridge",BRIDGE),("fresh",FRESH)):
        keys={(pop,p):[(s,pop,seed,p) for seed in seeds for s in SCALES] for pop,p in product(POPS,POLICIES)}
        arr={k:np.stack([traces[ix] for ix in ks]) for k,ks in keys.items()}
        life={k:np.array([summ[ix]["mature_cohort_mean_lifespan"] for ix in ks]) for k,ks in keys.items()}
        data={k:{ph:calc(a,start,end) for ph,(start,end) in PHASES.items()} for k,a in arr.items()}
        for (pop,p),a in arr.items():
            meta=dict(seed_set=ss,founding_population=pop,policy=p)
            for ph,(start,end) in PHASES.items():
                outcomes.append(dict(**meta,phase=ph,start=start,end=end,**agg(data[pop,p][ph],end-start+1),final_survival=float(data[pop,p]["full"]["alive"].mean()),mature_lifespan=float(life[pop,p].mean())))
            for start in range(1,401,20):windows.append(dict(**meta,start=start,end=start+19,**agg(calc(a,start,start+19),20)))
        for pop in POPS:
            for p,b in CONTRASTS:
                for ph,(start,end) in PHASES.items():
                    x=data[pop,p][ph];y=data[pop,b][ph];meta=dict(seed_set=ss,founding_population=pop,phase=ph,policy=p,comparator=b)
                    for i,k in enumerate(keys[pop,p]):
                        paired.append(dict(**meta,scale=k[0],seed=k[2],**{n:int(x[n][i]) for n in x},**{"base_"+n:int(y[n][i]) for n in y},lifespan_delta=float(life[pop,p][i]-life[pop,b][i])))
                    if ss=="fresh":
                        ms={"coverage":rates(x,"covered")-rates(y,"covered"),"contact":rates(x,"contact")-rates(y,"contact"),"mean_attempted_distance":rates(x,"distance","operations")-rates(y,"distance","operations"),"mean_selected_radius":rates(x,"scope_radius_sum","scope_slots")-rates(y,"scope_radius_sum","scope_slots"),"mean_report_age":rates(x,"age_sum","record_ticks")-rates(y,"age_sum","record_ticks"),"population_ticks":cluster(x["pop"]-y["pop"])/20,"final_survival":cluster(data[pop,p]["full"]["alive"]-data[pop,b]["full"]["alive"])/20,"mature_lifespan":cluster(life[pop,p]-life[pop,b])/20,**{k+"_per_1000":1000*(rates(x,k)-rates(y,k)) for k in rate_keys}}
                        for metric,v in ms.items():
                            v=v[np.isfinite(v)]
                            boots.append(dict(**meta,metric=metric,bootstrap_mean=float(v.mean()) if len(v) else None,lower=float(np.quantile(v,.025)) if len(v) else None,upper=float(np.quantile(v,.975)) if len(v) else None,resamples=2000,valid_resamples=len(v)))
    write(ROOT/"outcomes064.csv",outcomes);write(ROOT/"windows064.csv.gz",windows);write(ROOT/"paired064.csv.gz",paired);write(ROOT/"bootstrap064.csv",boots)
    print(f"{len(traces)} matched runs; {len(rep)} exact bridge summaries/traces; {len(exog)} exogenous groups; {len(founders)} founder groups.")
    fields=("coverage","mean_selected_radius","mean_attempted_distance","mean_report_age","probes_per_slot","plans_per_1000","remote_harvest_per_1000","total_harvest_per_1000","final_survival","mature_lifespan")
    print("phase pop policy",*fields)
    for a in outcomes:
        if a["seed_set"]=="fresh" and a["phase"] in ("early","full"):print(a["phase"],a["founding_population"],a["policy"],*[round(a[k],4) if a[k] is not None else None for k in fields])
if __name__=="__main__":main()
