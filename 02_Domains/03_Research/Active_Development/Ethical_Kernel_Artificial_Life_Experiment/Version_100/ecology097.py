"""V097: non-tactical welfare loss, consent-based mediation, priced pre-trip coordination."""
import numpy as np
T=64;N=64;R=4;HOME=np.arange(N)//16;SEEDS=np.arange(7801,7849)
RISK=np.array([.1,.4,.85]);TOL=np.array([.2,.5,.9]);BITS=1<<np.arange(8);POPCOUNT=np.array([i.bit_count() for i in range(256)],np.int8)
ENVS=((16,'scarce'),(16,'abundant'),(4,'scarce'))
DESIGNS=[('overlap',0.,0,0),('separation',0.,0,0)]+[(f'med{M}',0.,0,M) for M in (1,2,8)]+[(f'reg{int(R*100)}',R,K,0) for R in (.25,.5,.75,1.) for K in (0,1)]+[('mixed50',.5,1,2)]
SCEN=((0.,0),(.1,0),(.3,0),(.6,0),(.3,1))
CELLS=[('none',0.,0,0,0.,0)]+[(*x,H,G) for x in DESIGNS for H,G in SCEN]
def tape(seed):
    r=np.random.default_rng(int(seed))
    initial=r.integers(6,15,N,dtype=np.int16);priority=np.argsort(r.random((T,N)),axis=1)
    flag=r.random(T//4);common=r.choice(3,T//4,p=[.50,.15,.35]);regional=r.choice(3,(T//4,R),p=[.50,.15,.35])
    borderstate=r.choice(3,(T//4,R),p=[.35,.40,.25]);physicalrank=np.argsort(r.random((T//4,R,8)),axis=2)
    refresh=r.random((T,N))<.10;refresh[0]=True
    tol=r.integers(0,3,(T,N));alone=r.random((T,N))<.10;travel=r.random((T,N))<.75
    for t in range(1,T):
        for x in (tol,alone,travel):x[t]=np.where(refresh[t],x[t],x[t-1])
    draw=r.random((T,N));private=r.integers(0,3,(T,N),dtype=np.int16)
    slotrank=np.argsort(r.random((T,R,2,8)),axis=-1).astype(np.uint8);winner=r.integers(0,2,(T,R,8),dtype=np.uint8)
    recognition=r.random((T,R));accept=r.random((T,N))<.90;case_rank=np.argsort(r.random((T,R,8)),axis=-1);incident=r.random((T,R,8))
    return dict(initial=initial,priority=priority,flag=flag,common=common,regional=regional,borderstate=borderstate,physicalrank=physicalrank,tol=tol,alone=alone,travel=travel,draw=draw,private=private,slotrank=slotrank,winner=winner,recognition=recognition,accept=accept,case_rank=case_rank,incident=incident)
def stacked():
    ts=[tape(s) for s in SEEDS]
    return {k:np.stack([q[k] for q in ts]) for k in ts[0]}
def conditions(d,D,B):
    n=T//D
    p=RISK[np.repeat(np.where(d['flag'][:,:n,None]<.5,d['common'][:,:n,None],d['regional'][:,:n]),D,axis=1)]
    K=np.array([2,4,6] if B=='scarce' else [4,6,8])[d['borderstate'][:,:n]]
    mask=((1<<d['physicalrank'][:,:n])*(np.arange(8)<K[:,:,:,None])).sum(axis=-1).astype(np.uint16)
    return p,np.repeat(mask,D,axis=1)
def filename(D,B):return f'raw_d{D}_{B}.npz'
def run(D,B):
    d=stacked();ns=len(SEEDS);nc=len(CELLS);W=ns*nc;wi=np.arange(W);idx=np.tile(np.arange(ns),nc)
    p0,actual0=conditions(d,D,B)
    mode=np.repeat([c[0] for c in CELLS],ns);rec=np.repeat([c[1] for c in CELLS],ns);K=np.repeat([c[2] for c in CELLS],ns)
    M=np.repeat([c[3] for c in CELLS],ns);H=np.repeat([c[4] for c in CELLS],ns);G=np.repeat([c[5] for c in CELLS],ns)
    separate=mode=='separation'
    wealth=d['initial'][idx].copy();stock=np.empty((T+1,W,N),np.uint16);stock[0]=wealth
    timer=np.zeros((W,N),np.int8);kind=np.zeros_like(timer)
    acts=np.zeros((T,W,N),np.uint8);effects=np.zeros_like(acts)
    for t in range(T):
        p=p0[idx,t];actual=actual0[idx,t];registered=d['recognition'][idx,t]<rec[:,None]
        pr=d['priority'][idx,t];hp=HOME[pr]
        live=wealth>0;rest=live&(timer>0);able=live&~rest;act=np.where(rest,kind,0).astype(np.uint8)
        gp=p[:,HOME];compat=able&~d['alone'][idx,t]&(gp<=TOL[d['tol'][idx,t]])&(5*(1-gp)>=1)
        rank=compat[wi[:,None],pr]
        for h in range(4):
            good=rank&(hp==h);win=good&(np.cumsum(good,axis=1)<=10)
            act[wi[:,None],pr]=np.where(win,2,act[wi[:,None],pr])
        claims=np.zeros((W,4,2),np.uint16);people=np.full((W,4,8,2),-1,np.int16)
        for i in range(N):
            a=pr[:,i];h=HOME[a];left=(h-1)%4;right=h
            eligible=able[wi,a]&(act[wi,a]==0)&~d['alone'][idx,t,a]&d['travel'][idx,t,a]&(mode!='none')
            if not eligible.any():continue
            masks=[]
            for e,side in ((left,1),(right,0)):
                occupied=np.where(registered[wi,e],claims[wi,e,0]|claims[wi,e,1],claims[wi,e,side])
                owned=15 if side==0 else 240;allowed=np.where(separate,owned,255)
                afford=wealth[wi,a]>1+K*registered[wi,e]
                masks.append(np.where(afford,actual[wi,e]&(255^occupied)&allowed,0).astype(np.uint16))
            ml,mr=masks;cl,cr=POPCOUNT[ml],POPCOUNT[mr];sel=(cl>cr)|((cl==cr)&(left<right))
            edge=np.where(sel,left,right);side=sel.astype(np.int8);mask=np.where(sel,ml,mr)
            send=eligible&(mask!=0)
            ranks=d['slotrank'][idx,t,edge,side];hit=(mask[:,None]&(1<<ranks))!=0;s=ranks[wi,np.argmax(hit,axis=1)]
            code=3+8*edge+s;act[wi,a]=np.where(send,code,act[wi,a])
            claims[wi,edge,side]|=np.where(send,1<<s,0).astype(np.uint16)
            people[wi,edge,s,side]=np.where(send,a,people[wi,edge,s,side])
        act=np.where(able&(act==0),1,act).astype(np.uint8)
        duplicate=(people>=0).all(axis=-1)
        # Mediation eligibility and incident are evaluated at the duplicate-place level.
        i0=np.maximum(people[:,:,:,0],0);i1=np.maximum(people[:,:,:,1],0)
        auth0=d['accept'][idx[:,None,None],t,i0];auth1=d['accept'][idx[:,None,None],t,i1]
        w0=wealth[wi[:,None,None],i0];w1=wealth[wi[:,None,None],i1]
        medeligible=duplicate&auth0&auth1&(w0>2)&(w1>2)
        rank=d['case_rank'][idx,t];rankeligible=np.take_along_axis(medeligible,rank,axis=-1)
        chosen=rankeligible&(np.cumsum(rankeligible,axis=-1)<=M[:,None,None])
        mediated=np.zeros_like(duplicate);np.put_along_axis(mediated,rank,chosen,axis=-1)
        low=((w0-1<=3).astype(np.int8)+(w1-1<=3).astype(np.int8))
        hazard=np.minimum(1,H[:,None,None]*(1+G[:,None,None]*low))
        harm=duplicate&~mediated&(d['incident'][idx,t]<hazard)
        visitor=(act>=3)&(act<=34);code=np.clip(act.astype(int)-3,0,31);edge=code//8;s=code%8;side=(HOME!=edge).astype(np.int8)
        dup=visitor&duplicate[wi[:,None],edge,s];med=visitor&mediated[wi[:,None],edge,s];hit=visitor&harm[wi[:,None],edge,s]
        assert not np.any(dup&registered[wi[:,None],edge])
        wins=visitor&(~dup|(d['winner'][idx[:,None],t,edge,s]==side))
        fee=visitor&registered[wi[:,None],edge]&(K[:,None]>0)
        gross=5*((act==2)&(d['draw'][idx,t]>=gp))+5*(wins&(d['draw'][idx,t]>=.1))+(act==1)*d['private'][idx,t]
        pre=wealth+gross-visitor-fee-med
        assert np.all(pre>=0)
        care=np.minimum(pre,2*hit);pre-=care
        wealth=np.maximum(pre-2*live,0).astype(np.int16)
        timer=np.maximum(timer-1,0);timer=np.where(med,1,np.where(hit,2,timer));timer=np.where(wealth>0,timer,0).astype(np.int8)
        kind=np.where(med,35,np.where(hit,36,kind));kind=np.where(timer>0,kind,0).astype(np.int8)
        effects[t]=(fee+2*med+4*hit+8*dup+16*wins+32*care).astype(np.uint8)
        stock[t+1]=wealth;acts[t]=act
        assert np.array_equal(act>0,live)
    np.savez_compressed(filename(D,B),actions=acts.reshape(T,nc,ns,N),stocks=stock.reshape(T+1,nc,ns,N),effects=effects.reshape(T,nc,ns,N),cells=np.array(CELLS),seeds=SEEDS,D=D,B=B)
    print(filename(D,B),W,'trajectories',flush=True)
if __name__=='__main__':
    for D,B in ENVS:run(D,B)
