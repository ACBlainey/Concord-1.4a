"""V063 matched scope/founding-population measurements and cluster bootstrap."""
import csv,gzip,json,hashlib
from itertools import product
import numpy as np
from run063 import *
COL={k:i for i,k in enumerate(TRACE)}
PHASES={"early":(1,40),"first20":(1,20),"second20":(21,40),"winter1":(41,80),"year2":(81,160),"full":(1,400)}
DEFAULT={"peer":"peer12","board":"board7"}
CONTRASTS=(("peer12","board7"),)+tuple((p,DEFAULT["peer" if p.startswith("peer") else "board"]) for p in POLICIES if p not in DEFAULT.values())
def write(path,rows):
    with (gzip.open if path.suffix==".gz" else open)(path,"wt",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def ratio(a,b):return float(a/b) if b else None
def main():
    traces={};summ={};founders={};exog={};renew={};manifest=[];checks=[];rep=[]
    for s,pop,p in product(SCALES,POPS,POLICIES):
        f=ROOT/"results"/f"{s}_{pop}_{p}.json.gz"
        with gzip.open(f,"rt") as g:rows=json.load(g)
        assert len(rows)==20
        manifest.append(dict(file=str(f.relative_to(ROOT)),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),bytes=f.stat().st_size,runs=len(rows)))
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
            if p.startswith("board"):assert np.array_equal(t[:,COL["messages_sent"]],t[:,COL["query_replies"]])
            else:assert not t[:,COL["query_attempts"]].any()
            summ[key]=z;traces[key]=t
            checks.append(dict(scale=s,founding_population=pop,seed=seed,policy=p,founders_match=1,exogenous_match=1,renewal_match=1,trace_checked=1))
    assert len(traces)==960 and len(exog)==40 and len(founders)==120
    with gzip.open(ROOT/"bridge063.json.gz","rt") as g:old=json.load(g)["summaries"]
    for z in old:
        p=DEFAULT[z["policy"]];key=z["scale"],60,z["seed"],p;n=summ[key]
        diff=[k for k,v in z.items() if k not in ("policy","seed_set") and n[k]!=v]
        assert not diff,(key,diff)
        rep.append(dict(scale=key[0],founding_population=60,seed=key[2],policy=p,matched_all_summary_fields_except_policy_seed_set=1))
    assert len(rep)==40
    write(ROOT/"archive_manifest.csv",manifest);write(ROOT/"verification.csv",checks);write(ROOT/"bridge_checks.csv",rep)
    rng=np.random.default_rng(63001);draws=rng.integers(0,len(FRESH),size=(2000,len(FRESH)))
    outcomes=[];curves=[];paired=[];boots=[];crossover=[];density_contrasts=[]
    def calc(a,p,start,end):
        delta=a[:,end,:]-a[:,start-1,:]
        def get(k):return delta[:,COL[k]]
        pop=get("coverage_population_ticks");covered=get("covered_agent_ticks");contact=get("contact_actor_ticks")
        ops=get("query_attempts")+get("query_replies")+get("publication_attempts") if p.startswith("board") else get("messages_sent")
        return dict(pop=pop,covered=covered,contact=contact,incidence=get("contact_incidence_ticks"),contact_covered=get("contact_covered_ticks"),isolated_covered=get("isolated_covered_ticks"),operations=ops,records=get("board_record_ticks"),evictions=get("board_evictions"),rejections=get("board_capacity_rejections"),plans=get("remote_plans_started"),remote_harvest=get("region_remote_exploit_harvest"),starvations=get("starvation_deaths"),alive=(a[:,end,COL["population"]]>0).astype(int),receipts=get("region_reports_received"))
    def agg(v,span):
        pop=v["pop"].sum();c=v["contact"].sum()
        return dict(coverage=ratio(v["covered"].sum(),pop),contact_fraction=ratio(c,pop),neighbours_per_actor_tick=ratio(v["incidence"].sum(),pop),coverage_given_contact=ratio(v["contact_covered"].sum(),c),coverage_given_isolation=ratio(v["isolated_covered"].sum(),pop-c),eligible_ticks=int(pop),mean_population=float(v["pop"].mean()/span),phase_survival=float(v["alive"].mean()),**{k+"_per_1000":ratio(1000*v[k].sum(),pop) for k in ("operations","records","evictions","rejections","plans","remote_harvest","starvations","receipts")})
    def cluster(v):return v.reshape(len(FRESH),2).sum(axis=1)[draws].sum(axis=1)
    def rates(v,k):
        num=cluster(v[k]);den=cluster(v["pop"]);return np.divide(num,den,out=np.full(num.shape,np.nan),where=den>0)
    def boot_row(meta,metric,values):
        v=values[np.isfinite(values)]
        return dict(**meta,metric=metric,bootstrap_mean=float(v.mean()) if len(v) else None,lower=float(np.quantile(v,.025)) if len(v) else None,upper=float(np.quantile(v,.975)) if len(v) else None,resamples=2000,valid_resamples=len(v))
    for ss,seeds in (("bridge",BRIDGE),("fresh",FRESH)):
        keys={(pop,p):[(s,pop,seed,p) for seed in seeds for s in SCALES] for pop,p in product(POPS,POLICIES)}
        arr={k:np.stack([traces[ix] for ix in ks]) for k,ks in keys.items()}
        life={k:np.array([summ[ix]["mature_cohort_mean_lifespan"] for ix in ks]) for k,ks in keys.items()}
        data={k:{ph:calc(a,k[1],start,end) for ph,(start,end) in PHASES.items()} for k,a in arr.items()}
        for (pop,p),a in arr.items():
            meta=dict(seed_set=ss,founding_population=pop,policy=p)
            for ph,(start,end) in PHASES.items():
                v=agg(data[pop,p][ph],end-start+1)
                outcomes.append(dict(**meta,phase=ph,start=start,end=end,**v,final_survival=float(data[pop,p]["full"]["alive"].mean()),mature_lifespan=float(life[pop,p].mean())))
            for start in range(1,401,20):
                end=start+19;v=agg(calc(a,p,start,end),20)
                curves.append(dict(**meta,start=start,end=end,**v))
        for pop in POPS:
            for p,base in CONTRASTS:
                for ph,(start,end) in PHASES.items():
                    span=end-start+1;a=data[pop,p][ph];b=data[pop,base][ph]
                    ma=agg(a,span);mb=agg(b,span)
                    meta=dict(seed_set=ss,founding_population=pop,phase=ph,policy=p,comparator=base)
                    crossover.append(dict(**meta,coverage_delta=ma["coverage"]-mb["coverage"],contact_delta=ma["contact_fraction"]-mb["contact_fraction"],operations_rate_delta=ma["operations_per_1000"]-mb["operations_per_1000"]))
                    for i,k in enumerate(keys[pop,p]):
                        paired.append(dict(**meta,scale=k[0],seed=k[2],covered=int(a["covered"][i]),eligible=int(a["pop"][i]),base_covered=int(b["covered"][i]),base_eligible=int(b["pop"][i]),contact=int(a["contact"][i]),base_contact=int(b["contact"][i]),operations_delta=int(a["operations"][i]-b["operations"][i]),population_delta=int(a["pop"][i]-b["pop"][i]),final_survival_delta=int(data[pop,p]["full"]["alive"][i]-data[pop,base]["full"]["alive"][i]),mature_lifespan_delta=float(life[pop,p][i]-life[pop,base][i])))
                    if ss=="fresh":
                        ms={"coverage":rates(a,"covered")-rates(b,"covered"),"contact":rates(a,"contact")-rates(b,"contact"),"population_ticks":cluster(a["pop"]-b["pop"])/20,"final_survival":cluster(data[pop,p]["full"]["alive"]-data[pop,base]["full"]["alive"])/20,"mature_lifespan":cluster(life[pop,p]-life[pop,base])/20,**{k+"_per_1000":1000*(rates(a,k)-rates(b,k)) for k in ("operations","plans","remote_harvest","starvations")}}
                        for metric,v in ms.items():boots.append(boot_row(meta,metric,v))
        # Same-time population amplitude contrast for baseline mechanisms; founder sets not assumed nested.
        for pop in (8,24):
            for ph,(start,end) in PHASES.items():
                a,b,c,d=(data[pop,"peer12"][ph],data[pop,"board7"][ph],data[60,"peer12"][ph],data[60,"board7"][ph])
                meta=dict(seed_set=ss,founding_population=pop,comparator_population=60,phase=ph)
                ca=agg(a,end-start+1)["coverage"]-agg(b,end-start+1)["coverage"];cb=agg(c,end-start+1)["coverage"]-agg(d,end-start+1)["coverage"]
                density_contrasts.append(dict(**meta,peer_board_delta=ca,baseline_peer_board_delta=cb,difference_in_difference=ca-cb))
                if ss=="fresh":boots.append(boot_row(dict(seed_set=ss,founding_population=pop,phase=ph,policy="peer12_minus_board7",comparator="same_contrast_pop60"),"coverage_interaction",rates(a,"covered")-rates(b,"covered")-rates(c,"covered")+rates(d,"covered")))
    write(ROOT/"outcomes063.csv",outcomes);write(ROOT/"windows063.csv.gz",curves);write(ROOT/"paired063.csv.gz",paired);write(ROOT/"contrasts063.csv",crossover);write(ROOT/"density_interactions063.csv",density_contrasts);write(ROOT/"bootstrap063.csv",boots)
    print(f"{len(traces)} matched runs; {len(rep)} exact bridge reproductions; {len(exog)} exogenous groups; {len(founders)} matched founder groups.")
    print("PHASE founding_pop policy coverage contact neighbours mean_population ops_per_1000 remote_plans final_survival mature_life")
    for ph in ("early","full"):
      for pop,p in product(POPS,POLICIES):
        a=[r for r in outcomes if r["phase"]==ph and r["founding_population"]==pop and r["policy"]==p]
        print(ph,pop,p,*[round(float(np.mean([r[k] for r in a])),4) for k in ("coverage","contact_fraction","neighbours_per_actor_tick","mean_population","operations_per_1000","plans_per_1000","final_survival","mature_lifespan")])
if __name__=="__main__":main()
