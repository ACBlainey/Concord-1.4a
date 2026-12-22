import csv,json,hashlib
import numpy as np
from model070 import *
def write(name,rows):
    with open(ROOT/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def context(scope,c):
    r,u,b,p,full,retain=c
    return dict(scope=scope,error_rate=r,upkeep=u,birth_cost=b,policy=p,personal='full' if full else 'limited',common='retain' if retain else 'reset')
def ratio(x,y):return float(x.sum()/y.sum()) if y.sum()>0 else ''
draw=np.random.default_rng(1070).integers(0,len(SEEDS),(2000,len(SEEDS)))
out=[];generations=[];bootstrap=[];replayed=0
for scope in SCOPES:
    with np.load(ROOT/f'results_{scope}.npz',allow_pickle=False) as z:
        md=json.loads(str(z['metadata'])); a=z['results']; b=z['boundaries']; ctxs=[tuple(c) for c in md['contexts']]
        initial_sum=z['inputs'][:,0].sum(axis=1)
        assert hashlib.sha256(z['inputs'].tobytes()).hexdigest()==md['inputs_sha256']
        assert md['seed_ids']==list(SEEDS)
        metric={}
        for i,c in enumerate(ctxs):
            x,y=a[i],b[i];f=lambda k:x[:,:,FIELDS.index(k)].astype(np.int64);g=lambda k:y[:,:,BFIELDS.index(k)].astype(np.int64)
            np.testing.assert_array_equal(x[:,:,FIELDS.index('capacity')],z['capacity'])
            np.testing.assert_array_equal(x[:,:,FIELDS.index('mismatch')],z['u']<c[0])
            xx,yy=trajectory(SEEDS[0],scope,*c)
            np.testing.assert_array_equal(xx,x[0]);np.testing.assert_array_equal(yy,y[0]);replayed+=1
            wealth=f('wealth');alive=f('alive');births=g('births');pre=g('pre_personal')+g('pre_fund');post=g('post_personal')+g('post_fund')
            starts=np.column_stack((np.full(len(SEEDS),N),g('post_alive')))
            prealive=np.column_stack((np.full(len(SEEDS),N),alive[:,:-1]))
            priorwealth=np.column_stack((initial_sum,wealth[:,:-1]))
            priorfund=np.column_stack((np.zeros(len(SEEDS),dtype=int),f('fund')[:,:-1]))
            idx=np.arange(LENGTH,CYCLES,LENGTH)
            prealive[:,idx]=g('post_alive');priorwealth[:,idx]=post;priorfund[:,idx]=g('post_fund')
            assert np.all(alive==prealive-f('trip_deaths')-f('upkeep_deaths'))
            assert np.all(wealth==f('personal')+f('fund'))
            assert np.all(wealth==priorwealth+f('harvest')-f('travel')-f('maintenance')-f('fee'))
            assert np.all(f('fee')<=priorfund)
            assert np.all(f('fund')==priorfund-f('fee')+f('contribution'))
            assert np.all(f('capacity')==f('harvest')+f('external_loss')+f('end_stock'))
            assert np.all(g('pre_alive')==alive[:,idx-1])
            assert np.all(g('pre_personal')==f('personal')[:,idx-1]) and np.all(g('pre_fund')==f('fund')[:,idx-1])
            assert np.all(births==g('post_alive')) and np.all(births<=N) and np.all(births<=2*g('pre_alive'))
            assert np.all(g('birth_cost')==births*c[2])
            assert np.all(g('gift_total')==8*births)
            assert np.all(g('post_personal')==g('gift_total')+g('extra_inheritance'))
            assert np.all(pre==post+g('birth_cost')+g('retired_personal')+g('retired_fund'))
            assert np.all(g('retired_total')==(g('retired_personal')+g('retired_fund')).cumsum(axis=1))
            if c[4] is False: assert np.all(g('extra_inheritance')==0)
            if c[5] is False: assert np.all(g('post_fund')==0)
            else: assert np.all(g('pre_fund')==g('post_fund'))
            exposed=N+births.sum(axis=1);deaths=(f('trip_deaths')+f('upkeep_deaths')).sum(axis=1)
            assert np.all(exposed==deaths+g('pre_alive').sum(axis=1)+alive[:,-1])
            accounted=wealth[:,-1]+g('retired_total')[:,-1]
            assert np.all(accounted==initial_sum+(f('harvest')-f('travel')-f('maintenance')-f('fee')).sum(axis=1)-g('birth_cost').sum(axis=1))
            fields=dict(end_population=alive[:,-1],end_liquid_per_founder=wealth[:,-1]/N,end_personal_per_founder=f('personal')[:,-1]/N,
                end_fund_per_founder=f('fund')[:,-1]/N,end_operable_per_founder=wealth[:,-1]*(alive[:,-1]>0)/N,retired_per_founder=g('retired_total')[:,-1]/N,total_accounted_per_founder=accounted/N,
                extinct=(alive[:,-1]==0)*100,total_births=births.sum(axis=1),exposed=exposed,actual_deaths=deaths,formation_cost_per_founder=g('birth_cost').sum(axis=1)/N,
                newborn_assets_per_founder=g('post_personal').sum(axis=1)/N,total_scouts=f('funded').sum(axis=1),last_generation_scouts=f('funded')[:,-LENGTH:].sum(axis=1))
            metric[c]=fields
            row={**context(scope,c),**{k:float(v.mean()) for k,v in fields.items()}}
            row['death_pct_exposed']=100*ratio(deaths,exposed)
            row['mean_newborn_endowment']=ratio(g('post_personal'),births)
            row['gen8_start_population']=float(starts[:,-1].mean())
            out.append(row)
            for k in range(GENS):
                lo=k*LENGTH;hi=lo+LENGTH-1
                if k==0:
                    n=np.full(len(SEEDS),N); personal=initial_sum;common=np.zeros(len(SEEDS));locked=np.zeros(len(SEEDS))
                else:
                    n=g('post_alive')[:,k-1];personal=g('post_personal')[:,k-1];common=g('post_fund')[:,k-1];locked=g('retired_total')[:,k-1]
                gd=(f('trip_deaths')[:,lo:hi+1]+f('upkeep_deaths')[:,lo:hi+1]).sum(axis=1)
                distant=(f('distance')[:,lo:hi+1]>=8)
                generations.append({**context(scope,c),'generation':k+1,'start_population':float(n.mean()),'end_population':float(alive[:,hi].mean()),
                    'start_personal_per_founder':float(personal.mean()/N),'start_fund_per_founder':float(common.mean()/N),'start_personal_per_newborn':ratio(personal,n),
                    'end_liquid_per_founder':float(wealth[:,hi].mean()/N),'end_total_accounted_per_founder':float((wealth[:,hi]+locked).mean()/N),
                    'extinct_pct':100*float(np.mean(alive[:,hi]==0)),'death_pct_exposed':(100*ratio(gd,n) if n.sum() else ''),
                    'funded_far_pct':(100*ratio(f('funded')[:,lo:hi+1]*distant,distant) if distant.sum() else '')})
        for r,u,birth in product(RATES,UPKEEP,BIRTH_COST):
            pairs=[(('initial_only',True,False),('initial_only',False,False)),(('ledger',True,False),('ledger',False,False)),(('invest_far',False,True),('invest_far',False,False)),(('invest_far',True,True),('invest_far',True,False)),(('invest_far',True,True),('invest_far',False,True)),(('invest_far',True,True),('invest_far',False,False)),(('invest_far',True,True),('initial_only',True,False)),(('invest_far',True,True),('ledger',True,False))]
            for p,q in pairs:
                x,y=metric[(r,u,birth,*p)],metric[(r,u,birth,*q)]
                for k in ('end_population','end_liquid_per_founder'):
                    delta=x[k]-y[k];lo,hi=np.percentile(delta[draw].mean(axis=1),[2.5,97.5])
                    bootstrap.append({**context(scope,(r,u,birth,*p)),'comparator_policy':q[0],'comparator_personal':'full' if q[1] else 'limited','comparator_common':'retain' if q[2] else 'reset','metric':k,'paired_mean':float(delta.mean()),'lower':float(lo),'upper':float(hi),'seeds':len(SEEDS),'resamples':len(draw)})
write('outcomes070.csv',out);write('generations070.csv',generations);write('bootstrap070.csv',bootstrap)
print(f'{len(out)} contexts, {len(generations)} generation summaries, {len(bootstrap)} paired contrasts, {replayed} exact full trajectory + boundary replays, all accounting invariants passed')
