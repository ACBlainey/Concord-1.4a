"""V095 preregistered readiness, switching, and mixed architecture."""
import numpy as np
N=64;T=64;R=4;HOME=np.arange(N)//16;SEEDS=np.arange(7601,7649)
RISK=np.array([.1,.4,.85]);TOL=np.array([.2,.5,.9])
ENVS=((4,.5),(16,0.),(16,.5),(16,1.))
CONTROLS=('baseline','local4','dedicated4','ideal4','independent4','dedicated2_independent2')
CELLS=[(m,0,0,0) for m in CONTROLS]+[(m,L,C,F) for m,fs in [('switch4',(0,2)),('hybrid2',(0,1)),('independent2_switch2',(0,))] for L in (0,2,6) for C in (0,1,3) for F in fs]
def components(cell):
    m,L,C,F=cell
    # fixed resident group, dedicated aid, flexible (before floor), independent, pooled ideal
    return {'baseline':(0,0,0,0,0),'local4':(4,0,0,0,0),'dedicated4':(0,4,0,0,0),'ideal4':(0,0,0,0,4),'independent4':(0,0,0,4,0),'dedicated2_independent2':(0,2,0,2,0),'switch4':(0,0,4,0,0),'hybrid2':(0,2,2,0,0),'independent2_switch2':(0,0,2,2,0)}[m]
def tape(seed):
    r=np.random.default_rng(int(seed))
    initial=r.integers(6,15,N,dtype=np.int16)
    priority=np.argsort(r.random((T+1,N)),axis=1)
    flag=r.random(T//4);common=r.choice(3,T//4,p=[.50,.15,.35]);regional=r.choice(3,(T//4,R),p=[.50,.15,.35])
    refresh=r.random((T,N))<.10;refresh[0]=True
    tol=r.integers(0,3,(T,N));alone=r.random((T,N))<.10;travel=r.random((T,N))<.75
    for t in range(1,T):
        for x in (tol,alone,travel):x[t]=np.where(refresh[t],x[t],x[t-1])
    group_draw=r.random((T,N));private_draw=r.integers(0,3,(T,N),dtype=np.int16);safe_draw=r.random((T,N))
    return dict(initial=initial,priority=priority,flag=flag,common=common,regional=regional,tol=tol,alone=alone,travel=travel,group_draw=group_draw,private_draw=private_draw,safe_draw=safe_draw)
def stacked():
    ts=[tape(s) for s in SEEDS]
    return {k:np.stack([d[k] for d in ts]) for k in ts[0]}
def risk(d,D,P):
    n=T//D
    a=np.where(d['flag'][:,:n,None]<P,d['common'][:,:n,None],d['regional'][:,:n])
    return RISK[np.repeat(a,D,axis=1)]
def filename(D,P):return f'raw_d{D}_p{int(P*10)}.npz'
def run(D,P):
    d=stacked();ns=len(SEEDS);nc=len(CELLS);W=ns*nc;wi=np.arange(W)
    d={k:np.tile(v,(nc,)+(1,)*(v.ndim-1)) for k,v in d.items()}
    parts=np.repeat(np.array([components(c) for c in CELLS]),ns,axis=0)
    permanent,ded,flex,ind,ideal=parts.T
    L,C,F=np.repeat(np.array([c[1:] for c in CELLS],int),ns,axis=0).T
    B=flex-F;A=parts.sum(axis=1);p=risk(d,D,P)
    wealth=d['initial'].copy()-1
    for h in range(4):
        order=np.sort(np.where(HOME[d['priority'][:,0]]==h,np.arange(N),N),axis=1)[:,:16]
        people=d['priority'][wi[:,None],0,order]
        wealth[wi[:,None],people]-=3*A[:,None]//16+(np.arange(16)<(3*A[:,None]%16))
    purse=np.full((W,R),16,np.int16);state=np.zeros((W,R),np.uint8);timer=state.copy()
    stocks=np.empty((T+1,W,N),np.uint16);stocks[0]=wealth
    acts=np.zeros((T,W,N),np.uint8)
    # ledger fields after transitions/before allocation: state,timer,purse,start,return,denied,cost
    led=np.zeros((T,W,R,7),np.uint8)
    for t in range(T):
        completed=timer==0
        state=np.where((state==1)&completed,2,np.where((state==3)&completed,0,state)).astype(np.uint8)
        severe=p[:,t]==.85;signal=~severe&(np.roll(severe,1,axis=1)|np.roll(severe,-1,axis=1))
        want=(B[:,None]>0)&(state==0)&signal
        expense=(C*B)[:,None]
        start=want&(purse>=expense);denied=want&~start
        ret=(state==2)&~signal&(B[:,None]>0)
        purse-=start*expense
        state=np.where(start,np.where(L[:,None]==0,2,1),np.where(ret,np.where(L[:,None]==0,0,3),state)).astype(np.uint8)
        timer=np.where(start|ret,L[:,None],timer).astype(np.uint8)
        led[t]=np.stack([state,timer,purse,start,ret,denied,start*expense],axis=-1)
        lc=permanent[:,None]+F[:,None]+(state==0)*B[:,None]
        ac=ded[:,None]+(state==2)*B[:,None]+ideal[:,None]
        live=wealth>0;act=np.zeros((W,N),np.uint8);pr=d['priority'][:,t+1];hp=HOME[pr]
        ph=p[:,t,HOME];compat=live&~d['alone'][:,t]&(ph<=TOL[d['tol'][:,t]])&(5*(1-ph)>=1)
        rank=compat[wi[:,None],pr]
        regular=np.zeros((W,R),np.int16);rv=np.zeros_like(regular);av=np.zeros_like(regular);lr=np.zeros_like(regular)
        for h in range(4):
            good=rank&(hp==h);chosen=good&(np.cumsum(good,axis=1)<=10)
            act[wi[:,None],pr]=np.where(chosen,3,act[wi[:,None],pr]);regular[:,h]=chosen.sum(axis=1)
        for j in range(N):
            person=pr[:,j];h=HOME[person];free=live[wi,person]&(act[wi,person]==0)
            if not free.any():continue
            willing=free&~d['alone'][wi,t,person]&d['travel'][wi,t,person]&(wealth[wi,person]>1)
            best=np.ones(W);code=np.ones(W,np.uint8)
            for kind in (0,1):
                for g in range(4):
                    adj=((h-g)%4==1)|((h-g)%4==3);gp=p[:,t,g]
                    okay=willing&adj&(gp<=TOL[d['tol'][wi,t,person]])
                    if kind==0:okay&=(regular[:,g]+rv[:,g]<10)&(rv[:,g]<4)
                    else:okay&=severe[wi,h]&(av[:,g]<ac[:,g])
                    val=np.where(okay,5*(1-gp)-1,-np.inf)
                    better=val>best;best=np.where(better,val,best);code=np.where(better,4+g+4*kind,code)
            act[wi,person]=np.where(free,code,act[wi,person])
            for g in range(4):
                rv[:,g]+=free&(code==4+g);av[:,g]+=free&(code==8+g)
        eligible=compat&(act==1);rank=eligible[wi[:,None],pr]
        for h in range(4):
            good=rank&(hp==h);lim=lc[:,h]+np.where(ideal>0,ideal-av[:,h],0)
            chosen=good&(np.cumsum(good,axis=1)<=lim[:,None])
            act[wi[:,None],pr]=np.where(chosen,12,act[wi[:,None],pr]);lr[:,h]=chosen.sum(axis=1)
        rank=(live&(act==1))[wi[:,None],pr]
        for h in range(4):
            good=rank&(hp==h);chosen=good&(np.cumsum(good,axis=1)<=ind[:,None])
            act[wi[:,None],pr]=np.where(chosen,13,act[wi[:,None],pr])
        assert np.array_equal(act>0,live) and np.all(regular+rv<=10) and np.all(rv<=4) and np.all(av<=ac) and np.all(lr<=lc+np.where(ideal[:,None]>0,ideal[:,None]-av,0)) and np.all(purse>=0)
        visitor=(act>=4)&(act<=11);group=(act>=3)&(act<=12)
        target=np.where(visitor,(act.astype(int)-4)%4,HOME);gp=p[wi[:,None],t,target]
        gain=5*(group&(d['group_draw'][:,t]>=gp))+3*((act==13)&(d['safe_draw'][:,t]>=.1))+(act==1)*d['private_draw'][:,t]
        pre=wealth+gain-visitor;assert np.all(pre>=0)
        wealth=np.maximum(pre-2*live,0).astype(np.int16);stocks[t+1]=wealth;acts[t]=act
        timer=np.where((state==1)|(state==3),np.maximum(timer.astype(int)-1,0),0).astype(np.uint8)
    np.savez_compressed(filename(D,P),actions=acts.reshape(T,nc,ns,N),stocks=stocks.reshape(T+1,nc,ns,N),readiness=led.reshape(T,nc,ns,R,7),cells=np.array(CELLS),seeds=SEEDS,D=D,P=P)
    print(filename(D,P),W,'trajectories',flush=True)
if __name__=='__main__':
    for D,P in ENVS:run(D,P)
