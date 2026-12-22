"""Abstract accounting for early support and resource-intensive responses."""
from pathlib import Path
from itertools import product
from concurrent.futures import ProcessPoolExecutor
import json
import numpy as np
from model073_reference import N,ROUNDS,PAIRS,FIELDS,IFIELDS,XFIELDS,YFIELDS,environment as parent_environment,pool,take_amount
ROOT=Path(__file__).resolve().parent
DIST=(2,8,16); DRIFT=(0.,.4); MODES=('truth','fixed20','need20','need100')
POLICIES=('none','aid_only','aid_heavy','peer','aid_peer','institution_low','aid_institution_low','institution_high','aid_institution_high')
SEEDS=tuple(range(4101,4165)); T=16
# admin, security, audit probability, audit price, case price, facility cost
PARAMS={'none':(0,0,0,0,0,0),'aid_only':(1,0,0,0,0,0),'aid_heavy':(4,0,0,0,0,0),'peer':(0,0,.75,1,0,0),'aid_peer':(1,0,.75,1,0,0),'institution_low':(0,2,.75,1,2,1),'aid_institution_low':(1,2,.75,1,2,1),'institution_high':(0,6,.75,4,8,3),'aid_institution_high':(4,6,.75,4,8,3)}
JFIELDS=('security_cost','security_funded','aid_admin','case_cost','cases_requested','cases_funded','custody_committed','custody_started','custody_fallback','custody_active','care','facility','escrow','custody_blocked','custody_blocked_positive','attempted','prevented','prevented_units','security_requested','aid_requested','aid_funded')
KFIELDS=('care','facility','custody_rounds','custody_starts','custody_blocks','security_intercepted')
def environment(seed):
    return (*parent_environment(seed),np.random.default_rng(seed+400000).random((ROUNDS,PAIRS)))
def trajectory(seed,d,drift_rate,mode,policy,env=None):
    ini,rank,pairs,highs,du,au,su=environment(seed) if env is None else env
    admin,security,q,cost,case,facility=PARAMS[policy]
    wealth=[int(w)-4 for w in ini]; fund=4*N; estate=0; block=[0]*N; release=[0]*N; escrow=[0]*N
    marked=set(map(int,rank[:12]))
    tot=[[0]*len(IFIELDS) for _ in range(N)]; y=[[0]*len(YFIELDS) for _ in range(N)]; k_ind=[[0]*len(KFIELDS) for _ in range(N)]
    rows=[]; extras=[]; justice=[]; prev=sum(wealth)+fund; prev_alive=N
    for t in range(ROUNDS):
        r=[0]*len(FIELDS); x=[0]*len(XFIELDS); z=[0]*len(JFIELDS)
        oldfund=fund; oldescrow=sum(escrow)
        active=[t<release[i] for i in range(N)]
        assert all(not a or (wealth[i]>0 and escrow[i]>=1+facility) for i,a in enumerate(active))
        z[9]=sum(active)
        if security and sum(w>0 and not active[i] for i,w in enumerate(wealth))>=2:
            z[18]=1
            if fund>=security:fund-=security;z[0]=security;z[1]=1
        if admin:
            order=[int(i) for pair in pairs[t] for i in pair if not active[int(i)]]
            eligible=any(0<wealth[i]<T for i in order)
            if eligible:z[19]=1
            if eligible and fund>32+admin:fund-=admin;z[2]=admin;z[20]=1
            # if administration cannot be funded, report demand without transferring
            if z[20]:fund=pool(wealth,fund,T,order,y,x)
            else:
                x[16]=x[17]=sum(0<w<T for w in wealth)
                x[14]=x[15]=sum(min(8,T-wealth[i]) for i in order if 0<wealth[i]<T)
        else:x[16]=x[17]=sum(0<w<T for w in wealth)
        for k in range(PAIRS):
            i,j=map(int,pairs[t][k]); high=bool(highs[t][k]); stale=bool(du[t][k]<drift_rate)
            if wealth[i]<=0 or wealth[j]<=0:continue
            actual=48 if high and not stale else 0
            if active[i] or active[j]:
                z[13]+=1;z[14]+=int(actual>0 and wealth[j]>4+d)
                for n in (i,j):
                    if active[n]:k_ind[n][4]+=1
                continue
            if t<block[i]:
                r[25]+=1;tot[i][8]+=1;r[26]+=int(actual>0 and wealth[j]>4+d);continue
            if not high:r[9]+=1;continue
            tot[i][17]+=1
            if wealth[j]<=4+d:continue
            r[8]+=1;r[15]+=4;r[16]+=1;fund+=1
            wealth[i]+=3;wealth[j]-=4;tot[i][1]+=3;tot[j][4]+=4;tot[j][11]+=1
            if stale:r[11]+=1
            wealth[j]-=d;wealth[j]+=actual
            ret=min(d,wealth[j]);wealth[j]-=ret; travel=d+ret
            r[4]+=actual;r[5]+=travel;tot[j][14]+=actual;tot[j][15]+=travel
            if stale:r[32]+=4+travel
            if wealth[j]==0:r[27]+=1;tot[j][12]+=1;r[29]+=1
            stolen=0
            if actual>0:
                r[12]+=1;need=wealth[i]<T
                if wealth[j]>1:x[0 if need else 1]+=1
                can_take=mode=='need100' or (i in marked and mode in ('fixed20','need20'))
                if can_take and wealth[j]>0:
                    stolen=take_amount(wealth[i],wealth[j],actual,T,fixed=mode=='fixed20')
                    if stolen:
                        z[15]+=1
                        if z[1] and su[t][k]<.25:
                            z[16]+=1;z[17]+=stolen;k_ind[i][5]+=1;stolen=0
                        else:
                            rec_before=wealth[i];don_before=wealth[j]
                            x[2]+=1;x[3 if rec_before<T else 4]+=1;x[5 if rec_before<T else 6]+=stolen
                            x[18]+=rec_before;x[19]+=don_before
                            wealth[i]+=stolen;wealth[j]-=stolen;r[13]+=stolen;tot[i][3]+=stolen
                            y[j][3]+=stolen;y[i][5]+=1;y[j][6]+=1
                            x[20]+=wealth[j];x[7]+=int(don_before>=T and wealth[j]<T)
                            x[11]+=int(rec_before<T and wealth[i]>=T)
            if au[t][k]<q:
                r[17]+=1
                if fund>=cost:
                    fund-=cost;r[18]+=1;r[7]+=cost
                    if stolen>0:
                        r[20]+=1;tot[i][9]+=1
                        if case:
                            z[4]+=1
                            if fund<case:continue
                            fund-=case;z[3]+=case;z[5]+=1
                        pay=min(stolen,max(0,wealth[i]-1));wealth[i]-=pay;tot[i][5]+=pay;r[22]+=pay
                        if wealth[j]>0:wealth[j]+=pay;tot[j][6]+=pay
                        else:estate+=pay;tot[j][7]+=pay;r[23]+=pay
                        if case and wealth[i]>1 and fund>=4*(1+facility):
                            assert not active[i] and escrow[i]==0
                            charge=4*(1+facility);fund-=charge;escrow[i]=charge;release[i]=t+5
                            z[6]+=charge;z[7]+=1;k_ind[i][3]+=1
                        else:
                            if case:z[8]+=1
                            block[i]=t+5;r[24]+=1
        for i,w in enumerate(wealth):
            if active[i]:
                escrow[i]-=1+facility;z[10]+=1;z[11]+=facility;k_ind[i][0]+=1;k_ind[i][1]+=facility;k_ind[i][2]+=1;r[6]+=1
            elif w>0:
                wealth[i]-=1;tot[i][16]+=1;r[6]+=1
                if wealth[i]==0:r[30]+=1;tot[i][13]+=1
        r[0]=sum(w>0 for w in wealth);r[1]=sum(wealth);r[2]=fund;r[3]=estate;z[12]=sum(escrow)
        assert r[1]+fund+estate+z[12]==prev+r[4]-r[5]-r[6]-r[7]-z[0]-z[2]-z[3]-z[11]
        assert fund==oldfund-z[0]-z[2]-z[3]-z[6]-x[12]+r[16]-r[7] and fund>=0
        assert z[12]==oldescrow+z[6]-z[10]-z[11] and all(e>=0 for e in escrow)
        assert r[0]==prev_alive-r[27]-r[30]
        assert r[8]==r[11]+r[12] and r[15]==4*r[8] and r[16]==r[8]
        assert r[18]<=r[17] and r[20]<=x[2] and r[29]==r[27]
        assert x[2]==x[3]+x[4] and r[13]==x[5]+x[6] and x[14]==x[12]+x[15]
        assert z[15]==z[16]+x[2] and z[5]==z[7]+z[8] and z[5]<=z[4] and z[9]==z[10]
        prev=r[1]+fund+estate+z[12];prev_alive=r[0];rows.append(r);extras.append(x);justice.append(z)
    for i in range(N):tot[i][0]=wealth[i]
    return tuple(np.array(v,dtype=np.int32) for v in (rows,tot,extras,y,justice,k_ind))
def batch(d):
    ctx=list(product(DRIFT,MODES,POLICIES)); envs=[tuple(a.tolist() for a in environment(s)) for s in SEEDS]
    fields=(FIELDS,IFIELDS,XFIELDS,YFIELDS,JFIELDS,KFIELDS)
    sizes=(ROUNDS,N,ROUNDS,N,ROUNDS,N)
    arrays=[np.empty((len(ctx),len(SEEDS),n,len(f)),dtype=np.int32) for n,f in zip(sizes,fields)]
    for j,c in enumerate(ctx):
        for k,s in enumerate(SEEDS):
            for a,v in zip(arrays,trajectory(s,d,*c,envs[k])):a[j,k]=v
    md=dict(distance=d,contexts=ctx,seed_ids=SEEDS,fields=FIELDS,individual_fields=IFIELDS,extra_fields=XFIELDS,individual_extra_fields=YFIELDS,justice_fields=JFIELDS,individual_justice_fields=KFIELDS,max_population=N,rounds=ROUNDS)
    path=ROOT/f'results_D{d}.npz'
    np.savez_compressed(path,metadata=json.dumps(md),results=arrays[0],individuals=arrays[1],extras=arrays[2],individual_extras=arrays[3],justice=arrays[4],individual_justice=arrays[5],initial=np.stack([e[0] for e in envs]).astype(np.int16),rank=np.stack([e[1] for e in envs]).astype(np.int16),pairs=np.stack([e[2] for e in envs]).astype(np.int16),high=np.stack([e[3] for e in envs]).astype(np.int16),drift_u=np.stack([e[4] for e in envs]),audit_u=np.stack([e[5] for e in envs]),security_u=np.stack([e[6] for e in envs]))
    return f'D{d}: {len(ctx)*len(SEEDS)} trajectories, {len(ctx)*len(SEEDS)*ROUNDS} rounds, {path.stat().st_size} bytes'
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=3) as p:
        for r in p.map(batch,DIST):print(r,flush=True)
