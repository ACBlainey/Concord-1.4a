"""V093 preregistered geographic interoperability experiment."""
import numpy as np
from pathlib import Path
import time
N=64; T=48; R=4; SEEDS=np.arange(7401,7473)
CAPS=[0,2,4,8]; CELLS=[(s,q) for s in CAPS for q in CAPS]
ENVS={'async':(0.,False),'partial':(.5,False),'sync':(1.,False),'shared_fallback':(.5,True)}
HOME=np.arange(N)//16
RISK=np.array([.10,.40,.85])
TOL=np.array([.2,.5,.9])
def tape(seed):
    r=np.random.default_rng(int(seed))
    initial=r.integers(12,29,N,dtype=np.int16)
    priority=np.argsort(r.random((T+1,N)),axis=1)
    common=r.random(T//4)
    shared=r.choice(3,T//4,p=[.55,.20,.25])
    regional=r.choice(3,(T//4,R),p=[.55,.20,.25])
    refresh=r.random((T,N))<.10; refresh[0]=True
    tol=r.integers(0,3,(T,N))
    alone=r.random((T,N))<.10
    willing=r.random((T,N))<.75
    for t in range(1,T):
        for a in (tol,alone,willing): a[t]=np.where(refresh[t],a[t],a[t-1])
    draw_group=r.random((T,N)); draw_safe=r.random((T,N)); draw_private=r.integers(0,4,(T,N),dtype=np.int16)
    return dict(initial=initial,priority=priority,common=common,shared=shared,regional=regional,tol=tol,alone=alone,willing=willing,draw_group=draw_group,draw_safe=draw_safe,draw_private=draw_private)
def risk(tapes,env):
    c,shared_safe=ENVS[env]
    block=np.where(tapes['common'][:,:,None]<c,tapes['shared'][:,:,None],tapes['regional'])
    return RISK[np.repeat(block,4,axis=1)]
def run(env,C):
    # Ordering: cell, seed. Tapes tiled exactly across cells.
    D={k:np.stack([d[k] for d in TAPES]) for k in TAPES[0]}
    A=len(CELLS); B=len(SEEDS); W=A*B
    D={k:np.tile(v,(A,)+(1,)*(v.ndim-1)) for k,v in D.items()}
    p=risk(D,env); safe_p=p if ENVS[env][1] else np.full_like(p,.10)
    S=np.repeat([s for s,q in CELLS],B); Q=np.repeat([q for s,q in CELLS],B)
    wealth=D['initial'].copy()
    wi=np.arange(W); cap_cost=np.zeros_like(wealth)
    for h in range(R):
        ordered=np.sort(np.where(HOME[D['priority'][:,0]]==h,np.arange(N),N),axis=1)[:,:16]
        people=D['priority'][wi[:,None],0,ordered]
        cap_cost[wi[:,None],people]=5*S[:,None]//16+(np.arange(16)<(5*S[:,None]%16))
    wealth-=cap_cost
    stocks=np.empty((T+1,W,N),np.uint16); stocks[0]=wealth
    actions=np.zeros((T,W,N),np.uint8)
    for t in range(T):
        live=wealth>0
        action=np.zeros_like(wealth,np.uint8)
        pr=D['priority'][:,t+1]
        hp=HOME[pr]
        alive_ranked=live[wi[:,None],pr]
        risk_person=p[:,t,HOME]
        elig=live&~D['alone'][:,t]&(risk_person<=TOL[D['tol'][:,t]])&(5*(1-risk_person)>=1.5)
        ranked_elig=elig[wi[:,None],pr]
        local=np.zeros((W,R),np.int16); safe=np.zeros_like(local); visits=np.zeros_like(local)
        for h in range(R):
            good=ranked_elig&(hp==h)
            chosen=good&(np.cumsum(good,axis=1)<=12)
            action[wi[:,None],pr]=np.where(chosen,3,action[wi[:,None],pr])
            local[:,h]=chosen.sum(axis=1)
        # Remaining candidates rank same tape; local slots are already protected.
        for j in range(N):
            person=pr[:,j]; h=HOME[person]; unassigned=alive_ranked[:,j]&(action[wi,person]==0)
            if not unassigned.any(): continue
            sp=safe_p[wi,t,h]
            safeval=np.where(safe[wi,h]<S,3*(1-sp),-np.inf)
            best=np.where(safeval>1.5,safeval,1.5)
            code=np.where(safeval>1.5,2,1).astype(np.uint8)
            can_visit=~D['alone'][wi,t,person]&D['willing'][wi,t,person]&(wealth[wi,person]>C)
            for g in range(R):
                adj=((h-g)%4==1)|((h-g)%4==3)
                vp=p[:,t,g]
                possible=adj&can_visit&(vp<=TOL[D['tol'][wi,t,person]])&(local[:,g]+visits[:,g]<12)&(visits[:,g]<Q)
                val=np.where(possible,5*(1-vp)-C,-np.inf)
                better=val>best; best=np.where(better,val,best); code=np.where(better,4+g,code)
            action[wi,person]=np.where(unassigned,code,action[wi,person])
            safe[wi,h]+=unassigned&(code==2)
            for g in range(R): visits[:,g]+=unassigned&(code==4+g)
        assert np.all(action[live]>0) and np.all(action[~live]==0)
        assert np.all(local+visits<=12) and np.all(safe<=S[:,None]) and np.all(visits<=Q[:,None])
        target=np.where(action>=4,action-4,HOME)
        gp=p[np.arange(W)[:,None],t,target]
        group=(action>=3)
        gwin=(D['draw_group'][:,t]>=gp)&group
        swin=(D['draw_safe'][:,t]>=safe_p[:,t,HOME])&(action==2)
        gain=5*gwin+3*swin+D['draw_private'][:,t]*(action==1)
        travel=C*(action>=4)
        pre=wealth+gain-travel
        assert np.all(pre>=0)
        wealth=np.maximum(pre-2*live,0).astype(np.int16)
        actions[t]=action;stocks[t+1]=wealth
    name=f'raw_{env}_c{C}.npz'
    np.savez_compressed(name,actions=actions.reshape(T,A,B,N),stocks=stocks.reshape(T+1,A,B,N),seeds=SEEDS,cells=np.array(CELLS),env=env,C=C)
    print(name,W,'trajectories',flush=True)
if __name__=='__main__':
    TAPES=[tape(s) for s in SEEDS]
    for env in ENVS:
        for c in (1,2):run(env,c)
