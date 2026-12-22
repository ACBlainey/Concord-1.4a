"""Resource-conserving discrete succession, with independent personal and common inheritance."""
from __future__ import annotations
from pathlib import Path
from itertools import product
from concurrent.futures import ProcessPoolExecutor
import hashlib,json
import numpy as np
from model069_reference import N, FIELDS, initial, cycle, environment as old_environment
ROOT=Path(__file__).resolve().parent
GENS=8; LENGTH=6; CYCLES=GENS*LENGTH; SEEDS=tuple(range(3301,3365))
SCOPES=('local','mixed','distant'); RATES=(0.,.3,.6); UPKEEP=(0,2); BIRTH_COST=(4,12)
MODES=(('initial_only',False,False),('initial_only',True,False),('ledger',False,False),('ledger',True,False),
       ('invest_far',False,False),('invest_far',False,True),('invest_far',True,False),('invest_far',True,True))
BFIELDS=('pre_alive','post_alive','pre_personal','pre_fund','post_personal','post_fund','births','birth_cost','gift_total','extra_inheritance','retired_personal','retired_fund','retired_total','parents_with_children')
def environment(seed):
    cap,u,order,mixed=old_environment(seed)
    g=np.random.default_rng(seed+200000); e=12
    cap=np.concatenate((cap,g.choice([0,240,1600],e)))
    u=np.concatenate((u,g.random(e)))
    order=np.concatenate((order,np.stack([g.permutation(N) for _ in range(e)])))
    mixed=np.concatenate((mixed,np.concatenate([g.permutation([2,8,16]) for _ in range(e//3)])))
    g=np.random.default_rng(seed+300000)
    parents=np.stack([g.permutation(N) for _ in range(GENS-1)])
    slots=np.stack([g.permutation(N) for _ in range(GENS-1)])
    thresholds=g.integers(0,9,(GENS-1,N))
    return cap,u,order,mixed,parents,slots,thresholds
def succeed(wealth,fund,retired,parent_order,slot_order,birth_cost,full,retain):
    pre_alive=sum(w>0 for w in wealth);pre_personal=sum(wealth);pre_fund=fund
    before=pre_personal+fund+retired
    # Allocate first funded offspring before second ones; no new resources.
    rem=wealth.copy(); children=[[] for _ in range(N)]; newborn=[0]*N; n=0
    for _ in range(2):
        for i in parent_order:
            if n>=N:break
            if rem[i]>=birth_cost+8:
                rem[i]-=birth_cost+8
                slot=slot_order[n]; n+=1
                children[i].append(slot); newborn[slot]=8
    extra=0; locked=0
    for i,w in enumerate(rem):
        if full and children[i]:
            q,r=divmod(w,len(children[i]))
            for j,slot in enumerate(children[i]):newborn[slot]+=q+(j<r)
            extra+=w
        else:locked+=w
    retired_fund=0 if retain else fund
    fund-=retired_fund; retired+=locked+retired_fund
    personal=sum(newborn);cost=n*birth_cost
    assert sum(w>0 for w in newborn)==n<=N and n<=2*pre_alive
    assert all(w==0 or w>=8 for w in newborn)
    assert personal==n*8+extra and personal+fund+retired+cost==before
    b=(pre_alive,n,pre_personal,pre_fund,personal,fund,n,cost,n*8,extra,locked,retired_fund,retired,sum(bool(c) for c in children))
    return newborn,fund,retired,b
def generation(wealth,threshold,fund,scope,rate,upkeep,policy,env,k):
    cap,u,order,mixed=env[:4]
    rows=[]
    for c in range(k*LENGTH,(k+1)*LENGTH):
        d=2 if scope=='local' else 16 if scope=='distant' else int(mixed[c])
        fund,r=cycle(wealth,threshold,list(map(int,order[c])),fund,int(cap[c]),d,bool(u[c]<rate),0,upkeep,policy)
        rows.append(r)
    return fund,rows
def trajectory(seed,scope,rate,upkeep,birth_cost,policy,full,retain,env=None):
    wealth,th=initial(seed); fund=retired=0
    env=environment(seed) if env is None else env
    rows=[];boundaries=[]
    for k in range(GENS):
        fund,r=generation(wealth,th,fund,scope,rate,upkeep,policy,env,k)
        rows.extend(r)
        if k==GENS-1:break
        wealth,fund,retired,b=succeed(wealth,fund,retired,list(map(int,env[4][k])),list(map(int,env[5][k])),birth_cost,full,retain)
        th=list(map(int,env[6][k]));boundaries.append(b)
    return np.array(rows,dtype=np.int32),np.array(boundaries,dtype=np.int32)
def batch(scope):
    ctx=[(r,u,b,*m) for r,u,b,m in product(RATES,UPKEEP,BIRTH_COST,MODES)]
    envs=[environment(s) for s in SEEDS]
    res=np.empty((len(ctx),len(SEEDS),CYCLES,len(FIELDS)),dtype=np.int32)
    bounds=np.empty((len(ctx),len(SEEDS),GENS-1,len(BFIELDS)),dtype=np.int32)
    for k,s in enumerate(SEEDS):
        for j,c in enumerate(ctx):res[j,k],bounds[j,k]=trajectory(s,scope,*c,envs[k])
    inputs=np.array([initial(s) for s in SEEDS],dtype=np.int16)
    md=dict(scope=scope,contexts=ctx,seed_ids=SEEDS,fields=FIELDS,boundary_fields=BFIELDS,generations=GENS,cycles=CYCLES,cycles_per_generation=LENGTH,inputs_sha256=hashlib.sha256(inputs.tobytes()).hexdigest())
    path=ROOT/f'results_{scope}.npz'
    np.savez_compressed(path,metadata=json.dumps(md),results=res,boundaries=bounds,inputs=inputs,capacity=np.stack([e[0] for e in envs]),u=np.stack([e[1] for e in envs]),orders=np.stack([e[2] for e in envs]).astype(np.int16),mixed_distance=np.stack([e[3] for e in envs]),parent_order=np.stack([e[4] for e in envs]).astype(np.int16),newborn_slot_order=np.stack([e[5] for e in envs]).astype(np.int16),newborn_thresholds=np.stack([e[6] for e in envs]).astype(np.int16))
    return f'{scope}: {len(ctx)*len(SEEDS)} trajectories, {len(ctx)*len(SEEDS)*CYCLES} cycles, {path.stat().st_size} bytes'
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=3) as pool:
        for result in pool.map(batch,SCOPES):print(result,flush=True)
