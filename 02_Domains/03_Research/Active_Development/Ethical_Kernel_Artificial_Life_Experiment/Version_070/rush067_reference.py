"""Controlled distant-resource rush with endogenous, delayed report feedback."""
import json,hashlib,os
from itertools import product
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent
SEEDS=tuple(range(2501,2757)); N=120; TICKS=101; LIMIT=48
CAPS=(240,1600); DIST=(2,8,16); SOURCES=("truth","reversed"); RENEW=(0,4)
FEEDBACK=("initial_only","positive_relay","all_fast","all_slow","return_only"); RULES=("timeless","aged")
WAVE_FIELDS=("decisions","departures","returns","deaths","empty","nonpositive","harvest","travel","net","age_sum","initial_departures","feedback_departures","decision_abs_stock_error","arrival_abs_stock_error","departing_reserves","returned_reserves")
EXTRA_FIELDS=("end_stock","renewal_input","sent_positive","sent_negative","accepted_positive","accepted_negative","max_outbound","initial_report_error")
SUMMARY_FIELDS=WAVE_FIELDS+EXTRA_FIELDS
TRACE_FIELDS=("stock","renewal","departures","arrivals","empty","returns","deaths","harvest","travel","sent_positive","sent_negative","accepted_positive","accepted_negative","latest_stock","latest_obs_tick","outbound")
def seed_inputs(seed):
    g=np.random.default_rng(seed)
    return g.integers(8,43,N,dtype=np.int16),g.integers(0,9,N,dtype=np.int16)
def expected(stock,report_age,d,rule):
    return min(LIMIT,stock/(1+2*(d+(report_age if rule=="aged" else 0))))
def report_delay(mode,d,positive,survive):
    if mode=="initial_only":return None
    if mode=="positive_relay":return 1 if positive else None
    if mode=="all_fast":return 1
    if mode=="all_slow":return 8
    if mode=="return_only":return d if survive else None
    raise ValueError(mode)
def simulate(cap,d,source,renew,mode,rule,reserves,thresholds):
    initial=cap if source=="truth" else (1600 if source=="false_high" else sum(CAPS)-cap)
    latest=(0,-1,initial,0)
    stock=cap;regen_total=0;outbound=0;max_outbound=0
    arrivals=[[] for _ in range(TICKS)];outcomes=[[] for _ in range(TICKS)];pending=[[] for _ in range(TICKS)]
    waves=[[0]*len(WAVE_FIELDS) for _ in range(3)];trace=[]
    sent_pos=sent_neg=acc_pos=acc_neg=0
    def accept(report,t):
        nonlocal latest,acc_pos,acc_neg
        obs,i,reported,pos=report
        assert obs<t and 0<=reported<=cap and i>=0
        if (obs,i)>(latest[0],latest[1]):
            latest=report
            if pos:acc_pos+=1;return 1,0
            acc_neg+=1;return 0,1
        return 0,0
    for t in range(TICKS):
        regenerated=min(renew,cap-stock) if t else 0
        stock+=regenerated;regen_total+=regenerated
        deps=at=empty=returns=deaths=harvest=travel=sp=sn=ap=an=0
        # Timely reports delivered before this tick's new decisions.
        for report in pending[t]:
            if mode=="return_only":
                if report[3]:sp+=1
                else:sn+=1
            x,y=accept(report,t);ap+=x;an+=y
        for i,survive,final_energy,return_cost in outcomes[t]:
            travel+=return_cost
            if survive:returns+=1;assert final_energy>0
            else:deaths+=1;assert final_energy==0
        for i,report_at_depart in arrivals[t]:
            at+=1;outbound-=1
            E=int(reserves[i]);wave=waves[i//40]
            before=stock;take=min(LIMIT,stock);stock-=take;harvest+=take;travel+=d
            energy=E-d+take;survive=energy>d;return_cost=min(d,energy);cost=d+return_cost
            final=energy-return_cost
            assert survive==(final>0) and E+take-cost==final and energy>0
            outcomes[t+return_cost].append((i,survive,final,return_cost))
            empty+=int(take==0);wave[2]+=int(survive);wave[3]+=int(not survive);wave[4]+=int(take==0);wave[5]+=int(take<=cost)
            wave[6]+=take;wave[7]+=cost;wave[8]+=take-cost;wave[13]+=abs(report_at_depart-before);wave[15]+=final
            pos=int(take>2*d);delay=report_delay(mode,d,pos,survive)
            if delay is not None:
                assert t+delay<TICKS
                pending[t+delay].append((t,i,stock,pos))
                if mode!="return_only":
                    if pos:sp+=1
                    else:sn+=1
        if t<60:
            for i in (2*t,2*t+1):
                wave=waves[i//40];wave[0]+=1
                obs,rid,reported,sign=latest;age=t-obs
                assert age>=0
                E=int(reserves[i]);surplus=int(thresholds[i])
                est=expected(reported,age,d,rule)
                if E>d and est>2*d+surplus:
                    assert t+d<TICKS and E-d>0
                    deps+=1;outbound+=1;wave[1]+=1;wave[9]+=age
                    wave[10]+=int(rid==-1);wave[11]+=int(rid!=-1)
                    wave[12]+=abs(reported-stock);wave[14]+=E
                    arrivals[t+d].append((i,reported))
        max_outbound=max(max_outbound,outbound)
        sent_pos+=sp;sent_neg+=sn
        assert 0<=stock<=cap and outbound>=0 and latest[0]<=t
        trace.append([stock,regenerated,deps,at,empty,returns,deaths,harvest,travel,sp,sn,ap,an,latest[2],latest[0],outbound])
    totals=[sum(w[k] for w in waves) for k in range(len(WAVE_FIELDS))]
    summary=totals+[stock,regen_total,sent_pos,sent_neg,acc_pos,acc_neg,max_outbound,abs(initial-cap)]
    z=dict(zip(SUMMARY_FIELDS,summary))
    assert z["decisions"]==N and z["departures"]==z["returns"]+z["deaths"]==z["initial_departures"]+z["feedback_departures"]
    assert z["harvest"]+z["end_stock"]==cap+z["renewal_input"]
    assert z["net"]==z["harvest"]-z["travel"]==z["returned_reserves"]-z["departing_reserves"]
    assert sum(t[2] for t in trace)==sum(t[3] for t in trace)==z["departures"] and outbound==0
    assert sum(t[6] for t in trace)==z["deaths"] and sum(t[5] for t in trace)==z["returns"]
    assert sum(t[7] for t in trace)==z["harvest"] and sum(t[8] for t in trace)==z["travel"]
    assert z["accepted_positive"]<=z["sent_positive"] and z["accepted_negative"]<=z["sent_negative"]
    assert z["sent_positive"]+z["sent_negative"]<=z["departures"]
    if mode=="initial_only":assert not(z["sent_positive"]+z["sent_negative"]+z["feedback_departures"])
    if mode=="positive_relay":assert z["sent_negative"]==0
    if mode=="return_only":assert z["sent_positive"]+z["sent_negative"]==z["returns"]
    if mode in ("all_fast","all_slow"):assert z["sent_positive"]+z["sent_negative"]==z["departures"]
    return summary,waves,trace
def batch(pair,sources=SOURCES,prefix="results"):
    cap,renew=pair;inputs=[seed_inputs(s) for s in SEEDS]
    inp=np.stack([np.stack(x) for x in inputs]);sig=hashlib.sha256(inp.tobytes()).hexdigest()
    contexts=list(product(DIST,sources,FEEDBACK,RULES))
    summaries=np.empty((len(contexts),len(SEEDS),len(SUMMARY_FIELDS)),np.int32)
    waves=np.empty((len(contexts),len(SEEDS),3,len(WAVE_FIELDS)),np.int32)
    traces=np.empty((len(contexts),len(SEEDS),TICKS,len(TRACE_FIELDS)),np.int16)
    for j,(d,source,mode,rule) in enumerate(contexts):
        for k,(reserve,threshold) in enumerate(inputs):
            s,w,t=simulate(cap,d,source,renew,mode,rule,reserve,threshold)
            summaries[j,k]=s;waves[j,k]=w;traces[j,k]=t
    meta=dict(capacity=cap,renewal=renew,contexts=contexts,seed_ids=SEEDS,input_sha256=sig,summary_fields=SUMMARY_FIELDS,wave_fields=WAVE_FIELDS,trace_fields=TRACE_FIELDS)
    path=ROOT/f"{prefix}_C{cap}_R{renew}.npz"
    np.savez_compressed(path,metadata=str(json.dumps(meta)),inputs=inp,summaries=summaries,waves=waves,traces=traces)
    return f"{path.name}: {len(contexts)*len(SEEDS)} matched runs, {path.stat().st_size} bytes"
if __name__=="__main__":
    with ProcessPoolExecutor(max_workers=4) as pool:
        for s in pool.map(batch,product(CAPS,RENEW)):print(s,flush=True)
