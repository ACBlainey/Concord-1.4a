"""Persistent founder cohorts. Every comparative arm uses identical environment draws."""
from __future__ import annotations
import json,hashlib
from itertools import product
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from rush067_reference import seed_inputs
ROOT=Path(__file__).resolve().parent
N=120; CYCLES=36; SEEDS=tuple(range(3101,3165)); SCOPES=('local','mixed','distant')
RATES=(0.,.3,.6); UPKEEP=(0,2); LOSS=(0,8)
POLICIES=('initial_only','feedback','ledger','passive','invest_all','invest_far','invest_expensive')
FIELDS=('alive','trip_deaths','upkeep_deaths','personal','fund','wealth','harvest','travel','maintenance','fee','contribution','requested','funded','departures','positive_trips','end_stock','external_loss','observed_stock','distance','capacity','mismatch')
def initial(seed):
    e,threshold=seed_inputs(seed)
    return list(map(int,e)),list(map(int,threshold))
def environment(seed):
    g=np.random.default_rng(seed+100000)
    cap=g.choice([0,240,1600],CYCLES)
    u=g.random(CYCLES)
    orders=np.stack([g.permutation(N) for _ in range(CYCLES)])
    mixed=np.concatenate([g.permutation([2,8,16]) for _ in range(CYCLES//3)])
    return cap,u,orders,mixed
def physical(wealth,threshold,order,cap,d,mismatch,loss,scout,feedback,ledger,rule='timeless'):
    # list of personal capital, zero = dead; all decisions occur before round boundary.
    initial= (240 if cap==1600 else 1600) if mismatch else cap
    stock=cap; reported=initial; observed=0; acknowledged=0; arrived=0; delay=d+1 if scout else 0
    next_report=None; dep=dead=harvest=travel=positive=external_loss=0; scout_obs=-1
    gains=[0]*N; arrivals=[[] for _ in range(120)]
    last=delay+59+d
    for t in range(last+1):
        gone=min(stock,loss) if t else 0;stock-=gone;external_loss+=gone
        if scout and t==d:scout_obs=stock
        if scout and t==delay:reported=scout_obs;observed=d
        if next_report is not None:
            reported,observed,acknowledged=next_report;next_report=None
        for i in arrivals[t]:
            arrived+=1; E=wealth[i]; take=min(48,stock); stock-=take;harvest+=take
            return_cost=min(d,E-d+take);cost=d+return_cost; final=E+take-cost
            assert final>=0 and E>d
            dead+=int(final==0);travel+=cost;positive+=int(take>cost)
            wealth[i]=final; gains[i]=take-cost
            if feedback:next_report=(stock,t,arrived)
        if delay<=t<delay+60:
            den=1+2*(d+(t-observed if rule=='aged' else 0))
            for j in (2*(t-delay),2*(t-delay)+1):
                i=order[j]; required=2*d+threshold[i]
                if wealth[i]>d and required<48 and reported>required*den and (not ledger or reported-48*(dep-acknowledged)>required):
                    dep+=1;arrivals[t+d].append(i)
    gone=min(stock,loss*(119-last));stock-=gone;external_loss+=gone
    assert arrived==dep and cap==stock+harvest+external_loss
    assert sum(gains)==harvest-travel
    return (dep,dead,harvest,travel,positive,stock,external_loss,scout_obs),gains
def cycle(wealth,threshold,order,fund,cap,d,mismatch,loss,upkeep,policy):
    prev=sum(wealth)+fund; prior_alive=sum(w>0 for w in wealth)
    request=prior_alive>0 and (policy=='invest_all' or (policy in ('invest_far','invest_expensive') and d>=8))
    fee=2*d*(4 if policy=='invest_expensive' else 1)
    funded=request and fund>=fee
    fee=fee if funded else 0; fund-=fee
    p,gains=physical(wealth,threshold,order,cap,d,mismatch,loss,funded,policy!='initial_only',policy not in ('initial_only','feedback'))
    dep,dead,h,t,pos,stock,external,observed=p
    maintenance=contribution=upkeep_deaths=0
    use_fund=policy in ('passive','invest_all','invest_far','invest_expensive')
    for i,w in enumerate(wealth):
        if w<=0:continue
        m=min(w,upkeep);maintenance+=m;w-=m
        upkeep_deaths+=int(w==0)
        if use_fund and w>0:
            c=min(w-1,max(0,gains[i]-upkeep)//4)
            w-=c;fund+=c;contribution+=c
        wealth[i]=w
    personal=sum(wealth);alive=sum(w>0 for w in wealth)
    assert alive==prior_alive-dead-upkeep_deaths and fund>=0
    assert personal+fund==prev+h-t-maintenance-fee
    return fund,(alive,dead,upkeep_deaths,personal,fund,personal+fund,h,t,maintenance,fee,contribution,int(request),int(funded),dep,pos,stock,external,observed,d,cap,int(mismatch))
def trajectory(seed,scope,rate,upkeep,loss,policy,env=None):
    wealth,threshold=initial(seed)
    cap,u,order,mixed=environment(seed) if env is None else env
    distance={'local':[2]*CYCLES,'mixed':mixed,'distant':[16]*CYCLES}[scope]
    fund=0; rows=[]
    for c in range(CYCLES):
        fund,r=cycle(wealth,threshold,list(map(int,order[c])),fund,int(cap[c]),int(distance[c]),bool(u[c]<rate),loss,upkeep,policy)
        rows.append(r)
    return np.array(rows,dtype=np.int32)
def batch(scope):
    contexts=list(product(RATES,UPKEEP,LOSS,POLICIES))
    envs=[environment(s) for s in SEEDS]
    results=np.empty((len(contexts),len(SEEDS),CYCLES,len(FIELDS)),dtype=np.int32)
    for k,seed in enumerate(SEEDS):
        for j,ctx in enumerate(contexts):
            results[j,k]=trajectory(seed,scope,*ctx,envs[k])
    inputs=np.array([initial(s) for s in SEEDS],dtype=np.int16)
    md=dict(scope=scope,contexts=contexts,seed_ids=SEEDS,fields=FIELDS,cycles=CYCLES,inputs_sha256=hashlib.sha256(inputs.tobytes()).hexdigest())
    path=ROOT/f'results_{scope}.npz'
    np.savez_compressed(path,metadata=json.dumps(md),results=results,inputs=inputs,capacity=np.stack([e[0] for e in envs]),u=np.stack([e[1] for e in envs]),orders=np.stack([e[2] for e in envs]).astype(np.int16),mixed_distance=np.stack([e[3] for e in envs]))
    return f'{scope}: {len(contexts)*len(SEEDS)} trajectories, {len(contexts)*len(SEEDS)*CYCLES} cycles, {path.stat().st_size} bytes'
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=3) as pool:
        for result in pool.map(batch,SCOPES):print(result,flush=True)
