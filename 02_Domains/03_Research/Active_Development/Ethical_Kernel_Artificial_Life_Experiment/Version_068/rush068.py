"""Shared scout verification and voluntary commitment accounting experiment."""
from rush067_reference import N,LIMIT,seed_inputs,expected,WAVE_FIELDS,EXTRA_FIELDS as OLD_EXTRA,SUMMARY_FIELDS as OLD_SUMMARY,TRACE_FIELDS as OLD_TRACE
import json,hashlib
from itertools import product
from concurrent.futures import ProcessPoolExecutor
from bisect import bisect_right
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parent
BRIDGE=tuple(range(2501,2629)); FRESH=tuple(range(2801,2929)); SEEDS=BRIDGE+FRESH
TICKS=120; CAPS=(0,240,1600); DIST=(2,8,16); SOURCES=("truth","mismatch"); LOSS=(0,8); FLAGS=(False,True); RULES=("timeless","aged")
NEW_FIELDS=("external_loss","scout_observed_stock","scout_observed_tick","scout_delivery_tick","scout_return_tick","wait_total","ledger_blocked","max_claim_units","scout_based_departures")
SUMMARY_FIELDS=OLD_SUMMARY+NEW_FIELDS
TRACE_FIELDS=OLD_TRACE+("external_loss","ledger_blocked","claim_units","scout_observed","scout_delivered","scout_returned","decisions")
def initial_report(cap,source):return cap if source=="truth" else (240 if cap==1600 else 1600)
def claim_stock(reported,commits,observed,reporter):
    units=LIMIT*(len(commits)-bisect_right(commits,(observed,reporter)))
    return max(0,reported-units),units
def simulate(cap,d,source,external,scout,ledger,rule,reserves,thresholds):
    initial=initial_report(cap,source);latest=(0,-1,initial,0);stock=cap;loss_total=0
    delay=d+1 if scout else 0
    scout_obs=-1;outbound=max_outbound=0;commits=[];max_claims=blocked_total=scout_dep=0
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
        gone=min(external,stock) if t else 0;stock-=gone;loss_total+=gone
        deps=at=empty=returns=deaths=harvest=travel=sp=sn=ap=an=blocked=decisions=seen=received=returned=0
        # Scout is a distinct direct observation, not a journey outcome.
        if scout and t==d:
            assert outbound==0;scout_obs=stock;seen=1
        if scout and t==delay:
            assert scout_obs>=0 and latest[1]==-1
            latest=(d,-2,scout_obs,0);received=1
        if scout and t==2*d:returned=1
        for report in pending[t]:
            x,y=accept(report,t);ap+=x;an+=y
        for i,survive,final_energy,return_cost in outcomes[t]:
            travel+=return_cost
            if survive:returns+=1;assert final_energy>0
            else:deaths+=1;assert final_energy==0
        for i,report_at_depart in arrivals[t]:
            at+=1;outbound-=1
            E=int(reserves[i]);wave=waves[i//40];before=stock;take=min(LIMIT,stock);stock-=take;harvest+=take;travel+=d
            energy=E-d+take;survive=energy>d;return_cost=min(d,energy);cost=d+return_cost;final=energy-return_cost
            assert survive==(final>0) and E+take-cost==final and energy>0
            outcomes[t+return_cost].append((i,survive,final,return_cost))
            empty+=int(take==0);wave[2]+=int(survive);wave[3]+=int(not survive);wave[4]+=int(take==0);wave[5]+=int(take<=cost)
            wave[6]+=take;wave[7]+=cost;wave[8]+=take-cost;wave[13]+=abs(report_at_depart-before);wave[15]+=final
            pos=int(take>2*d);pending[t+1].append((t,i,stock,pos))
            if pos:sp+=1
            else:sn+=1
        if delay<=t<delay+60:
            for i in (2*(t-delay),2*(t-delay)+1):
                wave=waves[i//40];wave[0]+=1;decisions+=1
                obs,rid,reported,sign=latest;age=t-obs
                assert age>=0 and (not scout or rid!=-1)
                E=int(reserves[i]);surplus=int(thresholds[i]);est=expected(reported,age,d,rule)
                if ledger:
                    available,units=claim_stock(reported,commits,obs,rid)
                    if E>d and est>2*d+surplus and min(est,available)<=2*d+surplus:blocked+=1
                    est=min(est,available)
                if E>d and est>2*d+surplus:
                    deps+=1;outbound+=1;wave[1]+=1;wave[9]+=age
                    wave[10]+=int(rid==-1);wave[11]+=int(rid!=-1)
                    wave[12]+=abs(reported-stock);wave[14]+=E;scout_dep+=int(rid==-2)
                    arrivals[t+d].append((i,reported))
                    if ledger:
                        assert (t+d,i)>(obs,rid)
                        commits.append((t+d,i))
                        remaining,units=claim_stock(reported,commits,obs,rid)
                        # A final claim can reserve up to 48 even if the remainder
                        # is lower; the next actor sees zero unclaimed stock.
                        max_claims=max(max_claims,units)
        units=claim_stock(latest[2],commits,latest[0],latest[1])[1] if ledger else 0
        max_outbound=max(max_outbound,outbound);blocked_total+=blocked
        sent_pos+=sp;sent_neg+=sn
        assert 0<=stock<=cap and outbound>=0 and latest[0]<=t
        trace.append([stock,0,deps,at,empty,returns,deaths,harvest,travel,sp,sn,ap,an,latest[2],latest[0],outbound,gone,blocked,units,seen,received,returned,decisions])
    totals=[sum(w[k] for w in waves) for k in range(len(WAVE_FIELDS))]
    summary=totals+[stock,0,sent_pos,sent_neg,acc_pos,acc_neg,max_outbound,abs(initial-cap),loss_total,scout_obs,d if scout else -1,delay if scout else -1,2*d if scout else -1,N*delay,blocked_total,max_claims,scout_dep]
    z=dict(zip(SUMMARY_FIELDS,summary))
    assert z["decisions"]==N and z["departures"]==z["returns"]+z["deaths"]==z["initial_departures"]+z["feedback_departures"]
    assert z["harvest"]+z["end_stock"]+z["external_loss"]==cap
    assert z["net"]==z["harvest"]-z["travel"]==z["returned_reserves"]-z["departing_reserves"]
    assert sum(t[2] for t in trace)==sum(t[3] for t in trace)==z["departures"] and outbound==0
    assert sum(t[6] for t in trace)==z["deaths"] and sum(t[5] for t in trace)==z["returns"]
    assert sum(t[7] for t in trace)==z["harvest"] and sum(t[8] for t in trace)==z["travel"]
    assert z["sent_positive"]+z["sent_negative"]==z["departures"]
    assert z["accepted_positive"]<=z["sent_positive"] and z["accepted_negative"]<=z["sent_negative"]
    assert z["scout_based_departures"]<=z["feedback_departures"] and sum(t[22] for t in trace)==N
    if scout:assert z["initial_departures"]==0 and scout_obs>=0 and sum(t[19] for t in trace)==sum(t[20] for t in trace)==sum(t[21] for t in trace)==1
    else:assert scout_obs==-1 and z["wait_total"]==0 and z["scout_based_departures"]==0
    if ledger:assert len(commits)==z["departures"] and commits==sorted(commits)
    else:assert z["ledger_blocked"]==z["max_claim_units"]==0
    return summary,waves,trace
def batch(pair):
    cap,external=pair;inputs=[seed_inputs(s) for s in SEEDS]
    inp=np.stack([np.stack(x) for x in inputs]);sig=hashlib.sha256(inp.tobytes()).hexdigest()
    contexts=list(product(DIST,SOURCES,FLAGS,FLAGS,RULES))
    summaries=np.empty((len(contexts),len(SEEDS),len(SUMMARY_FIELDS)),np.int32)
    waves=np.empty((len(contexts),len(SEEDS),3,len(WAVE_FIELDS)),np.int32)
    traces=np.empty((len(contexts),len(SEEDS),TICKS,len(TRACE_FIELDS)),np.int16)
    for j,(d,source,scout,ledger,rule) in enumerate(contexts):
        for k,(reserve,threshold) in enumerate(inputs):
            s,w,t=simulate(cap,d,source,external,scout,ledger,rule,reserve,threshold)
            summaries[j,k]=s;waves[j,k]=w;traces[j,k]=t
    meta=dict(capacity=cap,external_loss_rate=external,contexts=contexts,seed_ids=SEEDS,input_sha256=sig,summary_fields=SUMMARY_FIELDS,wave_fields=WAVE_FIELDS,trace_fields=TRACE_FIELDS)
    path=ROOT/f"results_C{cap}_L{external}.npz"
    np.savez_compressed(path,metadata=str(json.dumps(meta)),inputs=inp,summaries=summaries,waves=waves,traces=traces)
    return f"{path.name}: {len(contexts)*len(SEEDS)} matched runs, {path.stat().st_size} bytes"
if __name__=="__main__":
    with ProcessPoolExecutor(max_workers=6) as pool:
        for s in pool.map(batch,product(CAPS,LOSS)):print(s,flush=True)
