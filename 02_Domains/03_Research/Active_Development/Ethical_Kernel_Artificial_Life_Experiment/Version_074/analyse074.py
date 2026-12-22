import csv,json
import numpy as np
from model074 import *
def write(name,rows):
    with open(ROOT/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def context(d,c):return dict(distance=d,drift=c[0],mode=c[1],policy=c[2])
def ratio(a,b):return a.sum()/b.sum() if b.sum() else float('nan')
draw=np.random.default_rng(1074).integers(0,len(SEEDS),(2000,len(SEEDS)))
out=[];curves=[];boots=[];replay=0
for d in DIST:
    with np.load(ROOT/f'results_D{d}.npz',allow_pickle=False) as z:
        md=json.loads(str(z['metadata']));ctxs=[tuple(c) for c in md['contexts']]
        arr=[z[k] for k in ('results','individuals','extras','individual_extras','justice','individual_justice')]
        ini=z['initial'];rank=z['rank'];initial=ini.sum(axis=1)
        assert md['seed_ids']==list(SEEDS)
        saved=[z[k] for k in ('initial','rank','pairs','high','drift_u','audit_u','security_u')]
        for k,seed in enumerate(SEEDS):
            for aa,bb in zip(saved,environment(seed)):np.testing.assert_array_equal(aa[k],bb)
        poor=np.argsort(ini,axis=1,kind='stable')[:,:15];metric={}
        for n,c in enumerate(ctxs):
            v,p,x,y,j,k=[a[n] for a in arr]
            for aa,bb in zip(trajectory(SEEDS[0],d,*c),[a[n,0] for a in arr]):np.testing.assert_array_equal(aa,bb)
            replay+=1
            f=lambda s:v[:,:,FIELDS.index(s)].astype(np.int64)
            g=lambda s:x[:,:,XFIELDS.index(s)].astype(np.int64)
            h=lambda s:y[:,:,YFIELDS.index(s)].astype(np.int64)
            u=lambda s:p[:,:,IFIELDS.index(s)].astype(np.int64)
            a=lambda s:j[:,:,JFIELDS.index(s)].astype(np.int64)
            b=lambda s:k[:,:,KFIELDS.index(s)].astype(np.int64)
            S=lambda s:s.sum(axis=1)
            total=f('personal')+f('fund')+f('estate')+a('escrow')
            overhead=f('audit_cost')+a('security_cost')+a('case_cost')+a('aid_admin')+a('facility')
            prev=np.column_stack((initial,total[:,:-1]));prevfund=np.column_stack((np.full(len(SEEDS),4*N),f('fund')[:,:-1]));prev_esc=np.column_stack((np.zeros(len(SEEDS)),a('escrow')[:,:-1]))
            assert np.all(total==prev+f('harvest')-f('travel')-f('maintenance')-overhead)
            assert np.all(f('fund')==prevfund+f('fund_contribution')-f('audit_cost')-a('security_cost')-a('case_cost')-a('aid_admin')-a('custody_committed')-g('pool_paid'))
            assert np.all(a('escrow')==prev_esc+a('custody_committed')-a('care')-a('facility'))
            assert np.all(g('pool_paid')<=np.maximum(0,prevfund-32-a('security_cost')-a('aid_admin')))
            assert np.all(g('pool_demand')==g('pool_paid')+g('pool_unmet'))
            assert np.all(f('fund')>=0) and np.all(a('escrow')>=0)
            alive=f('alive'); prealive=np.column_stack((np.full(len(SEEDS),N),alive[:,:-1]))
            assert np.all(alive==prealive-f('trip_deaths')-f('maintenance_deaths'))
            assert np.all(S(u('wealth'))==f('personal')[:,-1]) and np.all(S(u('wealth')>0)==alive[:,-1])
            assert np.all(f('accepted')==f('productive')+f('stale_accepted'))
            assert np.all(f('lie_accepted')==0) and np.all(f('false_lie_flag')==0)
            assert np.all(a('attempted')==a('prevented')+g('theft_events'))
            assert np.all(a('cases_funded')==a('custody_started')+a('custody_fallback'))
            assert np.all(a('custody_active')==a('care'))
            assert np.all(S(b('care'))==S(a('care'))) and np.all(S(b('facility'))==S(a('facility')))
            assert np.all(S(b('custody_starts'))==S(a('custody_started'))) and np.all(S(b('custody_rounds'))==S(a('custody_active')))
            assert np.all(S(b('security_intercepted'))==S(a('prevented')))
            assert np.all(S(u('maintenance'))+S(b('care'))==S(f('maintenance')))
            assert np.all(S(u('theft'))==S(f('theft_units'))) and np.all(S(h('theft_lost'))==S(f('theft_units')))
            assert np.all(S(h('pool_received'))==S(g('pool_paid'))) 
            assert np.all(S(u('refund_paid'))==S(f('refund'))) and np.all(S(u('refund_received'))+S(u('estate_refund_received'))==S(f('refund')))
            for name in ('harvest','travel'):assert np.all(S(u(name))==S(f(name)))
            assert np.all(u('wealth')==ini-4+u('fees_received')-u('fees_paid')+u('harvest')-u('travel')-u('maintenance')+u('theft')-h('theft_lost')+h('pool_received')-u('refund_paid')+u('refund_received'))
            low=np.take_along_axis(u('wealth'),poor,axis=1);others=np.take_along_axis(u('wealth'),rank[:,12:],axis=1);marked=np.take_along_axis(u('wealth'),rank[:,:12],axis=1)
            m=dict(survival_pct=alive[:,-1]/N*100,operating_wealth=(f('personal')[:,-1]+f('fund')[:,-1])/N,accounted_wealth=total[:,-1]/N,poorest_survival_pct=(low>0).mean(axis=1)*100,others_wealth=others.mean(axis=1),marked_wealth=marked.mean(axis=1),poorest_wealth=low.mean(axis=1),
                   overhead=S(overhead),public_spend=S(overhead)+S(a('care'))+S(g('pool_paid')),public_commitments=S(overhead)+S(a('care'))+S(g('pool_paid'))+a('escrow')[:,-1],outstanding_escrow=a('escrow')[:,-1],fund=f('fund')[:,-1])
            for name in ('theft_units','refund','harvest','travel','maintenance','audit_cost','requested_audit','funded_audit','proven_theft','productive','blocked_positive','trip_deaths','maintenance_deaths','suspensions'):m[name]=S(f(name))
            for name in ('pool_paid','pool_recipients','pool_demand','need_opps','above_opps','theft_events','theft_need_events','theft_above_events'):m[name]=S(g(name))
            for name in JFIELDS:
                if name!='escrow':m[name]=S(a(name))
            metric[c]=m
            out.append({**context(d,c),**{name:float(values.mean()) for name,values in m.items()},'theft_per_100_productive':100*ratio(m['theft_events'],m['productive']),'attempts_per_100_productive':100*ratio(m['attempted'],m['productive']),'funded_audit_pct':100*ratio(m['funded_audit'],m['requested_audit']),'case_funded_pct':100*ratio(m['cases_funded'],m['cases_requested']),'security_funded_pct':100*ratio(m['security_funded'],m['security_requested'])})
            for t in range(ROUNDS):curves.append({**context(d,c),'round':t+1,'survival_pct':float(alive[:,t].mean()/N*100),'operating_wealth':float((f('personal')[:,t]+f('fund')[:,t]).mean()/N),'theft_events':float(g('theft_events')[:,t].mean()),'aid':float(g('pool_paid')[:,t].mean()),'overhead':float(overhead[:,t].mean()),'custody_active':float(a('custody_active')[:,t].mean())})
        for drift,mode in product(DRIFT,MODES):
            comparisons=[(p,'none') for p in POLICIES if p!='none']+[('aid_only','peer'),('aid_only','institution_low'),('aid_heavy','institution_high'),('aid_peer','peer'),('aid_institution_low','institution_low'),('aid_institution_high','institution_high')]
            for p,q in comparisons:
                m=metric[(drift,mode,p)];n=metric[(drift,mode,q)]
                for name in ('survival_pct','operating_wealth','poorest_survival_pct','theft_events','theft_units','overhead','public_spend','harvest'):
                    delta=m[name]-n[name];lo,hi=np.percentile(delta[draw].mean(axis=1),[2.5,97.5])
                    boots.append({**context(d,(drift,mode,p)),'comparator':q,'metric':name,'paired_mean':float(delta.mean()),'lower':float(lo),'upper':float(hi),'seeds':len(SEEDS),'resamples':len(draw)})
write('outcomes074.csv',out);write('curves074.csv',curves);write('bootstrap074.csv',boots)
print(f'{len(out)} contexts, {len(curves)} round summaries, {len(boots)} paired contrasts, {replay} fresh exact trajectory replays; checked all group, fund, escrow, individual, care and transfer balances')
