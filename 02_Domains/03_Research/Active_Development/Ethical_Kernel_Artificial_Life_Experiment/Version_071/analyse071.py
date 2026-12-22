import csv,json,hashlib
import numpy as np
from model071 import *
def write(name,rows):
    with open(ROOT/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def ratio(x,y):return float(x.sum()/y.sum()) if y.sum()>0 else ''
def context(scope,c):
    return dict(scope=scope,error_rate=c[0],birth_cost=c[1],personal='full' if c[2] else 'limited',policy=c[3])
draw=np.random.default_rng(1071).integers(0,len(SEEDS),(2000,len(SEEDS)))
out=[];gens=[];boots=[];replayed=0
for scope in SCOPES:
    with np.load(ROOT/f'results_{scope}.npz',allow_pickle=False) as z:
        md=json.loads(str(z['metadata']));ctxs=[tuple(c) for c in md['contexts']]
        a=z['results'];b=z['boundaries'];cg=z['cycle_grants'];bg=z['boundary_grants'];ini=z['inputs'][:,0].sum(axis=1)
        assert md['seed_ids']==list(SEEDS) and md['inputs_sha256']==hashlib.sha256(z['inputs'].tobytes()).hexdigest()
        metric={}
        for i,c in enumerate(ctxs):
            x,y,v,w=a[i],b[i],cg[i],bg[i]; f=lambda k:x[:,:,FIELDS.index(k)].astype(np.int64);g=lambda k:y[:,:,BFIELDS.index(k)].astype(np.int64)
            q=lambda k:v[:,:,GFIELDS.index(k)].astype(np.int64);h=lambda k:w[:,:,GFIELDS.index(k)].astype(np.int64)
            for p,r in zip(trajectory(SEEDS[0],scope,*c),(x[0],y[0],v[0],w[0])):np.testing.assert_array_equal(p,r)
            replayed+=1
            np.testing.assert_array_equal(x[:,:,FIELDS.index('capacity')],z['capacity'])
            np.testing.assert_array_equal(x[:,:,FIELDS.index('mismatch')],z['u']<c[0])
            for j in (q,h):
                assert np.all(j('paid')==np.minimum(j('demand'),np.maximum(0,j('pre_fund')-j('floor'))))
                assert np.all(j('post_fund')==j('pre_fund')-j('paid'))
                assert np.all(j('paid')+j('unmet')==j('demand'))
                assert np.all(j('fully_funded')<=j('recipients')) and np.all(j('recipients')<=j('eligible'))
                assert np.all(j('post_fund')>=np.minimum(j('pre_fund'),j('floor')))
            alive=f('alive');wealth=f('wealth');births=g('births');idx=np.arange(LENGTH,CYCLES,LENGTH)
            pre_alive=np.column_stack((np.full(len(SEEDS),N),alive[:,:-1]))
            prev=np.column_stack((ini,wealth[:,:-1]))
            prev_person=np.column_stack((ini,f('personal')[:,:-1]))
            prev_fund=np.column_stack((np.zeros(len(SEEDS),dtype=int),f('fund')[:,:-1]))
            pre_alive[:,idx]=g('post_alive');prev[:,idx]=g('post_personal')+g('post_fund')
            prev_person[:,idx]=g('post_personal');prev_fund[:,idx]=g('post_fund')
            assert np.all((h('target')==0)|(h('pre_fund')==g('post_fund')))
            bound_paid=np.zeros_like(prev);bound_paid[:,idx]=h('paid')
            assert np.all((q('target')==0)|(q('pre_fund')==prev_fund-bound_paid))
            paid=q('paid')+bound_paid
            assert np.all(alive==pre_alive-f('trip_deaths')-f('upkeep_deaths'))
            assert np.all(wealth==f('personal')+f('fund'))
            assert np.all(wealth==prev+f('harvest')-f('travel')-f('maintenance')-f('fee'))
            assert np.all(f('fee')<=prev_fund-paid)
            assert np.all(f('fund')==prev_fund-paid-f('fee')+f('contribution'))
            assert np.all(f('personal')==prev_person+paid+f('harvest')-f('travel')-f('maintenance')-f('contribution'))
            assert np.all(f('capacity')==f('harvest')+f('external_loss')+f('end_stock'))
            assert np.all(g('pre_alive')==alive[:,idx-1])
            assert np.all(g('pre_personal')==f('personal')[:,idx-1]) and np.all(g('pre_fund')==f('fund')[:,idx-1])
            assert np.all(births==g('post_alive')) and np.all(births<=N) and np.all(births<=2*g('pre_alive'))
            assert np.all(g('birth_cost')==births*c[1]) and np.all(g('gift_total')==births*8)
            assert np.all(g('post_personal')==g('gift_total')+g('extra_inheritance'))
            assert np.all(g('pre_personal')+g('pre_fund')==g('post_personal')+g('post_fund')+g('birth_cost')+g('retired_personal')+g('retired_fund'))
            assert np.all(g('retired_total')==(g('retired_personal')+g('retired_fund')).cumsum(axis=1))
            assert np.all(g('retired_fund')==0)
            if not c[2]:assert np.all(g('extra_inheritance')==0)
            exposed=N+births.sum(axis=1)
            tripdeaths=f('trip_deaths').sum(axis=1);updeaths=f('upkeep_deaths').sum(axis=1)
            assert np.all(exposed==tripdeaths+updeaths+g('pre_alive').sum(axis=1)+alive[:,-1])
            accounted=wealth[:,-1]+g('retired_total')[:,-1]
            assert np.all(accounted==ini+(f('harvest')-f('travel')-f('maintenance')-f('fee')).sum(axis=1)-g('birth_cost').sum(axis=1))
            demand=q('demand').sum(axis=1)+h('demand').sum(axis=1)
            paid_total=paid.sum(axis=1);recip=q('recipients').sum(axis=1)+h('recipients').sum(axis=1)
            fully=q('fully_funded').sum(axis=1)+h('fully_funded').sum(axis=1)
            far=f('distance')>=8
            m=dict(end_population=alive[:,-1],end_liquid_per_founder=wealth[:,-1]/N,end_personal_per_founder=f('personal')[:,-1]/N,end_fund_per_founder=f('fund')[:,-1]/N,
                retired_per_founder=g('retired_total')[:,-1]/N,all_accounted_per_founder=accounted/N,operable_per_founder=wealth[:,-1]*(alive[:,-1]>0)/N,
                extinct=(alive[:,-1]==0)*100,total_births=births.sum(axis=1),exposed=exposed,trip_deaths=tripdeaths,upkeep_deaths=updeaths,
                formation_cost_per_founder=g('birth_cost').sum(axis=1)/N,scout_fee_per_founder=f('fee').sum(axis=1)/N,paid_per_founder=paid_total/N,recipients=recip,fully_funded=fully,
                far_net_per_founder=((f('harvest')-f('travel')-f('fee'))*far).sum(axis=1)/N)
            metric[c]=m
            row={**context(scope,c),**{k:float(value.mean()) for k,value in m.items()}}
            row['demand_met_pct']=100*ratio(paid_total,demand) if demand.sum() else ''
            row['trip_death_pct']=100*ratio(tripdeaths,exposed);row['upkeep_death_pct']=100*ratio(updeaths,exposed)
            row['far_scout_pct']=100*ratio(f('funded')*far,far) if far.sum() else ''
            active_far=far & (pre_alive>0)
            row['active_far_scout_pct']=100*ratio(f('funded')*active_far,active_far) if active_far.sum() else ''
            row['newborn_endowment_incl_boundary_grant']=ratio(g('post_personal')+h('paid'),births)
            out.append(row)
            for k in range(GENS):
                lo=k*LENGTH;hi=lo+LENGTH
                active=pre_alive[:,lo];gfar=far[:,lo:hi];activefar=gfar & (pre_alive[:,lo:hi]>0)
                gens.append({**context(scope,c),'generation':k+1,'start_population':float(active.mean()),'end_population':float(alive[:,hi-1].mean()),
                    'end_wealth_per_founder':float(wealth[:,hi-1].mean()/N),'end_personal_per_founder':float(f('personal')[:,hi-1].mean()/N),'end_fund_per_founder':float(f('fund')[:,hi-1].mean()/N),
                    'grants_per_founder':float(paid[:,lo:hi].sum(axis=1).mean()/N),'far_scout_pct':100*ratio(f('funded')[:,lo:hi]*gfar,gfar) if gfar.sum() else '',
                    'active_far_scout_pct':100*ratio(f('funded')[:,lo:hi]*activefar,activefar) if activefar.sum() else '',
                    'extinct_pct':100*float(np.mean(alive[:,hi-1]==0))})
        for r,cost,full in product(RATES,COSTS,FULL):
            pairs=[(p,'verify') for p in POLICIES if p!='verify']+[('adaptive_32','adaptive_0'),('adaptive_128','adaptive_32'),('newborn33_32','newborn33_0'),('newborn17_0','newborn9_0'),('newborn33_0','newborn17_0'),('adaptive_0','passive_adaptive_0'),('passive_adaptive_0','passive')]
            for p,qpol in pairs:
                for k in ('end_population','end_liquid_per_founder'):
                    delta=metric[(r,cost,full,p)][k]-metric[(r,cost,full,qpol)][k]
                    lo,hi=np.percentile(delta[draw].mean(axis=1),[2.5,97.5])
                    boots.append({**context(scope,(r,cost,full,p)),'comparator':qpol,'metric':k,'paired_mean':float(delta.mean()),'lower':float(lo),'upper':float(hi),'seeds':len(SEEDS),'resamples':len(draw)})
write('outcomes071.csv',out);write('generations071.csv',gens);write('bootstrap071.csv',boots)
print(f'{len(out)} contexts, {len(gens)} generation summaries, {len(boots)} paired contrasts, {replayed} exact full replays, all resource, fund, grant and demographic accounting checks passed')
