"""Verify matched physical experiments and evaluate cost/funding sensitivity."""
from rush068 import *
import csv,gzip
def write(name,rows):
    with (gzip.open if name.endswith(".gz") else open)(ROOT/name,"wt",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def ratio(a,b):return float(a/b) if b else None
def summarize(a):
    s=dict(zip(SUMMARY_FIELDS,a.mean(axis=0)));candidates=s["decisions"];dep=s["departures"]
    return dict(departures=s["departures"],death_pct=100*s["deaths"]/candidates,death_pct_departed=100*ratio(s["deaths"],dep) if dep else None,
        empty_pct=100*s["empty"]/candidates,net_per_candidate=s["net"]/candidates,harvest_per_candidate=s["harvest"]/candidates,travel_per_candidate=s["travel"]/candidates,
        end_stock=s["end_stock"],external_loss=s["external_loss"],mean_report_age=ratio(s["age_sum"],dep),initial_departures=s["initial_departures"],feedback_departures=s["feedback_departures"],
        ledger_blocked=s["ledger_blocked"],max_claim_units=s["max_claim_units"],scout_based_departures=s["scout_based_departures"],scout_observed_stock=s["scout_observed_stock"],wait_per_candidate=s["wait_total"]/candidates)
def main():
    manifest=[];bridge_checks=[];out=[];waves=[];times=[];tables={};sig0=None
    ref=ROOT.parent/"Version_067"
    if not ref.exists():ref=ROOT.parent/"v067"
    parent_hash={}
    for path in (ref/"archive_manifest.csv",ref/"supplement_archive_manifest.csv"):
        with open(path) as f:parent_hash.update({r["file"]:r["sha256"] for r in csv.DictReader(f)})
    ix={k:i for i,k in enumerate(SUMMARY_FIELDS)};ti={k:i for i,k in enumerate(TRACE_FIELDS)}
    for cap,external in product(CAPS,LOSS):
        file=ROOT/f"results_C{cap}_L{external}.npz"
        with np.load(file,allow_pickle=False) as b:
            meta=json.loads(str(b["metadata"]));inp=b["inputs"];s=b["summaries"];w=b["waves"];t=b["traces"]
        sig=hashlib.sha256(inp.tobytes()).hexdigest()
        assert sig==meta["input_sha256"] and np.array_equal(inp,np.stack([np.stack(seed_inputs(seed)) for seed in SEEDS]))
        if sig0 is None:sig0=sig
        assert sig==sig0 and tuple(meta["seed_ids"])==SEEDS and meta["contexts"]==[list(x) for x in product(DIST,SOURCES,FLAGS,FLAGS,RULES)]
        assert meta["capacity"]==cap and meta["external_loss_rate"]==external and meta["summary_fields"]==list(SUMMARY_FIELDS) and meta["wave_fields"]==list(WAVE_FIELDS) and meta["trace_fields"]==list(TRACE_FIELDS)
        assert s.shape==(48,len(SEEDS),len(SUMMARY_FIELDS)) and w.shape==(48,len(SEEDS),3,len(WAVE_FIELDS)) and t.shape==(48,len(SEEDS),TICKS,len(TRACE_FIELDS))
        assert np.array_equal(w.sum(axis=2),s[:,:,:len(WAVE_FIELDS)])
        def get(k):return s[:,:,ix[k]]
        def ts(k):return t[:,:,:,ti[k]].sum(axis=2)
        assert np.all(get("decisions")==N) and np.array_equal(get("departures"),get("returns")+get("deaths"))
        assert np.array_equal(get("harvest")+get("end_stock")+get("external_loss"),np.full_like(get("harvest"),cap))
        assert np.array_equal(get("net"),get("harvest")-get("travel")) and np.array_equal(get("net"),get("returned_reserves")-get("departing_reserves"))
        assert np.all(t[:,:,-1,ti["outbound"]]==0) and np.all(get("renewal_input")==0)
        for k in ("decisions","departures","returns","deaths","empty","harvest","travel","sent_positive","sent_negative","accepted_positive","accepted_negative","ledger_blocked","external_loss"):assert np.array_equal(get(k),ts(k))
        assert np.array_equal(get("departures"),ts("arrivals")) and np.array_equal(get("end_stock"),t[:,:,-1,ti["stock"]])
        assert np.all((t[:,:,:,ti["stock"]]>=0)&(t[:,:,:,ti["stock"]]<=cap))
        assert np.all(np.diff(t[:,:,:,ti["latest_obs_tick"]],axis=2)>=0)
        if external==0:
            filename=f"{'supplement' if cap==0 else 'results'}_C{cap}_R0.npz";path=ref/filename
            assert hashlib.sha256(path.read_bytes()).hexdigest()==parent_hash[filename]
            with np.load(path,allow_pickle=False) as b:
                pm=json.loads(str(b["metadata"]));ps=b["summaries"];pw=b["waves"];pt=b["traces"];pi=b["inputs"]
            assert tuple(pm["seed_ids"][:128])==BRIDGE and np.array_equal(pi[:128],inp[:128])
        manifest.append(dict(file=file.name,sha256=hashlib.sha256(file.read_bytes()).hexdigest(),bytes=file.stat().st_size,contexts=48,seeds=len(SEEDS),runs=48*len(SEEDS),input_sha256=sig))
        for j,(d,source,scout,ledger,rule) in enumerate(meta["contexts"]):
            k=cap,external,d,source,scout,ledger,rule;assert k not in tables;z=s[j];tables[k]=z
            if not external and not scout and not ledger:
                psource="truth" if source=="truth" else ("false_high" if cap==0 else "reversed")
                pidx=pm["contexts"].index([d,psource,"all_fast",rule])
                assert np.array_equal(ps[pidx,:128],z[:128,:len(OLD_SUMMARY)])
                assert np.array_equal(pw[pidx,:128],w[j,:128])
                assert np.array_equal(pt[pidx,:128],t[j,:128,:101,:len(OLD_TRACE)])
                bridge_checks.append(dict(capacity=cap,distance=d,source=source,rule=rule,seed_count=128,summary_exact=1,waves_exact=1,trace_exact=1,parent_file=filename,parent_sha256=parent_hash[filename]))
            key=dict(capacity=cap,external_loss_rate=external,distance=d,source=source,scout=int(scout),ledger=int(ledger),rule=rule)
            for group,sl in (("bridge",slice(0,128)),("fresh",slice(128,None))):
                out.append(dict(seed_set=group,**key,**summarize(z[sl])))
                for wi in range(3):
                    a=w[j,sl,wi,:].mean(axis=0);x=dict(zip(WAVE_FIELDS,a))
                    waves.append(dict(seed_set=group,**key,wave=wi+1,departures=x["departures"],death_pct=100*x["deaths"]/x["decisions"],net_per_candidate=x["net"]/x["decisions"],harvest=x["harvest"],travel=x["travel"]))
                if group=="fresh":
                    for tick in range(TICKS):times.append(dict(**key,tick=tick,**dict(zip(TRACE_FIELDS,t[j,sl,tick,:].mean(axis=0).tolist()))))
    assert len(tables)==288 and sum(r["seed_count"] for r in bridge_checks)==4608
    write("archive_manifest.csv",manifest);write("bridge_checks.csv",bridge_checks);write("outcomes068.csv",out);write("waves068.csv",waves);write("timeseries068.csv.gz",times)
    pairs=[];metrics={"death_pct":("deaths",100/N),"net_per_candidate":("net",1/N),"departures":("departures",1),"external_loss":("external_loss",1),"end_stock":("end_stock",1)}
    def metric(k,m):
        field,scale=metrics[m];return tables[k][128:,ix[field]]*scale
    def add(a,b,name):
        key=dict(capacity=a[0],external_loss_rate=a[1],distance=a[2],source=a[3],scout=int(a[4]),ledger=int(a[5]),rule=a[6],comparison=name,comparator_source=b[3],comparator_scout=int(b[4]),comparator_ledger=int(b[5]))
        for m in metrics:pairs.append((dict(**key,metric=m),metric(a,m)-metric(b,m)))
    basekeys=list(product(CAPS,LOSS,DIST,SOURCES,RULES))
    for cap,external,d,source,rule in basekeys:
        key=lambda scout,ledger:(cap,external,d,source,scout,ledger,rule)
        for ledger in FLAGS:add(key(True,ledger),key(False,ledger),"scout_minus_no_scout")
        for scout in FLAGS:add(key(scout,True),key(scout,False),"ledger_minus_no_ledger")
        meta=dict(capacity=cap,external_loss_rate=external,distance=d,source=source,scout=1,ledger=1,rule=rule,comparison="factorial_interaction",comparator_source=source,comparator_scout=0,comparator_ledger=0)
        for m in metrics:pairs.append((dict(**meta,metric=m),metric(key(True,True),m)-metric(key(True,False),m)-metric(key(False,True),m)+metric(key(False,False),m)))
    for cap,external,d,scout,ledger,rule in product(CAPS,LOSS,DIST,FLAGS,FLAGS,RULES):
        add((cap,external,d,"mismatch",scout,ledger,rule),(cap,external,d,"truth",scout,ledger,rule),"mismatch_minus_truth")
    rng=np.random.default_rng(68001);draws=rng.integers(0,len(FRESH),(2000,len(FRESH)));weights=np.stack([np.bincount(row,minlength=len(FRESH)) for row in draws])/len(FRESH)
    values=np.stack([v for _,v in pairs]);boot=values@weights.T;lo,hi=np.quantile(boot,[.025,.975],axis=1)
    write("bootstrap068.csv",[dict(**meta,paired_mean=float(v.mean()),lower=float(lo[j]),upper=float(hi[j]),seeds=len(FRESH),resamples=len(draws)) for j,(meta,v) in enumerate(pairs)])
    # Derived cost/funding scenarios. Same physical results, no additional random draws.
    costs=[];aggregate=[];cost_pairs=[]
    for multiplier,budget,waitprice,ledger,policy in product((1,4,16),(96,384),(0,.25),FLAGS,("never","always","distance8")):
        vals=[];netvectors=[];deathvectors=[]
        for cap,external,d,source,rule in basekeys:
            requested=policy=="always" or (policy=="distance8" and d>=8)
            fee=2*d*multiplier;funded=requested and fee<=budget;paid=fee if funded else 0
            a=(cap,external,d,source,funded,ledger,rule);b=(cap,external,d,source,False,ledger,rule)
            v=summarize(tables[a][128:]);vb=summarize(tables[b][128:]);waitcost=waitprice*v["wait_per_candidate"]
            net=v["net_per_candidate"]-paid/N-waitcost
            assert paid<=budget
            row=dict(capacity=cap,external_loss_rate=external,distance=d,source=source,rule=rule,ledger=int(ledger),policy=policy,multiplier=multiplier,budget=budget,wait_price=waitprice,requested=int(requested),funded=int(funded),fee=paid,unspent_budget=budget-paid,wait_per_candidate=v["wait_per_candidate"],death_pct=v["death_pct"],net_before_scout_cost=v["net_per_candidate"],adjusted_net_per_candidate=net,net_delta_vs_no_scout=net-vb["net_per_candidate"],death_pct_delta_vs_no_scout=v["death_pct"]-vb["death_pct"],break_even_scout_fee=(v["net_per_candidate"]-vb["net_per_candidate"]-waitcost)*N if funded else None)
            costs.append(row);vals.append(row)
            netvectors.append(metric(a,"net_per_candidate")-paid/N-waitcost-metric(b,"net_per_candidate"))
            deathvectors.append(metric(a,"death_pct")-metric(b,"death_pct"))
        mean=lambda k:float(np.mean([r[k] for r in vals]))
        meta=dict(multiplier=multiplier,budget=budget,wait_price=waitprice,ledger=int(ledger),policy=policy,contexts=len(vals))
        aggregate.append(dict(**meta,**{k:mean(k) for k in ("requested","funded","fee","unspent_budget","wait_per_candidate","death_pct","adjusted_net_per_candidate","net_delta_vs_no_scout","death_pct_delta_vs_no_scout")}))
        for m,v in (("adjusted_net_delta",np.mean(netvectors,axis=0)),("death_pct_delta",np.mean(deathvectors,axis=0))):
            a=v[draws].mean(axis=1);cost_pairs.append(dict(**meta,metric=m,paired_mean=float(v.mean()),lower=float(np.quantile(a,.025)),upper=float(np.quantile(a,.975)),seeds=len(FRESH),resamples=len(draws)))
    write("cost_contexts068.csv",costs);write("cost_aggregates068.csv",aggregate);write("cost_bootstrap068.csv",cost_pairs)
    print(f"73,728 physical runs, 288 matched contexts, {sum(r['seed_count'] for r in bridge_checks)} exact V067 bridge runs. Cost accounting {len(costs)} derived context-policy cells.")
    for r in out:
        if r["seed_set"]=="fresh" and r["external_loss_rate"]==0 and r["distance"]==16 and r["rule"]=="timeless":
            print(r["capacity"],r["source"],r["scout"],r["ledger"],*[round(r[k],4) if r[k] is not None else None for k in ("departures","death_pct","net_per_candidate","ledger_blocked","end_stock","scout_observed_stock")])
    print("Equal-context weighted cost grid (wait price .25, ledger enabled):")
    for r in aggregate:
        if r["wait_price"]==.25 and r["ledger"]:
            print(r["multiplier"],r["budget"],r["policy"],*[round(r[k],4) for k in ("funded","fee","death_pct","adjusted_net_per_candidate","net_delta_vs_no_scout")])
if __name__=="__main__":main()
