"""Need-linked transfers (nonconsensual/voluntary/pooled) in exact V072 exchange ecology."""
from pathlib import Path
from itertools import product
from concurrent.futures import ProcessPoolExecutor
import json
import numpy as np
from model072_reference import N,ROUNDS,PAIRS,FIELDS,IFIELDS,environment,PARAMS
ROOT=Path(__file__).resolve().parent
DIST=(2,8,16);DRIFT=(0.,.4);THRESH=(8,16,32);RESPONSES=('none','both');SEEDS=tuple(range(3901,3965))
POLICIES=('truth','fixed20','need20','need100','aid20','aid100','aid_then_need20','pool_then_need20','pool_only')
XFIELDS=('need_opps','above_opps','theft_events','theft_need_events','theft_above_events','theft_need_units','theft_above_units','theft_donor_cross','direct_aid','direct_aid_events','direct_reached_T','theft_reached_T','pool_paid','pool_recipients','pool_demand','pool_unmet','poor_before_pool','poor_after_pool','theft_recipient_pre_sum','theft_donor_pre_sum','theft_donor_post_sum','aid_recipient_pre_sum','aid_donor_pre_sum','aid_donor_post_sum')
YFIELDS=('direct_received','direct_given','pool_received','theft_lost','direct_events_received','theft_events_received','theft_events_suffered','pool_events_received')
def direct_amount(recipient,donor,actual,T):
    return min(8,max(0,T-recipient),max(0,donor-T),actual)
def take_amount(recipient,donor,actual,T,limit=8,fixed=False):
    return min(limit,max(0,donor-1),actual,8 if fixed else max(0,T-recipient))
def pool(wealth,fund,T,order,y,x):
    x[16]=sum(0<w<T for w in wealth);eligible=[i for i in order if 0<wealth[i]<T]
    demand={i:min(8,T-wealth[i]) for i in eligible}
    x[14]=sum(demand.values());budget=min(max(0,fund-32),x[14])
    if budget:
        # Lift lowest wealth among still eligible. One-unit tiers, tie order fixed.
        # Each person has independent cap8, so may be left below T.
        remain=budget;given={i:0 for i in eligible}
        while remain:
            low=min(wealth[i] for i in eligible if given[i]<demand[i])
            for i in eligible:
                if remain==0:break
                if given[i]<demand[i] and wealth[i]==low:
                    wealth[i]+=1;given[i]+=1;remain-=1
        for i,a in given.items():
            if a:y[i][2]+=a;y[i][7]+=1;x[13]+=1
        fund-=budget;x[12]=budget
    x[15]=x[14]-x[12];x[17]=sum(0<w<T for w in wealth)
    return fund
def exchange(wealth,fund,estate,blocked,tot,y,i,j,high,stale,d,marked,T,mode,response,audit_u,t,r,x):
    if wealth[i]<=0 or wealth[j]<=0:return fund,estate
    actual=48 if high and not stale else 0
    if t<blocked[i]:
        r[25]+=1;tot[i][8]+=1
        r[26]+=int(high and actual==48 and wealth[j]>4+d)
        return fund,estate
    if not high:r[9]+=1;return fund,estate
    tot[i][17]+=1
    if wealth[j]<=4+d:return fund,estate
    q,cost,proxy,refund,susp=PARAMS[response]
    r[8]+=1;r[15]+=4;r[16]+=1;fund+=1
    wealth[i]+=3;wealth[j]-=4;tot[i][1]+=3;tot[j][4]+=4;tot[j][11]+=1
    if stale:r[11]+=1
    wealth[j]-=d;wealth[j]+=actual
    ret=min(d,wealth[j]);wealth[j]-=ret;travel=d+ret
    r[4]+=actual;r[5]+=travel;tot[j][14]+=actual;tot[j][15]+=travel
    if stale:r[32]+=4+travel
    if wealth[j]==0:r[27]+=1;tot[j][12]+=1;r[29]+=1
    stolen=0
    if actual>0:
        r[12]+=1
        # A productive custody opportunity; classify recipient status before any direct transfer.
        need=wealth[i]<T
        if wealth[j]>1:
            x[0 if need else 1]+=1
        gift=0
        if mode in ('aid100','aid20','aid_then_need20') and (mode=='aid100' or marked) and need:
            gift=direct_amount(wealth[i],wealth[j],actual,T)
            if gift:
                x[8]+=gift;x[9]+=1;x[21]+=wealth[i];x[22]+=wealth[j]
                wealth[i]+=gift;wealth[j]-=gift
                x[23]+=wealth[j];x[10]+=int(wealth[i]>=T)
                y[i][0]+=gift;y[j][1]+=gift;y[i][4]+=1
        can_take=mode=='need100' or (marked and mode in ('fixed20','need20','aid_then_need20','pool_then_need20'))
        if can_take and wealth[j]>0:
            stolen=take_amount(wealth[i],wealth[j],actual-gift,T,8-gift,fixed=mode=='fixed20')
            if stolen:
                rec_before=wealth[i];don_before=wealth[j]
                x[2]+=1;x[3 if rec_before<T else 4]+=1;x[5 if rec_before<T else 6]+=stolen
                x[18]+=rec_before;x[19]+=don_before
                wealth[i]+=stolen;wealth[j]-=stolen
                r[13]+=stolen;tot[i][3]+=stolen
                y[j][3]+=stolen;y[i][5]+=1;y[j][6]+=1
                x[20]+=wealth[j];x[7]+=int(don_before>=T and wealth[j]<T)
                x[11]+=int(rec_before<T and wealth[i]>=T)
    if audit_u<q:
        r[17]+=1
        if fund>=cost:
            fund-=cost;r[18]+=1;r[7]+=cost
            if stolen>0:
                r[20]+=1;tot[i][9]+=1
                if refund:
                    pay=min(stolen,max(0,wealth[i]-1));wealth[i]-=pay;tot[i][5]+=pay;r[22]+=pay
                    if wealth[j]>0:wealth[j]+=pay;tot[j][6]+=pay
                    else:estate+=pay;tot[j][7]+=pay;r[23]+=pay
                if susp:blocked[i]=t+1+susp;r[24]+=1
    return fund,estate
def trajectory(seed,d,drift_rate,T,mode,response,env=None):
    ini,rank,pairs,highs,du,au=environment(seed) if env is None else env
    wealth=[int(w)-4 for w in ini];fund=4*N;estate=0;block=[0]*N;marked=set(map(int,rank[:12]))
    tot=[[0]*len(IFIELDS) for _ in range(N)];y=[[0]*len(YFIELDS) for _ in range(N)]
    rows=[];extras=[];prev=sum(wealth)+fund;prev_alive=N
    for t in range(ROUNDS):
        r=[0]*len(FIELDS);x=[0]*len(XFIELDS)
        if mode in ('pool_then_need20','pool_only'):
            order=[int(i) for pair in pairs[t] for i in pair]
            fund=pool(wealth,fund,T,order,y,x)
        else:x[16]=x[17]=sum(0<w<T for w in wealth)
        for k in range(PAIRS):
            i,j=map(int,pairs[t][k])
            fund,estate=exchange(wealth,fund,estate,block,tot,y,i,j,bool(highs[t][k]),bool(du[t][k]<drift_rate),d,i in marked,T,mode,response,float(au[t][k]),t,r,x)
        for i,w in enumerate(wealth):
            if w>0:
                wealth[i]-=1;tot[i][16]+=1;r[6]+=1
                if wealth[i]==0:r[30]+=1;tot[i][13]+=1
        r[0]=sum(w>0 for w in wealth);r[1]=sum(wealth);r[2]=fund;r[3]=estate
        assert r[1]+fund+estate==prev+r[4]-r[5]-r[6]-r[7] and fund>=0
        assert r[0]==prev_alive-r[27]-r[30]
        assert r[8]==r[11]+r[12] and r[15]==4*r[8] and r[16]==r[8]
        assert r[18]<=r[17] and r[20]<=x[2] and r[29]==r[27]
        assert x[2]==x[3]+x[4] and r[13]==x[5]+x[6] and x[14]==x[12]+x[15]
        prev=r[1]+fund+estate;prev_alive=r[0];rows.append(r);extras.append(x)
    for i in range(N):tot[i][0]=wealth[i]
    return tuple(np.array(v,dtype=np.int32) for v in (rows,tot,extras,y))
def batch(d):
    ctx=list(product(DRIFT,THRESH,POLICIES,RESPONSES));envs=[tuple(a.tolist() for a in environment(s)) for s in SEEDS]
    sizes=(ROUNDS,N,ROUNDS,N); fields=(FIELDS,IFIELDS,XFIELDS,YFIELDS)
    arrays=[np.empty((len(ctx),len(SEEDS),n,len(f)),dtype=np.int32) for n,f in zip(sizes,fields)]
    for j,c in enumerate(ctx):
        for k,s in enumerate(SEEDS):
            for a,v in zip(arrays,trajectory(s,d,*c,envs[k])):a[j,k]=v
    md=dict(distance=d,contexts=ctx,seed_ids=SEEDS,fields=FIELDS,individual_fields=IFIELDS,extra_fields=XFIELDS,individual_extra_fields=YFIELDS,max_population=N,rounds=ROUNDS)
    path=ROOT/f'results_D{d}.npz'
    np.savez_compressed(path,metadata=json.dumps(md),results=arrays[0],individuals=arrays[1],extras=arrays[2],individual_extras=arrays[3],initial=np.stack([e[0] for e in envs]).astype(np.int16),rank=np.stack([e[1] for e in envs]).astype(np.int16),pairs=np.stack([e[2] for e in envs]).astype(np.int16),high=np.stack([e[3] for e in envs]).astype(np.int16),drift_u=np.stack([e[4] for e in envs]),audit_u=np.stack([e[5] for e in envs]))
    return f'D{d}: {len(ctx)*len(SEEDS)} trajectories, {len(ctx)*len(SEEDS)*ROUNDS} rounds, {path.stat().st_size} bytes'
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=3) as p:
        for r in p.map(batch,DIST):print(r,flush=True)
