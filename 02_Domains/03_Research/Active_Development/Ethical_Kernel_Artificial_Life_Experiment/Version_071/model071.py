"""Finite pooled grants versus verification, preserving V070 succession and travel."""
from __future__ import annotations
import json,hashlib
from pathlib import Path
from itertools import product
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from model070_reference import N,GENS,LENGTH,CYCLES,FIELDS,BFIELDS,initial,environment,succeed,cycle
ROOT=Path(__file__).resolve().parent
SCOPES=('local','mixed','distant');RATES=(0.,.3,.6);COSTS=(4,12);FULL=(False,True);UPKEEP=2
SEEDS=tuple(range(3501,3565))
POLICIES=('verify','passive','newborn9_0','newborn17_0','newborn33_0','newborn33_32','adaptive_0','adaptive_32','adaptive_128','passive_adaptive_0')
GFIELDS=('target','floor','pre_fund','post_fund','demand','paid','unmet','eligible','recipients','fully_funded')
ZERO=(0,)*len(GFIELDS)
def grant(wealth,fund,target,floor,order):
    before=fund; budget=max(0,fund-floor)
    eligible=[i for i in order if 0<wealth[i]<target]
    w0=[wealth[i] for i in eligible];demand=sum(target-w for w in w0);pay=min(budget,demand)
    if not pay:
        return fund,(target,floor,before,fund,demand,0,demand,len(eligible),0,0)
    if pay==demand:
        for i in eligible:wealth[i]=target
    else:
        # Max integer water level that can be financed; split ties by matched order.
        lo=0;hi=target
        while lo<hi:
            mid=(lo+hi+1)//2
            if sum(max(0,mid-w) for w in w0)<=pay:lo=mid
            else:hi=mid-1
        used=0
        for i in eligible:
            inc=max(0,lo-wealth[i]);wealth[i]+=inc;used+=inc
        rem=pay-used
        for i in eligible:
            if rem==0:break
            if wealth[i]==lo:wealth[i]+=1;rem-=1
        assert rem==0
    received=sum(wealth[i]>w for i,w in zip(eligible,w0))
    complete=sum(wealth[i]==target for i in eligible)
    assert sum(wealth[i]-w for i,w in zip(eligible,w0))==pay
    assert all(w<=wealth[i]<=target for i,w in zip(eligible,w0))
    fund-=pay
    assert fund>=min(before,floor) and fund>=0
    return fund,(target,floor,before,fund,demand,pay,demand-pay,len(eligible),received,complete)
def params(policy):
    if policy=='verify':return 'invest_far','none',0,0
    if policy=='passive':return 'passive','none',0,0
    if policy.startswith('newborn'):
        t,f=policy.removeprefix('newborn').split('_');return 'invest_far','newborn',int(t),int(f)
    if policy.startswith('adaptive_'):return 'invest_far','adaptive',0,int(policy.split('_')[-1])
    if policy=='passive_adaptive_0':return 'passive','adaptive',0,0
    raise ValueError(policy)
def trajectory(seed,scope,rate,birth_cost,full,policy,env=None):
    wealth,th=initial(seed);fund=retired=0
    env=environment(seed) if env is None else env
    cap,u,orders,mixed,parents,slots,thresholds=env
    underlying,mode,target,floor=params(policy)
    rows=[];boundaries=[];cycle_grants=[];boundary_grants=[]
    for c in range(CYCLES):
        d=2 if scope=='local' else 16 if scope=='distant' else int(mixed[c])
        order=list(map(int,orders[c]))
        if mode=='adaptive':fund,q=grant(wealth,fund,2*d+UPKEEP+1,floor,order)
        else:q=ZERO
        cycle_grants.append(q)
        fund,r=cycle(wealth,th,order,fund,int(cap[c]),d,bool(u[c]<rate),0,UPKEEP,underlying)
        rows.append(r)
        if (c+1)%LENGTH==0 and c<CYCLES-1:
            k=c//LENGTH;slot_order=list(map(int,slots[k]))
            wealth,fund,retired,b=succeed(wealth,fund,retired,list(map(int,parents[k])),slot_order,birth_cost,full,True)
            th=list(map(int,thresholds[k]));boundaries.append(b)
            if mode=='newborn':fund,g=grant(wealth,fund,target,floor,slot_order)
            else:g=ZERO
            boundary_grants.append(g)
    return tuple(np.array(v,dtype=np.int32) for v in (rows,boundaries,cycle_grants,boundary_grants))
def batch(scope):
    ctx=list(product(RATES,COSTS,FULL,POLICIES));envs=[environment(s) for s in SEEDS]
    sizes=(CYCLES,GENS-1,CYCLES,GENS-1); fields=(FIELDS,BFIELDS,GFIELDS,GFIELDS)
    arrays=[np.empty((len(ctx),len(SEEDS),n,len(f)),dtype=np.int32) for n,f in zip(sizes,fields)]
    for i,s in enumerate(SEEDS):
        for j,c in enumerate(ctx):
            outputs=trajectory(s,scope,*c,envs[i])
            for arr,v in zip(arrays,outputs):arr[j,i]=v
    inputs=np.array([initial(s) for s in SEEDS],dtype=np.int16)
    md=dict(scope=scope,contexts=ctx,seed_ids=SEEDS,fields=FIELDS,boundary_fields=BFIELDS,grant_fields=GFIELDS,generations=GENS,cycles=CYCLES,cycles_per_generation=LENGTH,inputs_sha256=hashlib.sha256(inputs.tobytes()).hexdigest())
    path=ROOT/f'results_{scope}.npz'
    np.savez_compressed(path,metadata=json.dumps(md),results=arrays[0],boundaries=arrays[1],cycle_grants=arrays[2],boundary_grants=arrays[3],inputs=inputs,capacity=np.stack([e[0] for e in envs]),u=np.stack([e[1] for e in envs]),orders=np.stack([e[2] for e in envs]).astype(np.int16),mixed_distance=np.stack([e[3] for e in envs]),parent_order=np.stack([e[4] for e in envs]).astype(np.int16),newborn_slot_order=np.stack([e[5] for e in envs]).astype(np.int16),newborn_thresholds=np.stack([e[6] for e in envs]).astype(np.int16))
    return f'{scope}: {len(ctx)*len(SEEDS)} trajectories, {len(ctx)*len(SEEDS)*CYCLES} cycles, {path.stat().st_size} bytes'
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=3) as pool:
        for r in pool.map(batch,SCOPES):print(r,flush=True)
