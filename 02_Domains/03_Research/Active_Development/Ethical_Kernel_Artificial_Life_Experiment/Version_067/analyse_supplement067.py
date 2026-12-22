"""Separate paired analysis of prespecified V067-S1 no-success correction control."""
from analyse067 import *
def main():
    manifest=[];out=[];waves=[];times=[];tables={};sig0=None
    caps=(0,12);sources=("truth","false_high")
    ix={k:i for i,k in enumerate(SUMMARY_FIELDS)};ti={k:i for i,k in enumerate(TRACE_FIELDS)}
    for cap in caps:
        file=ROOT/f"supplement_C{cap}_R0.npz"
        with np.load(file,allow_pickle=False) as b:
            meta=json.loads(str(b["metadata"]));inp=b["inputs"];s=b["summaries"];w=b["waves"];t=b["traces"]
        sig=hashlib.sha256(inp.tobytes()).hexdigest()
        assert sig==meta["input_sha256"] and np.array_equal(inp,np.stack([np.stack(seed_inputs(seed)) for seed in SEEDS]))
        if sig0 is None:sig0=sig
        assert sig==sig0 and sig==next(csv.DictReader(open(ROOT/"archive_manifest.csv")))["input_sha256"]
        assert tuple(meta["seed_ids"])==SEEDS and meta["contexts"]==[list(x) for x in product(DIST,sources,FEEDBACK,RULES)]
        assert meta["capacity"]==cap and meta["renewal"]==0 and meta["summary_fields"]==list(SUMMARY_FIELDS) and meta["wave_fields"]==list(WAVE_FIELDS) and meta["trace_fields"]==list(TRACE_FIELDS)
        assert s.shape==(60,len(SEEDS),len(SUMMARY_FIELDS)) and w.shape==(60,len(SEEDS),3,len(WAVE_FIELDS)) and t.shape==(60,len(SEEDS),TICKS,len(TRACE_FIELDS))
        assert np.array_equal(w.sum(axis=2),s[:,:,:len(WAVE_FIELDS)])
        def get(k):return s[:,:,ix[k]]
        def ts(k):return t[:,:,:,ti[k]].sum(axis=2)
        assert np.all(get("decisions")==N)
        assert np.array_equal(get("departures"),get("returns")+get("deaths"))
        assert np.array_equal(get("harvest")+get("end_stock"),cap+get("renewal_input"))
        assert np.array_equal(get("net"),get("harvest")-get("travel"))
        assert np.array_equal(get("net"),get("returned_reserves")-get("departing_reserves"))
        assert np.all(t[:,:,-1,ti["outbound"]]==0) and np.all(get("renewal_input")==0)
        for k in ("departures","returns","deaths","empty","harvest","travel","sent_positive","sent_negative","accepted_positive","accepted_negative"):assert np.array_equal(get(k),ts(k))
        assert np.array_equal(get("departures"),ts("arrivals")) and np.array_equal(get("end_stock"),t[:,:,-1,ti["stock"]])
        assert np.all((t[:,:,:,ti["stock"]]>=0)&(t[:,:,:,ti["stock"]]<=cap))
        assert np.all(np.diff(t[:,:,:,ti["latest_obs_tick"]],axis=2)>=0)
        manifest.append(dict(file=file.name,sha256=hashlib.sha256(file.read_bytes()).hexdigest(),bytes=file.stat().st_size,contexts=60,seeds=len(SEEDS),runs=60*len(SEEDS),input_sha256=sig))
        for j,(d,source,feedback,rule) in enumerate(meta["contexts"]):
            k=cap,d,source,feedback,rule;assert k not in tables;z=s[j];tables[k]=z
            key=dict(capacity=cap,renewal=0,distance=d,source=source,feedback=feedback,rule=rule)
            if source=="truth":assert not z[:,ix["departures"]].any()
            if cap<=12 and d>=8:assert not z[:,ix["sent_positive"]].any()
            out.append(dict(**key,**summary(z[:,:len(WAVE_FIELDS)]),**{field:float(z[:,ix[field]].mean()) for field in EXTRA_FIELDS}))
            for wi in range(3):waves.append(dict(**key,wave=wi+1,release_start=20*wi,release_end=20*wi+19,**summary(w[j,:,wi,:])))
            for tick in range(TICKS):times.append(dict(**key,tick=tick,**dict(zip(("regrown_this_tick" if k=="renewal" else k for k in TRACE_FIELDS),np.mean(t[j,:,tick,:],axis=0).tolist()))))
    assert len(tables)==120
    for name,rows in (("archive_manifest.csv",manifest),("outcomes067.csv",out),("waves067.csv",waves),("timeseries067.csv.gz",times)):write("supplement_"+name,rows)
    ms={"death_pct_all":("deaths",100/N),"net_per_candidate":("net",1/N),"departures_per_120":("departures",1),"empty_pct_all":("empty",100/N)}
    pairs=[]
    def add(k,b,comparison):
        meta=dict(capacity=k[0],distance=k[1],source=k[2],feedback=k[3],rule=k[4],comparison=comparison,comparator_source=b[2],comparator_feedback=b[3],comparator_rule=b[4])
        for m,(field,scale) in ms.items():pairs.append((dict(**meta,metric=m),(tables[k][:,ix[field]]-tables[b][:,ix[field]])*scale))
    for cap,d,mode,rule in product(caps,DIST,FEEDBACK,RULES):add((cap,d,"false_high",mode,rule),(cap,d,"truth",mode,rule),"false_high_minus_truth")
    for cap,d,source,rule in product(caps,DIST,sources,RULES):
        for f in ("initial_only","positive_relay","all_slow","return_only"):add((cap,d,source,"all_fast",rule),(cap,d,source,f,rule),"all_fast_minus_"+f)
    for cap,d,source,mode in product(caps,DIST,sources,FEEDBACK):add((cap,d,source,mode,"aged"),(cap,d,source,mode,"timeless"),"aged_minus_timeless")
    rng=np.random.default_rng(67002);draws=rng.integers(0,len(SEEDS),(2000,len(SEEDS)));weights=np.stack([np.bincount(row,minlength=len(SEEDS)) for row in draws])/len(SEEDS)
    values=np.stack([v for _,v in pairs]);resampled=values@weights.T;lo,hi=np.quantile(resampled,[.025,.975],axis=1)
    write("supplement_bootstrap067.csv",[dict(**meta,paired_mean=float(v.mean()),lower=float(lo[j]),upper=float(hi[j]),seeds=len(SEEDS),resamples=len(draws)) for j,(meta,v) in enumerate(pairs)])
    print("30,720 supplemental paired runs across 120 contexts; exact match to main input signatures, wave and trace checks passed.")
    for r in out:
        if r["capacity"]==0 and r["source"]=="false_high" and r["rule"]=="timeless":
            print(r["distance"],r["feedback"],*[round(r[k],3) if r[k] is not None else None for k in ("departures_per_120","death_pct_all","net_per_candidate","sent_positive","sent_negative")])
if __name__=="__main__":main()
