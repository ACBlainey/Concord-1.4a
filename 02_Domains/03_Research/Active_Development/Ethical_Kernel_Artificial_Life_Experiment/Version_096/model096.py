"""V096 peaceful shared-boundary reservation model."""
import numpy as np
T=64;N=64;R=4;HOME=np.arange(N)//16;SEEDS=np.arange(7701,7749)
RISK=np.array([.1,.4,.85]);TOL=np.array([.2,.5,.9]);BITS=1<<np.arange(8)
POPCOUNT=np.array([i.bit_count() for i in range(256)],dtype=np.int8)
ENVS=[(D,B) for D in (4,16) for B in ('scarce','abundant')]
MODES=('separation','overlap','consent25','consent50','consent100','pooled')
PROFILES=((0,0.),(2,0.),(6,0.),(0,.15),(0,.30))
CELLS=[('none',0,0.,0)]+[(m,L,E,J) for m in MODES for L,E in PROFILES for J in (1,2)]
def tape(seed):
    r=np.random.default_rng(int(seed))
    initial=r.integers(6,15,N,dtype=np.int16)
    priority=np.argsort(r.random((T,N)),axis=1)
    flag=r.random(T//4);common=r.choice(3,T//4,p=[.50,.15,.35]);regional=r.choice(3,(T//4,R),p=[.50,.15,.35])
    borderstate=r.choice(3,(T//4,R),p=[.35,.40,.25]);physicalrank=np.argsort(r.random((T//4,R,8)),axis=2)
    refresh=r.random((T,N))<.10;refresh[0]=True
    tol=r.integers(0,3,(T,N));alone=r.random((T,N))<.10;travel=r.random((T,N))<.75
    for t in range(1,T):
        for x in (tol,alone,travel):x[t]=np.where(refresh[t],x[t],x[t-1])
    draw=r.random((T,N));private=r.integers(0,3,(T,N),dtype=np.int16)
    flips=r.random((T,R,8));consent=r.random((T,R,8));slotrank=np.argsort(r.random((T,R,2,8)),axis=-1).astype(np.uint8);winner=r.integers(0,2,(T,R,8),dtype=np.uint8)
    return dict(initial=initial,priority=priority,flag=flag,common=common,regional=regional,borderstate=borderstate,physicalrank=physicalrank,tol=tol,alone=alone,travel=travel,draw=draw,private=private,flips=flips,consent=consent,slotrank=slotrank,winner=winner)
def stacked():
    ts=[tape(s) for s in SEEDS]
    return {k:np.stack([d[k] for d in ts]) for k in ts[0]}
def conditions(d,D,B):
    blocks=T//D
    p=RISK[np.repeat(np.where(d['flag'][:,:blocks,None]<.5,d['common'][:,:blocks,None],d['regional'][:,:blocks]),D,axis=1)]
    K=np.array([2,4,6] if B=='scarce' else [4,6,8])[d['borderstate'][:,:blocks]]
    rank=d['physicalrank'][:,:blocks]
    mask=((1<<rank)*(np.arange(8)<K[:,:,:,None])).sum(axis=-1).astype(np.uint16)
    return p,np.repeat(mask,D,axis=1)
def filename(D,B):return f'raw_d{D}_{B}.npz'
def run(D,B):
    d=stacked();ns=len(SEEDS);nc=len(CELLS);W=ns*nc;wi=np.arange(W)
    p0,actual0=conditions(d,D,B)
    idx=np.tile(np.arange(ns),nc)
    mode=np.repeat([c[0] for c in CELLS],ns);L=np.repeat([c[1] for c in CELLS],ns)
    E=np.repeat([c[2] for c in CELLS],ns);J=np.repeat([c[3] for c in CELLS],ns)
    q=np.repeat([{'consent25':.25,'consent50':.5,'consent100':1.}.get(c[0],0.) for c in CELLS],ns)
    overlap=mode=='overlap';pooled=mode=='pooled';consenting=q>0
    wealth=d['initial'][idx].copy();stock=np.empty((T+1,W,N),np.uint16);stock[0]=wealth;acts=np.zeros((T,W,N),np.uint8)
    for t in range(T):
        p=p0[idx,t];actual=actual0[idx,t]
        report=actual0[idx,np.maximum(0,t-L)]^((d['flips'][idx,t]<E[:,None,None])*BITS).sum(axis=-1).astype(np.uint16)
        release=((d['consent'][idx,t]<q[:,None,None])*BITS).sum(axis=-1).astype(np.uint16)
        pr=d['priority'][idx,t];hp=HOME[pr]
        live=wealth>0;act=np.zeros((W,N),np.uint8)
        gp=p[:,HOME];compatible=live&~d['alone'][idx,t]&(gp<=TOL[d['tol'][idx,t]])&(5*(1-gp)>=1)
        rank=compatible[wi[:,None],pr]
        for h in range(4):
            good=rank&(hp==h);win=good&(np.cumsum(good,axis=1)<=10)
            act[wi[:,None],pr]=np.where(win,2,act[wi[:,None],pr])
        claims=np.zeros((W,4,2),np.uint16)
        # Each batch iterates matched participant order, first owner or no-entitlement phase, then consensual release.
        for phase in (0,1):
            for i in range(N):
                a=pr[:,i];h=HOME[a];left=(h-1)%4;right=h
                eligible=live[wi,a]&(act[wi,a]==0)&~d['alone'][idx,t,a]&d['travel'][idx,t,a]&(wealth[wi,a]>J)&(mode!='none')
                if phase:eligible&=consenting
                if not eligible.any():continue
                masks=[]
                for e,side in ((left,1),(right,0)):
                    union=claims[wi,e,0]|claims[wi,e,1]
                    occupied=np.where(overlap,claims[wi,e,side],union)
                    owned=15 if side==0 else 240
                    allowed=np.where(overlap|pooled,255,owned) if phase==0 else (255^owned)&release[wi,e]
                    masks.append(report[wi,e]&(255^occupied)&allowed)
                ml,mr=masks;cl,cr=POPCOUNT[ml],POPCOUNT[mr]
                selectleft=(cl>cr)|((cl==cr)&(left<right))
                edge=np.where(selectleft,left,right);side=selectleft.astype(np.int8);mask=np.where(selectleft,ml,mr)
                send=eligible&(mask!=0)
                ranks=d['slotrank'][idx,t,edge,side]
                hit=(mask[:,None]&(1<<ranks))!=0
                s=ranks[wi,np.argmax(hit,axis=1)]
                code=3+8*edge+s
                act[wi,a]=np.where(send,code,act[wi,a])
                claims[wi,edge,side]|=np.where(send,1<<s,0).astype(np.uint16)
        act=np.where(live&(act==0),1,act).astype(np.uint8)
        visitor=act>=3;safeact=np.maximum(act.astype(int)-3,0)
        edge=(safeact//8);s=safeact%8;side=(HOME!=edge).astype(np.int8);bit=1<<s
        dup=visitor&((claims[wi[:,None],edge,1-side]&bit)!=0)
        wins=visitor&(~dup|(d['winner'][idx[:,None],t,edge,s]==side))
        active=(actual[wi[:,None],edge]&bit)!=0
        gain=5*((act==2)&(d['draw'][idx,t]>=gp))+5*(wins&active&(d['draw'][idx,t]>=.1))+(act==1)*d['private'][idx,t]
        pre=wealth+gain-J[:,None]*visitor
        assert np.all(pre>=0) and np.array_equal(act>0,live)
        assert not np.any(dup&~overlap[:,None])
        wealth=np.maximum(pre-2*live,0).astype(np.int16);stock[t+1]=wealth;acts[t]=act
    np.savez_compressed(filename(D,B),actions=acts.reshape(T,nc,ns,N),stocks=stock.reshape(T+1,nc,ns,N),cells=np.array(CELLS),seeds=SEEDS,D=D,B=B)
    print(filename(D,B),W,'trajectories',flush=True)
if __name__=='__main__':
    for D,B in ENVS:run(D,B)
