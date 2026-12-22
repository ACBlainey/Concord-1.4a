"""Repeated paid report and custody exchanges; intentional lie != stale truth."""
from pathlib import Path
from itertools import product
from concurrent.futures import ProcessPoolExecutor
import hashlib,json
import numpy as np
ROOT=Path(__file__).resolve().parent
N=60;ROUNDS=48;PAIRS=N//2;SEEDS=tuple(range(3701,3765))
DIST=(2,8,16);DRIFT=(0.,.4);COMPS=('truth20','lie20','theft20','both20','both40')
POLICIES=('none','monitor','restitution','suspend','both','outcome_both','both_low','both_expensive','both_long')
FIELDS=('alive','personal','fund','estate','harvest','travel','maintenance','audit_cost','accepted','true_negative','lie_accepted','stale_accepted','productive','theft_units','illegal_fee','fees_total','fund_contribution','requested_audit','funded_audit','proven_lie','proven_theft','false_lie_flag','refund','estate_refund','suspensions','blocked','blocked_positive','trip_deaths','lie_trip_deaths','stale_trip_deaths','maintenance_deaths','lie_buyer_cost','stale_buyer_cost')
IFIELDS=('wealth','fees_received','illegal_fee','theft','fees_paid','refund_paid','refund_received','estate_refund_received','blocked','flags','false_flags','trips','trip_death','maintenance_death','harvest','travel','maintenance','positive_reports','lies_accepted')
# policy tuple audit probability, cost, evidence proxy, restitution, next-round suspension length
PARAMS={'none':(0,0,False,False,0),'monitor':(.75,1,False,False,0),'restitution':(.75,1,False,True,0),'suspend':(.75,1,False,False,4),'both':(.75,1,False,True,4),'outcome_both':(.75,1,True,True,4),'both_low':(.25,1,False,True,4),'both_expensive':(.75,4,False,True,4),'both_long':(.75,1,False,True,12)}
def environment(seed):
    g=np.random.default_rng(seed)
    initial=g.integers(12,43,N,dtype=np.int16)
    rank=g.permutation(N).astype(np.int16)
    pairs=np.stack([g.permutation(N).reshape(PAIRS,2) for _ in range(ROUNDS)]).astype(np.int16)
    stock=g.integers(0,2,(ROUNDS,PAIRS),dtype=np.int16)
    drift=g.random((ROUNDS,PAIRS));audit=g.random((ROUNDS,PAIRS))
    return initial,rank,pairs,stock,drift,audit
def types(comp,rank):
    k=24 if comp=='both40' else 12
    marked=set(map(int,rank[:k]))
    liar=marked if comp.startswith(('lie','both')) else set()
    thief=marked if comp.startswith(('theft','both')) else set()
    return liar,thief
def exchange(wealth,fund,estate,blocked,tot,i,j,high,stale,d,liar,thief,policy,audit_u,t,r):
    """Update integer balances and event totals for one matched pair. t zero-based."""
    if wealth[i]<=0 or wealth[j]<=0:return fund,estate
    actual=48 if high and not stale else 0
    if t<blocked[i]:
        r[25]+=1;tot[i][8]+=1
        r[26]+=int(high and actual==48 and wealth[j]>4+d)
        return fund,estate
    lie=not high and liar
    if not high and not lie:r[9]+=1;return fund,estate
    tot[i][17]+=1
    if wealth[j]<=4+d:return fund,estate
    q,cost,proxy,refund,susp=PARAMS[policy]
    r[8]+=1;r[15]+=4;r[16]+=1;fund+=1
    wealth[i]+=3;wealth[j]-=4
    tot[i][1]+=3;tot[j][4]+=4;tot[j][11]+=1
    if lie:
        r[10]+=1;r[14]+=3;tot[i][2]+=3;tot[i][18]+=1
    if high and stale:r[11]+=1
    wealth[j]-=d;wealth[j]+=actual
    ret=min(d,wealth[j]);wealth[j]-=ret;travel=d+ret
    r[4]+=actual;r[5]+=travel;tot[j][14]+=actual;tot[j][15]+=travel
    if lie:r[31]+=4+travel
    if high and stale:r[32]+=4+travel
    if wealth[j]==0:
        r[27]+=1;tot[j][12]+=1
        if lie:r[28]+=1
        if high and stale:r[29]+=1
    stolen=0
    if actual>0:
        r[12]+=1
        if thief and wealth[j]>0:
            stolen=min(8,actual,wealth[j]-1);wealth[j]-=stolen;wealth[i]+=stolen
            r[13]+=stolen;tot[i][3]+=stolen
    if audit_u<q:
        r[17]+=1
        if fund>=cost:
            fund-=cost;r[18]+=1;r[7]+=cost
            lieflag=(actual==0) if proxy else lie
            theftflag=stolen>0
            if lieflag:
                if lie:r[19]+=1
                else:r[21]+=1;tot[i][10]+=1
            if theftflag:r[20]+=1
            if lieflag or theftflag:
                tot[i][9]+=1
                if refund:
                    owed=(4 if lieflag else 0)+stolen
                    pay=min(owed,max(0,wealth[i]-1));wealth[i]-=pay;tot[i][5]+=pay;r[22]+=pay
                    if wealth[j]>0:wealth[j]+=pay;tot[j][6]+=pay
                    else:estate+=pay;tot[j][7]+=pay;r[23]+=pay
                if susp:
                    blocked[i]=t+1+susp;r[24]+=1
    return fund,estate
def trajectory(seed,d,drift_rate,comp,policy,env=None):
    ini,rank,pairs,highs,du,au=environment(seed) if env is None else env
    wealth=[int(w)-4 for w in ini];fund=4*N;estate=0;block=[0]*N
    liar,thief=types(comp,rank)
    tot=[[0]*len(IFIELDS) for _ in range(N)]
    rows=[];prev=sum(wealth)+fund;prev_alive=N
    for t in range(ROUNDS):
        r=[0]*len(FIELDS)
        for k in range(PAIRS):
            i,j=map(int,pairs[t][k])
            fund,estate=exchange(wealth,fund,estate,block,tot,i,j,bool(highs[t][k]),bool(du[t][k]<drift_rate),d,i in liar,i in thief,policy,float(au[t][k]),t,r)
        for i,w in enumerate(wealth):
            if w>0:
                wealth[i]-=1;tot[i][16]+=1;r[6]+=1
                if wealth[i]==0:r[30]+=1;tot[i][13]+=1
        r[0]=sum(w>0 for w in wealth);r[1]=sum(wealth);r[2]=fund;r[3]=estate
        assert r[1]+fund+estate==prev+r[4]-r[5]-r[6]-r[7] and fund>=0
        assert r[0]==prev_alive-r[27]-r[30]
        assert r[8]==r[10]+r[11]+r[12] and r[14]==3*r[10] and r[15]==4*r[8] and r[16]==r[8]
        assert r[18]<=r[17] and r[19]<=r[10] and r[21]<=r[11] and r[20]<=r[12]
        assert r[28]+r[29]==r[27] and r[23]<=r[22]
        prev=r[1]+fund+estate;prev_alive=r[0];rows.append(r)
    for i in range(N):tot[i][0]=wealth[i]
    return np.array(rows,dtype=np.int32),np.array(tot,dtype=np.int32)
def batch(d):
    ctx=list(product(DRIFT,COMPS,POLICIES));envs=[environment(s) for s in SEEDS]
    # convert pairing arrays/uniforms once to lists, reducing repeated numpy scalar conversions
    envs=[tuple(a.tolist() for a in e) for e in envs]
    res=np.empty((len(ctx),len(SEEDS),ROUNDS,len(FIELDS)),dtype=np.int32)
    inds=np.empty((len(ctx),len(SEEDS),N,len(IFIELDS)),dtype=np.int32)
    for j,c in enumerate(ctx):
        for k,s in enumerate(SEEDS):
            res[j,k],inds[j,k]=trajectory(s,d,*c,envs[k])
    md=dict(distance=d,contexts=ctx,seed_ids=SEEDS,fields=FIELDS,individual_fields=IFIELDS,max_population=N,rounds=ROUNDS)
    path=ROOT/f'results_D{d}.npz'
    np.savez_compressed(path,metadata=json.dumps(md),results=res,individuals=inds,initial=np.stack([e[0] for e in envs]).astype(np.int16),rank=np.stack([e[1] for e in envs]).astype(np.int16),pairs=np.stack([e[2] for e in envs]).astype(np.int16),high=np.stack([e[3] for e in envs]).astype(np.int16),drift_u=np.stack([e[4] for e in envs]),audit_u=np.stack([e[5] for e in envs]))
    return f'D{d}: {len(ctx)*len(SEEDS)} trajectories, {len(ctx)*len(SEEDS)*ROUNDS} rounds, {path.stat().st_size} bytes'
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=3) as pool:
        for r in pool.map(batch,DIST):print(r,flush=True)
