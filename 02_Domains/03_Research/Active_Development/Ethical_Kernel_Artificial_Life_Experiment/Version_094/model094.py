"""V094: priced mutual-aid capacity; preregistered model."""
import numpy as np
T=64;N=64;R=4;SEEDS=np.arange(7501,7549);HOME=np.arange(N)//16
RISK=np.array([.1,.4,.85]);TOL=np.array([.2,.5,.9]);DURS=(4,16);CORRS=(0.,.5,1.)
CAPS=(2,4,8);COSTS=(3,9);LAGS=(0,2,6);POLICIES=('dedicated','dual')
CELLS=[('baseline',0,0,0)]+[('local',a,k,0) for a in CAPS for k in COSTS]+[(m,a,k,l) for m in POLICIES for a in CAPS for k in COSTS for l in LAGS]
def tape(seed):
    r=np.random.default_rng(int(seed))
    initial=r.integers(6,15,N,dtype=np.int16)
    priority=np.argsort(r.random((T+1,N)),axis=1)
    flag=r.random(T//4);common=r.choice(3,T//4,p=[.50,.15,.35]);regional=r.choice(3,(T//4,R),p=[.50,.15,.35])
    refresh=r.random((T,N))<.10;refresh[0]=True
    tol=r.integers(0,3,(T,N));alone=r.random((T,N))<.10;travel=r.random((T,N))<.75
    for t in range(1,T):
        for x in (tol,alone,travel):x[t]=np.where(refresh[t],x[t],x[t-1])
    group_draw=r.random((T,N));private_draw=r.integers(0,3,(T,N),dtype=np.int16)
    return dict(initial=initial,priority=priority,flag=flag,common=common,regional=regional,tol=tol,alone=alone,travel=travel,group_draw=group_draw,private_draw=private_draw)
def stacked():
    ts=[tape(s) for s in SEEDS]
    return {k:np.stack([d[k] for d in ts]) for k in ts[0]}
def risk(d,D,P):
    blocks=T//D
    states=np.where(d['flag'][:,:blocks,None]<P,d['common'][:,:blocks,None],d['regional'][:,:blocks])
    p=RISK[np.repeat(states,D,axis=1)]
    age=np.zeros_like(p,dtype=np.int16)
    for t in range(T):age[:,t]=np.where(p[:,t]==.85,(age[:,t-1] if t else 0)+1,0)
    return p,age
def filename(D,P):return f'raw_d{D}_p{int(P*10)}.npz'
def run(D,P):
    d=stacked();nc=len(CELLS);ns=len(SEEDS);W=nc*ns;wi=np.arange(W)
    d={k:np.tile(v,(nc,)+(1,)*(v.ndim-1)) for k,v in d.items()}
    m=np.repeat([m for m,a,k,l in CELLS],ns);A=np.repeat([a for m,a,k,l in CELLS],ns);K=np.repeat([k for m,a,k,l in CELLS],ns);L=np.repeat([l for m,a,k,l in CELLS],ns)
    can_aid=np.isin(m,['dedicated','dual']);can_local=np.isin(m,['local','dual'])
    p,age=risk(d,D,P);wealth=d['initial'].copy()
    for h in range(R):
        order=np.sort(np.where(HOME[d['priority'][:,0]]==h,np.arange(N),N),axis=1)[:,:16]
        resident=d['priority'][wi[:,None],0,order]
        wealth[wi[:,None],resident]-=(A*K)[:,None]//16+(np.arange(16)<((A*K)[:,None]%16))
    assert np.all(wealth>0)
    stocks=np.empty((T+1,W,N),np.uint16);stocks[0]=wealth;actions=np.zeros((T,W,N),np.uint8)
    for t in range(T):
        live=wealth>0;act=np.zeros((W,N),np.uint8)
        pr=d['priority'][:,t+1];hp=HOME[pr];p_h=p[:,t,HOME]
        compatible=live&~d['alone'][:,t]&(p_h<=TOL[d['tol'][:,t]])&(5*(1-p_h)>=1)
        ranked=compatible[wi[:,None],pr]
        local=np.zeros((W,R),np.int16);visit=np.zeros_like(local);extra=np.zeros_like(local)
        for h in range(R):
            good=ranked&(hp==h);chosen=good&(np.cumsum(good,axis=1)<=10)
            act[wi[:,None],pr]=np.where(chosen,3,act[wi[:,None],pr]);local[:,h]=chosen.sum(axis=1)
        for j in range(N):
            person=pr[:,j];h=HOME[person]
            free=live[wi,person]&(act[wi,person]==0)
            if not free.any():continue
            can_visit=free&~d['alone'][wi,t,person]&d['travel'][wi,t,person]&(wealth[wi,person]>1)
            aid_eligible=can_aid&(age[wi,t,h]>L)&(age[wi,t,h]>0)
            best=np.ones(W);code=np.ones(W,np.uint8)
            for kind in (0,1):
                for g in range(R):
                    adj=np.isin((h-g)%4,[1,3]);gp=p[:,t,g]
                    okay=can_visit&adj&(gp<=TOL[d['tol'][wi,t,person]])
                    if kind==0:okay&=(local[:,g]+visit[:,g]<10)&(visit[:,g]<4)
                    else:okay&=aid_eligible&(extra[:,g]<A)
                    val=np.where(okay,5*(1-gp)-1,-np.inf)
                    better=val>best;best=np.where(better,val,best);code=np.where(better,4+g+4*kind,code)
            act[wi,person]=np.where(free,code,act[wi,person])
            for g in range(R):
                visit[:,g]+=free&(code==4+g);extra[:,g]+=free&(code==8+g)
        eligible=compatible&(act==1)&can_local[:,None]
        ranked=eligible[wi[:,None],pr]
        for h in range(R):
            good=ranked&(hp==h);chosen=good&(np.cumsum(good,axis=1)<=((A-extra[:,h])[:,None]))
            act[wi[:,None],pr]=np.where(chosen,12,act[wi[:,None],pr]);extra[:,h]+=chosen.sum(axis=1)
        assert np.all(local+visit<=10) and np.all(visit<=4) and np.all(extra<=A[:,None])
        assert np.array_equal(act>0,live)
        visitor=(act>=4)&(act<=11);group=act>=3
        target=np.where(visitor,(act.astype(int)-4)%4,HOME)
        gp=p[wi[:,None],t,target]
        gain=5*(group&(d['group_draw'][:,t]>=gp))+(act==1)*d['private_draw'][:,t]
        pre=wealth+gain-visitor
        assert np.all(pre>=0)
        wealth=np.maximum(pre-2*live,0).astype(np.int16);stocks[t+1]=wealth;actions[t]=act
    np.savez_compressed(filename(D,P),actions=actions.reshape(T,nc,ns,N),stocks=stocks.reshape(T+1,nc,ns,N),cells=np.array(CELLS),seeds=SEEDS,D=D,P=P)
    print(filename(D,P),W,'trajectories',flush=True)
if __name__=='__main__':
    for D in DURS:
        for P in CORRS:run(D,P)
