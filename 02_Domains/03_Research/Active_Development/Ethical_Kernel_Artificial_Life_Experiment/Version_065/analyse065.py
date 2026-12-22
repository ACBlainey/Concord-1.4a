"""Matched V065 factorial and report calibration diagnostics."""
import csv,gzip,json,hashlib
from itertools import product
import numpy as np
from run065 import *
from analyse063 import write,ratio,PHASES
from run064 import TRACE as PARENT_TRACE
COL={k:i for i,k in enumerate(TRACE)}
CONTRASTS=(("low_send","peer12"),("low_use","peer12"),("low_both","peer12"),("low_both","low_send"),("low_both","low_use"))
MAPPING=dict(pop="coverage_population_ticks",covered="covered_agent_ticks",operations="messages_sent",plans="remote_plans_started",remote_harvest="region_remote_exploit_harvest",total_harvest="energy_eaten",starvations="starvation_deaths",receipts="region_reports_received",**{k:k for k in COUNTERS})
RATE=("operations","plans","remote_harvest","total_harvest","starvations","receipts","low_sent","low_received","warn_evaluated","warn_overrides")
RATIOS=dict(coverage=("covered","pop"),warning_coverage=("warn_eligible_ticks","pop"),low_report_fraction=("low_received","receipts"),low_confirmation=("low_actual_low","low_received"),high_confirmation=("high_actual_high","high_received"),warning_confirmation=("warn_implicated_actual_low","warn_implicated"),override_fraction=("warn_overrides","warn_evaluated"))
def main():
    traces={};summ={};founders={};exog={};renew={};manifest=[];checks=[];rep=[];bridge=[]
    refdir=ROOT.parent/"Version_064"
    if not refdir.exists():refdir=ROOT.parent/"v064"
    with open(refdir/"archive_manifest.csv") as f:refhash={r["file"]:r["sha256"] for r in csv.DictReader(f)}
    for s,pop,p in product(SCALES,POPS,POLICIES):
        f=ROOT/"results"/f"{s}_{pop}_{p}.json.gz"
        with gzip.open(f,"rt") as g:rows=json.load(g)
        assert len(rows)==20
        manifest.append(dict(file=str(f.relative_to(ROOT)),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),bytes=f.stat().st_size,runs=len(rows)))
        if p=="peer12":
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
            assert sum(z[k] for k in BIN_FIELDS if k.endswith("_n"))==z["region_reports_received"]
            if p=="peer12" and seed in BRIDGE:
                o=old[seed];diff=[k for k,v in o["summary"].items() if k!="seed_set" and z[k]!=v]
                assert not diff,(key,diff)
                assert np.array_equal(t[:,[COL[k] for k in PARENT_TRACE]],np.array(o["trace"]))
                assert r["founder_signature"]==o["founder_signature"] and r["exogenous_signature"]==o["exogenous_signature"]
                bridge.append(dict(summary=o["summary"],trace=o["trace"],founder_signature=o["founder_signature"],exogenous_signature=o["exogenous_signature"]))
                rep.append(dict(scale=s,founding_population=pop,seed=seed,policy=p,summary_exact=1,trace_exact=1,reference_sha256=refhash[str(ref.relative_to(refdir))]))
            summ[key]=z;traces[key]=t
            checks.append(dict(scale=s,founding_population=pop,seed=seed,policy=p,founders_match=1,exogenous_match=1,renewal_match=1,trace_checked=1))
    assert len(traces)==480 and len(rep)==60 and len(exog)==40 and len(founders)==120
    with gzip.open(ROOT/"bridge065.json.gz","wt",compresslevel=5) as f:json.dump(dict(parent="V064",trace_fields=PARENT_TRACE,runs=bridge),f,separators=(",",":"))
    write(ROOT/"archive_manifest.csv",manifest);write(ROOT/"verification.csv",checks);write(ROOT/"bridge_checks.csv",rep)
    rng=np.random.default_rng(65001);draws=rng.integers(0,len(FRESH),size=(2000,len(FRESH)))
    outcomes=[];windows=[];boots=[];paired=[];calibration=[]
    def calc(a,start,end):
        d=a[:,end,:]-a[:,start-1,:]
        return dict(**{n:d[:,COL[k]] for n,k in MAPPING.items()},alive=(a[:,end,COL["population"]]>0).astype(int))
    def agg(v,span):
        t={k:np.sum(a) for k,a in v.items()};pop=t["pop"]
        return dict(eligible_ticks=int(pop),mean_population=float(v["pop"].mean()/span),phase_survival=float(v["alive"].mean()),
           **{k:ratio(t[n],t[d]) for k,(n,d) in RATIOS.items()},**{k+"_per_1000":ratio(1000*t[k],pop) for k in RATE},
           low_selected_slots=int(t["low_selected_slots"]),low_reserved_slots=int(t["low_reserved_slots"]),warn_overrides=int(t["warn_overrides"]),warn_evaluated=int(t["warn_evaluated"]),low_received=int(t["low_received"]),low_actual_low=int(t["low_actual_low"]),high_received=int(t["high_received"]),high_actual_high=int(t["high_actual_high"]),warn_implicated=int(t["warn_implicated"]),warn_implicated_actual_low=int(t["warn_implicated_actual_low"]))
    def cluster(v):return v.reshape(len(FRESH),2).sum(axis=1)[draws].sum(axis=1)
    def rates(v,k,den="pop"):
        num=cluster(v[k]);d=cluster(v[den]);return np.divide(num,d,out=np.full(num.shape,np.nan),where=d>0)
    def boot_metrics(v,full,life):
        return dict(**{k:rates(v,n,d) for k,(n,d) in RATIOS.items()},**{k+"_per_1000":1000*rates(v,k) for k in RATE},population_ticks=cluster(v["pop"])/20,final_survival=cluster(full["alive"])/20,mature_lifespan=cluster(life)/20)
    def boot_out(meta,ms):
        for metric,v in ms.items():
            v=v[np.isfinite(v)]
            boots.append(dict(**meta,metric=metric,bootstrap_mean=float(v.mean()) if len(v) else None,lower=float(np.quantile(v,.025)) if len(v) else None,upper=float(np.quantile(v,.975)) if len(v) else None,resamples=2000,valid_resamples=len(v)))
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
            for age,dist,kind in product(("young","mid","old"),("near","middle","far"),("low","mid","high")):
                base="receipt_"+"_".join((age,dist,kind));n,agree,error=[sum(summ[k][base+"_"+f] for k in keys[pop,p]) for f in ("n","agree","abs_error_milli")]
                calibration.append(dict(**meta,age=age,distance=dist,reported_stock=kind,n=n,actual_same_class=agree,confirmation=ratio(agree,n),mean_absolute_error=ratio(error,1000*n)))
        for pop in POPS:
            for ph,(start,end) in PHASES.items():
                m={p:boot_metrics(data[pop,p][ph],data[pop,p]["full"],life[pop,p]) for p in POLICIES} if ss=="fresh" else {}
                for p,b in CONTRASTS:
                    x=data[pop,p][ph];y=data[pop,b][ph];meta=dict(seed_set=ss,founding_population=pop,phase=ph,policy=p,comparator=b)
                    for i,k in enumerate(keys[pop,p]):paired.append(dict(**meta,scale=k[0],seed=k[2],**{n:int(x[n][i]) for n in x},**{"base_"+n:int(y[n][i]) for n in y},lifespan_delta=float(life[pop,p][i]-life[pop,b][i])))
                    if ss=="fresh":boot_out(meta,{k:m[p][k]-m[b][k] for k in m[p]})
                if ss=="fresh":boot_out(dict(seed_set=ss,founding_population=pop,phase=ph,policy="factorial_interaction",comparator="both-send-use+baseline"),{k:m["low_both"][k]-m["low_send"][k]-m["low_use"][k]+m["peer12"][k] for k in m["peer12"]})
    write(ROOT/"outcomes065.csv",outcomes);write(ROOT/"windows065.csv.gz",windows);write(ROOT/"paired065.csv.gz",paired);write(ROOT/"bootstrap065.csv",boots);write(ROOT/"receipt_calibration065.csv",calibration)
    print(f"{len(traces)} matched runs; {len(rep)} exact bridge summaries/traces; {len(exog)} exogenous groups; {len(founders)} founder groups.")
    fields=("coverage","warning_coverage","low_report_fraction","low_confirmation","high_confirmation","warn_overrides_per_1000","warn_overrides","warning_confirmation","total_harvest_per_1000","starvations_per_1000","final_survival","mature_lifespan")
    print("phase pop policy",*fields)
    for a in outcomes:
        if a["seed_set"]=="fresh" and a["phase"] in ("early","full"):print(a["phase"],a["founding_population"],a["policy"],*[round(a[k],4) if a[k] is not None else None for k in fields])
if __name__=="__main__":main()
