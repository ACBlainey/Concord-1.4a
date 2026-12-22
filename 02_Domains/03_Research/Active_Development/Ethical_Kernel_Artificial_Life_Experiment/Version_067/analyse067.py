"""Matched analysis of the controlled rush experiment."""
from rush067 import *
import csv,gzip
def write(name,rows):
    with (gzip.open if name.endswith(".gz") else open)(ROOT/name,"wt",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def ratio(n,d):return float(n/d) if d else None
def summary(a):
    z=dict(zip(WAVE_FIELDS,a.sum(axis=0)));n=z["decisions"];dep=z["departures"]
    return dict(candidates=int(n),departures_per_120=120*ratio(dep,n),death_pct_all=100*ratio(z["deaths"],n),death_pct_departed=100*ratio(z["deaths"],dep) if dep else None,
      empty_pct_all=100*ratio(z["empty"],n),empty_pct_departed=100*ratio(z["empty"],dep) if dep else None,nonpositive_pct_departed=100*ratio(z["nonpositive"],dep) if dep else None,
      net_per_candidate=ratio(z["net"],n),harvest_per_candidate=ratio(z["harvest"],n),travel_per_candidate=ratio(z["travel"],n),mean_report_age=ratio(z["age_sum"],dep),
      initial_departures_per_120=120*ratio(z["initial_departures"],n),feedback_departures_per_120=120*ratio(z["feedback_departures"],n),decision_stock_abs_error=ratio(z["decision_abs_stock_error"],dep),arrival_stock_abs_error=ratio(z["arrival_abs_stock_error"],dep))
def main():
    manifest=[];out=[];waves=[];times=[];tables={};input_sig=None
    for cap,renew in product(CAPS,RENEW):
        file=ROOT/f"results_C{cap}_R{renew}.npz"
        with np.load(file,allow_pickle=False) as b:
            meta=json.loads(str(b["metadata"]));inp=b["inputs"];s=b["summaries"];w=b["waves"];t=b["traces"]
        assert meta["summary_fields"]==list(SUMMARY_FIELDS) and meta["wave_fields"]==list(WAVE_FIELDS) and meta["trace_fields"]==list(TRACE_FIELDS)
        assert meta["capacity"]==cap and meta["renewal"]==renew and tuple(meta["seed_ids"])==SEEDS
        assert meta["contexts"]==[list(x) for x in product(DIST,SOURCES,FEEDBACK,RULES)]
        sig=hashlib.sha256(inp.tobytes()).hexdigest()
        assert sig==meta["input_sha256"] and np.array_equal(inp,np.stack([np.stack(seed_inputs(seed)) for seed in SEEDS]))
        if input_sig is None:input_sig=sig
        assert sig==input_sig
        assert s.shape==(60,len(SEEDS),len(SUMMARY_FIELDS)) and w.shape==(60,len(SEEDS),3,len(WAVE_FIELDS)) and t.shape==(60,len(SEEDS),TICKS,len(TRACE_FIELDS))
        assert np.array_equal(w.sum(axis=2),s[:,:,:len(WAVE_FIELDS)])
        ix={k:i for i,k in enumerate(SUMMARY_FIELDS)};ti={k:i for i,k in enumerate(TRACE_FIELDS)}
        def get(k):return s[:,:,ix[k]]
        def ts(k):return t[:,:,:,ti[k]].sum(axis=2)
        assert np.all(get("decisions")==N)
        assert np.array_equal(get("departures"),get("returns")+get("deaths"))
        assert np.array_equal(get("harvest")+get("end_stock"),cap+get("renewal_input"))
        assert np.array_equal(get("net"),get("harvest")-get("travel"))
        assert np.array_equal(get("net"),get("returned_reserves")-get("departing_reserves"))
        assert np.all(t[:,:,-1,ti["outbound"]]==0)
        for k in ("departures","returns","deaths","empty","harvest","travel","sent_positive","sent_negative","accepted_positive","accepted_negative"):assert np.array_equal(get(k),ts(k))
        assert np.array_equal(get("departures"),ts("arrivals"))
        assert np.array_equal(get("renewal_input"),ts("renewal"))
        assert np.array_equal(get("end_stock"),t[:,:,-1,ti["stock"]])
        assert np.all((t[:,:,:,ti["stock"]]>=0)&(t[:,:,:,ti["stock"]]<=cap))
        assert np.all(np.diff(t[:,:,:,ti["latest_obs_tick"]],axis=2)>=0)
        manifest.append(dict(file=file.name,sha256=hashlib.sha256(file.read_bytes()).hexdigest(),bytes=file.stat().st_size,contexts=60,seeds=len(SEEDS),runs=60*len(SEEDS),input_sha256=sig))
        for j,(d,source,feedback,rule) in enumerate(meta["contexts"]):
            k=cap,renew,d,source,feedback,rule;assert k not in tables
            z=s[j];tables[k]=z
            key=dict(capacity=cap,renewal=renew,distance=d,source=source,feedback=feedback,rule=rule)
            out.append(dict(**key,**summary(z[:,:len(WAVE_FIELDS)]),**{field:float(z[:,ix[field]].mean()) for field in EXTRA_FIELDS}))
            for wi in range(3):waves.append(dict(**key,wave=wi+1,release_start=20*wi,release_end=20*wi+19,**summary(w[j,:,wi,:])))
            for tick in range(TICKS):times.append(dict(**key,tick=tick,**dict(zip(("regrown_this_tick" if k=="renewal" else k for k in TRACE_FIELDS),np.mean(t[j,:,tick,:],axis=0).tolist()))))
    assert len(tables)==240
    write("archive_manifest.csv",manifest);write("outcomes067.csv",out);write("waves067.csv",waves);write("timeseries067.csv.gz",times)
    ix={k:i for i,k in enumerate(SUMMARY_FIELDS)}
    ms={"death_pct_all":("deaths",100/N),"net_per_candidate":("net",1/N),"departures_per_120":("departures",1),"empty_pct_all":("empty",100/N)}
    def data(k,m):
        field,scale=ms[m];return tables[k][:,ix[field]]*scale
    pairs=[]
    def add(k,b,comparison):
        meta=dict(capacity=k[0],renewal=k[1],distance=k[2],source=k[3],feedback=k[4],rule=k[5],comparison=comparison,comparator_distance=b[2],comparator_source=b[3],comparator_feedback=b[4],comparator_rule=b[5])
        for m in ms:pairs.append((dict(**meta,metric=m),data(k,m)-data(b,m)))
    for cap,renew,d,feedback,rule in product(CAPS,RENEW,DIST,FEEDBACK,RULES):
        add((cap,renew,d,"reversed",feedback,rule),(cap,renew,d,"truth",feedback,rule),"reversed_minus_truth")
    for cap,renew,d,source,rule in product(CAPS,RENEW,DIST,SOURCES,RULES):
        for feedback in ("initial_only","positive_relay","all_slow","return_only"):
            add((cap,renew,d,source,"all_fast",rule),(cap,renew,d,source,feedback,rule),"all_fast_minus_"+feedback)
    for cap,renew,d,source,feedback in product(CAPS,RENEW,DIST,SOURCES,FEEDBACK):
        add((cap,renew,d,source,feedback,"aged"),(cap,renew,d,source,feedback,"timeless"),"aged_minus_timeless")
    for cap,renew,d,feedback,rule in product(CAPS,RENEW,(8,16),FEEDBACK,RULES):
        a=(cap,renew,d,"reversed",feedback,rule);b=(cap,renew,d,"truth",feedback,rule)
        c=(cap,renew,2,"reversed",feedback,rule);e=(cap,renew,2,"truth",feedback,rule)
        meta=dict(capacity=cap,renewal=renew,distance=d,source="reversed",feedback=feedback,rule=rule,comparison="distance_interaction_reversed_minus_truth_vs_D2",comparator_distance=2,comparator_source="truth",comparator_feedback=feedback,comparator_rule=rule)
        for m in ms:pairs.append((dict(**meta,metric=m),data(a,m)-data(b,m)-data(c,m)+data(e,m)))
    rng=np.random.default_rng(67001);draws=rng.integers(0,len(SEEDS),(2000,len(SEEDS)))
    weights=np.stack([np.bincount(row,minlength=len(SEEDS)) for row in draws])/len(SEEDS)
    values=np.stack([v for _,v in pairs]);resampled=values@weights.T
    lo,hi=np.quantile(resampled,[.025,.975],axis=1)
    boots=[dict(**meta,paired_mean=float(v.mean()),lower=float(lo[j]),upper=float(hi[j]),seeds=len(SEEDS),resamples=len(draws)) for j,(meta,v) in enumerate(pairs)]
    write("bootstrap067.csv",boots)
    print("61,440 matched run evaluations across 240 contexts; inputs, wave sums, trace conservation and accounting verified.")
    for r in out:
        if r["renewal"]==0 and r["capacity"]==240 and r["source"]=="reversed":
            print(r["distance"],r["feedback"],r["rule"],*[round(r[k],3) if r[k] is not None else None for k in ("departures_per_120","death_pct_all","empty_pct_all","net_per_candidate","initial_departures_per_120","feedback_departures_per_120","sent_positive","sent_negative")])
    print("Truthful high resource, non-renewing, timeless, D16:")
    for r in waves:
        if (r["capacity"],r["renewal"],r["distance"],r["source"],r["rule"])==(1600,0,16,"truth","timeless"):
            print(r["feedback"],r["wave"],*[round(r[k],3) if r[k] is not None else None for k in ("departures_per_120","death_pct_all","empty_pct_all","net_per_candidate","mean_report_age")])
if __name__=="__main__":main()
