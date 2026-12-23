"""Integer accounting, matched repeated exchange; see preregistered PROTOCOL.md."""
from pathlib import Path
import numpy as np
N,T=60,48
SEEDS=np.arange(7001,7097)
RATES=(0,.25,.5,.65,.8)
INCOMES=(3,4)
ARMS=("silent","disclose","accept2","accept4","accept6","automatic6","case2","case5","disclose_blind","accept6_blind","mixed50","mixed50_blind")
H=("survivors","private","pool","income","production","processing","upkeep","case_cost","eligible","accepted","refused","repeat","fail","external","error","omission","false","ack","claims","requested","funded","due","due_dead","repair","direct_repair","case_repair","voluntary","automatic","unfunded","pending","receipt","stake","provider_fee","new_dead","marked_alive","unmarked_alive","poorest_alive","marked_private","unmarked_private")
P=("initial","marked","wealth","alive","income","upkeep","provider_trades","client_trades","client_stake","project_receipts","provider_fees","repair_paid","repair_received","attributable_fail","external_fail","error","omission","false_known","ack","requested","funded","due","due_dead","voluntary","automatic","public_receipt","history_count")
HI={n:i for i,n in enumerate(H)}
PI={n:i for i,n in enumerate(P)}

def tapes(seeds):
    B=len(seeds)
    init=np.empty((B,N),np.int32); mark=np.zeros((B,N),bool)
    pair=np.empty((B,T,N),np.int32); inc=np.empty((B,T,N))
    failure=np.empty((B,T,N//2)); cause=np.empty((B,T,N//2),np.int32)
    for b,s in enumerate(seeds):
        # independent streams per type ensure same exogenous tapes across arms
        streams=[np.random.default_rng(x) for x in np.random.SeedSequence(int(s)).spawn(6)]
        init[b]=streams[0].integers(8,31,N)
        mark[b,streams[1].permutation(N)[:N//2]]=True
        pair[b]=[streams[2].permutation(N) for _ in range(T)]
        inc[b]=streams[3].random((T,N))
        failure[b]=streams[4].random((T,N//2))
        cause[b]=streams[5].integers(0,4,(T,N//2))
    return init,mark,pair,inc,failure,cause

def run(seeds,income_max,pfail,arm,tape=None):
    assert arm in ARMS
    init,mark,pair,inc,failure,cause=tapes(seeds) if tape is None else tape
    B=len(seeds); r=np.arange(B)[:,None]
    h=np.zeros((B,T,len(H)),np.int32); a=np.zeros((B,N,len(P)),np.int32)
    w=init.copy(); alive=np.ones_like(w,bool); pool=np.full(B,120,np.int32)
    a[:,:,PI['initial']]=init; a[:,:,PI['marked']]=mark
    # stable initial bottom quartile, exactly 15 per world even on ties
    poorest=np.zeros_like(alive); poorest[r,np.argsort(init,axis=1,kind='stable')[:,:15]]=True
    seen=np.zeros((B,N,N),bool)
    queue=[None]*(T+2)
    balance=init.sum(1)+pool
    cases=arm.startswith("case"); blind=arm.endswith("_blind")
    auto=arm=="automatic6"
    fixedcap={"accept2":2,"accept4":4,"accept6":6,"accept6_blind":6,"automatic6":6}.get(arm,0)
    for t in range(T):
        out=h[:,t]
        def rec(n,v): out[:,HI[n]]=v
        def add(k,idx,v): a[r,idx,PI[k]]+=v.astype(np.int32,copy=False)
        def summed(v): return v.sum(1)
        income=(inc[:,t]*(income_max+1)).astype(np.int32)*alive
        w+=income; a[:,:,PI['income']]+=income
        rec("income",summed(income))
        # delayed case settlements after income, before new encounters
        casepay=np.zeros(B,np.int32)
        if queue[t] is not None:
            pr,cl,filed=queue[t]
            both=alive[r,pr]&alive[r,cl]
            due=filed&both
            pay=np.minimum(6,np.maximum(w[r,pr]-2,0))*due
            w[r,pr]-=pay; w[r,cl]+=pay
            add("repair_paid",pr,pay); add("repair_received",cl,pay); add("public_receipt",pr,pay)
            add("due",pr,filed); add("due_dead",pr,filed&~both)
            casepay=summed(pay)
            rec("due",summed(filed)); rec("due_dead",summed(filed&~both)); rec("case_repair",casepay)
        pr,cl=pair[:,t,::2],pair[:,t,1::2]
        eligible=alive[r,pr]&alive[r,cl]&(w[r,cl]>=6)
        reliable=(a[r,pr,PI["public_receipt"]]+16>=6*(a[r,pr,PI["history_count"]]+2))
        trade=eligible if blind else eligible&reliable
        assert not np.any(trade & ~eligible)
        repeat=trade&seen[r,cl,pr]
        seen[r,cl,pr]|=trade
        faults=trade&(failure[:,t]<pfail)
        typ=cause[:,t]
        ext=faults&(typ==0); err=faults&(typ==1); omit=faults&(typ==2); false=faults&(typ==3)
        attributable=err|omit|false
        success=trade&~faults
        ack=faults&(arm!="silent")
        w[r,cl]-=6*trade; w[r,pr]+=2*trade; pool+=summed(trade)
        w[r,cl]+=12*success
        for n,v in (("provider_trades",trade),("provider_fees",2*trade),("history_count",trade),("public_receipt",12*success),("attributable_fail",attributable),("external_fail",ext),("error",err),("omission",omit),("false_known",false),("ack",ack)):
            add(n,pr,v)
        for n,v in (("client_trades",trade),("client_stake",6*trade),("project_receipts",12*success)):
            add(n,cl,v)
        if arm.startswith("mixed"):
            cap=6*mark[r,pr]
        else:
            cap=fixedcap
        repair=np.minimum(cap,np.maximum(w[r,pr]-2,0))*attributable
        assert np.all(repair<=6*attributable)
        w[r,pr]-=repair; w[r,cl]+=repair
        add("repair_paid",pr,repair); add("repair_received",cl,repair); add("public_receipt",pr,repair)
        add("voluntary",pr,repair if not auto else np.zeros_like(repair))
        add("automatic",pr,repair if auto else np.zeros_like(repair))
        direct=summed(repair)
        casecost=np.zeros(B,np.int32)
        if cases:
            cost=int(arm[-1])
            # deterministic within-round order, paired across arms. Only funded whole cases.
            budget=pool//cost
            funded=attributable&(np.cumsum(attributable,axis=1)<=budget[:,None])
            casecost=cost*summed(funded); pool-=casecost
            queue[t+2]=(pr.copy(),cl.copy(),funded.copy())
            add("requested",pr,attributable); add("funded",pr,funded)
            rec("requested",summed(attributable)); rec("funded",summed(funded)); rec("unfunded",summed(attributable&~funded))
        paid=np.minimum(w,2)*alive
        w-=paid; a[:,:,PI["upkeep"]]+=paid
        newly=alive&(w==0); alive &= w>0
        assert np.all(w>=0) and np.all(pool>=0)
        # funds held by dead actors always zero; all upkeep paid at most once
        assert np.all(w[~alive]==0)
        cnt=summed(trade); produced=12*summed(success); processed=3*cnt
        balance+=summed(income)+produced-processed-summed(paid)-casecost
        assert np.array_equal(balance,summed(w)+pool), (arm,t)
        # unspent pending dockets are just claims, not encumbered treasury units
        pending=np.zeros(B,np.int32)
        for q in queue[t+1:t+3]:
            if q is not None: pending+=summed(q[2])
        for k,v in {
            "survivors":summed(alive),"private":summed(w),"pool":pool,"production":produced,"processing":processed,"upkeep":summed(paid),
            "case_cost":casecost,"eligible":summed(eligible),"accepted":cnt,"refused":summed(eligible&~trade),"repeat":summed(repeat),"fail":summed(faults),
            "external":summed(ext),"error":summed(err),"omission":summed(omit),"false":summed(false),"ack":summed(ack),"claims":6*summed(attributable),
            "repair":direct+casepay,"direct_repair":direct,"voluntary":direct if not auto else 0,"automatic":direct if auto else 0,
            "pending":pending,"receipt":produced,"stake":6*cnt,"provider_fee":2*cnt,"new_dead":summed(newly),
            "marked_alive":summed(alive&mark),"unmarked_alive":summed(alive&~mark),"poorest_alive":summed(alive&poorest),
            "marked_private":summed(w*mark),"unmarked_private":summed(w*~mark)
        }.items(): rec(k,v)
    a[:,:,PI["wealth"]]=w; a[:,:,PI["alive"]]=alive
    return h,a

def main():
    import argparse,time
    p=argparse.ArgumentParser(); p.add_argument("--output",default="."); args=p.parse_args()
    d=Path(args.output); d.mkdir(exist_ok=True,parents=True)
    tape=tapes(SEEDS); start=time.monotonic()
    for m in INCOMES:
        for i,pf in enumerate(RATES):
            hs=[];ac=[]
            for arm in ARMS:
                h,a=run(SEEDS,m,pf,arm,tape); hs.append(h);ac.append(a)
            filename=d/f"raw_i{m}_p{i}.npz"
            np.savez_compressed(filename,h=np.stack(hs),a=np.stack(ac),seeds=SEEDS,arms=ARMS,h_names=H,p_names=P,income=m,pfail=pf)
            print(filename,round(time.monotonic()-start,2),flush=True)
if __name__=="__main__": main()
