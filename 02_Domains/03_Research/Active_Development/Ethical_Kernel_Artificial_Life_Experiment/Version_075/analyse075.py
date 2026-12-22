import csv,json
import numpy as np
from model075 import *
def write(name,rows):
    with open(ROOT/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def context(regime,c):return dict(regime=regime,mode=c[0],policy=c[1])
def ratio(a,b):return a.sum()/b.sum() if b.sum() else float('nan')
draw=np.random.default_rng(1075).integers(0,len(SEEDS),(2000,len(SEEDS)))
out=[];curves=[];boots=[];segments=[];replay=0
for regime in REGIMES:
    with np.load(ROOT/f'results_{regime}.npz',allow_pickle=False) as z:
        md=json.loads(str(z['metadata']));ctxs=[tuple(c) for c in md['contexts']]
        arr=[z[k] for k in ('results','individuals','extras','individual_extras','justice','individual_justice','decisions')]
        ini=z['initial'];rank=z['rank'];initial=ini.sum(axis=1)
        assert md['seed_ids']==list(SEEDS)
        saved=[z[k] for k in ('initial','rank','pairs','high','drift_u','audit_u','security_u')]
        for k,seed in enumerate(SEEDS):
            for aa,bb in zip(saved,environment(seed)):np.testing.assert_array_equal(aa[k],bb)
        poor=np.argsort(ini,axis=1,kind='stable')[:,:15];metric={}
        for n,c in enumerate(ctxs):
            v,p,x,y,j,k,u_dec=[a[n] for a in arr]
            for aa,bb in zip(trajectory(SEEDS[0],regime,*c),[a[n,0] for a in arr]):np.testing.assert_array_equal(aa,bb)
            replay+=1
            f=lambda s:v[:,:,FIELDS.index(s)].astype(np.int64)
            g=lambda s:x[:,:,XFIELDS.index(s)].astype(np.int64)
            h=lambda s:y[:,:,YFIELDS.index(s)].astype(np.int64)
            u=lambda s:p[:,:,IFIELDS.index(s)].astype(np.int64)
            a=lambda s:j[:,:,JFIELDS.index(s)].astype(np.int64)
            b=lambda s:k[:,:,KFIELDS.index(s)].astype(np.int64)
            S=lambda s:s.sum(axis=1)
            e=lambda s:u_dec[:,:,DFIELDS.index(s)].astype(np.int64)
            mode,policy=c
            floor_expected=np.full((len(SEEDS),ROUNDS),32,dtype=int)
            q_expected=np.full_like(floor_expected,round(PARAMS[policy][2]*100))
            risk_expected=np.zeros_like(floor_expected)
            for t in range(ROUNDS):
                A=f('funded_audit')[:,max(0,t-5):t].sum(axis=1)
                C=f('proven_theft')[:,max(0,t-5):t].sum(axis=1)
                net=(f('harvest')-f('travel'))[:,max(0,t-4):t].sum(axis=1)
                maint=f('maintenance')[:,max(0,t-4):t].sum(axis=1)
                assert np.all(e('recent_funded')[:,t]==A) and np.all(e('recent_confirmed')[:,t]==C)
                assert np.all(e('recent_net')[:,t]==net) and np.all(e('recent_maintenance')[:,t]==maint)
                if policy.startswith('reserve_'):floor_expected[:,t]=64 if t==0 else np.where(net<maint,128,32)
                if 'adapt_' in policy:
                    high=(C>=2)|((C>=1)&(10*C>=A))
                    risk_expected[:,t]=np.where(high,3,np.where(A<5,1,2))
                    q_expected[:,t]=np.where(high,75,np.where(A<5,35,15))
                if policy.endswith('adapt_institution'):assert np.all((a('security_cost')[:,t]==0)|(risk_expected[:,t]==3))
                dist,drift=schedule(regime)[t]
                assert np.all(e('distance')[:,t]==dist) and np.all(e('drift_pct')[:,t]==round(100*drift))
                assert np.all(e('actual_mode')[:,t]==MOTIVE_ID[mode if mode!='shift20' else ('truth' if t<16 else 'fixed20')])
            assert np.array_equal(e('floor'),floor_expected) and np.array_equal(e('audit_pct'),q_expected) and np.array_equal(e('risk'),risk_expected)
            
            total=f('personal')+f('fund')+f('estate')+a('escrow')
            overhead=f('audit_cost')+a('security_cost')+a('case_cost')+a('aid_admin')+a('facility')
            prev=np.column_stack((initial,total[:,:-1]));prevfund=np.column_stack((np.full(len(SEEDS),4*N),f('fund')[:,:-1]));prev_esc=np.column_stack((np.zeros(len(SEEDS)),a('escrow')[:,:-1]))
            assert np.all(total==prev+f('harvest')-f('travel')-f('maintenance')-overhead)
            assert np.all(f('fund')==prevfund+f('fund_contribution')-f('audit_cost')-a('security_cost')-a('case_cost')-a('aid_admin')-a('custody_committed')-g('pool_paid'))
            assert np.all(a('escrow')==prev_esc+a('custody_committed')-a('care')-a('facility'))
            assert np.all(g('pool_paid')<=np.maximum(0,prevfund-e('floor')-a('security_cost')-a('aid_admin')))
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
            m.update(dict(high_rounds=S(e('risk')==3),low_rounds=S(e('risk')==2),unknown_rounds=S(e('risk')==1),
                reserve128_rounds=S(e('floor')==128),mean_audit_pct=e('audit_pct').mean(axis=1),
                actual_minus_confirmed=S(g('theft_events')-f('proven_theft'))))
            high_after=e('risk')[:,16:]==3
            m['never_high_after16']=(~high_after.any(axis=1))*1.
            m['first_high_after16_round']=np.where(high_after.any(axis=1),high_after.argmax(axis=1)+17,49)
            if mode=='shift20':assert not np.any(g('theft_events')[:,:16])
            metric[c]=m
            out.append({**context(regime,c),**{name:float(values.mean()) for name,values in m.items()},'theft_per_100_productive':100*ratio(m['theft_events'],m['productive']),'attempts_per_100_productive':100*ratio(m['attempted'],m['productive']),'funded_audit_pct':100*ratio(m['funded_audit'],m['requested_audit']),'case_funded_pct':100*ratio(m['cases_funded'],m['cases_requested']),'security_funded_pct':100*ratio(m['security_funded'],m['security_requested'])})
            for t in range(ROUNDS):curves.append({**context(regime,c),'round':t+1,'survival_pct':float(alive[:,t].mean()/N*100),'operating_wealth':float((f('personal')[:,t]+f('fund')[:,t]).mean()/N),'theft_events':float(g('theft_events')[:,t].mean()),'aid':float(g('pool_paid')[:,t].mean()),'overhead':float(overhead[:,t].mean()),'custody_active':float(a('custody_active')[:,t].mean()),'mean_audit_pct':float(e('audit_pct')[:,t].mean()),'high_pct':float((e('risk')[:,t]==3).mean()*100),'floor128_pct':float((e('floor')[:,t]==128).mean()*100),'common_fund':float(f('fund')[:,t].mean())})
            for phase in range(3):
                sl=slice(16*phase,16*(phase+1));end=16*(phase+1)-1
                segments.append({**context(regime,c),'phase':phase+1,'start_round':16*phase+1,'end_round':end+1,
                    'survival_pct':float(alive[:,end].mean()/N*100),'operating_wealth':float((f('personal')[:,end]+f('fund')[:,end]).mean()/N),
                    'theft_events':float(g('theft_events')[:,sl].sum(axis=1).mean()),'confirmed':float(f('proven_theft')[:,sl].sum(axis=1).mean()),
                    'theft_per_100_productive':100*ratio(g('theft_events')[:,sl],f('productive')[:,sl]),
                    'productive':float(f('productive')[:,sl].sum(axis=1).mean()),'overhead':float(overhead[:,sl].sum(axis=1).mean()),
                    'aid':float(g('pool_paid')[:,sl].sum(axis=1).mean()),'mean_audit_pct':float(e('audit_pct')[:,sl].mean()),
                    'high_pct':float((e('risk')[:,sl]==3).mean()*100),'floor128_pct':float((e('floor')[:,sl]==128).mean()*100),
                    'harvest':float(f('harvest')[:,sl].sum(axis=1).mean()),'end_fund':float(f('fund')[:,end].mean())})
        for mode in MODES:
            comparisons=[(p,'none') for p in POLICIES if p!='none']+[
                ('reserve_aid','aid_only'),('reserve_aid_peer','aid_peer'),('aid_adapt_peer','aid_peer'),('aid_adapt_peer','aid_light_peer'),
                ('reserve_aid_adapt_peer','aid_adapt_peer'),('reserve_aid_adapt_institution','aid_adapt_institution'),
                ('aid_adapt_institution','aid_institution_low'),('reserve_aid_adapt_peer','aid_only'),('reserve_aid_adapt_institution','aid_only'),
                ('aid_light_peer','aid_peer'),('aid_adapt_institution','aid_only')]
            for p,q in comparisons:
                m=metric[(mode,p)];n=metric[(mode,q)]
                for name in ('survival_pct','operating_wealth','poorest_survival_pct','theft_events','theft_units','overhead','public_spend','harvest'):
                    delta=m[name]-n[name];lo,hi=np.percentile(delta[draw].mean(axis=1),[2.5,97.5])
                    boots.append({**context(regime,(mode,p)),'comparator':q,'metric':name,'paired_mean':float(delta.mean()),'lower':float(lo),'upper':float(hi),'seeds':len(SEEDS),'resamples':len(draw)})
write('outcomes075.csv',out);write('curves075.csv',curves);write('bootstrap075.csv',boots);write('segments075.csv',segments)
print(f'{len(out)} contexts, {len(curves)} round summaries, {len(boots)} paired contrasts, {replay} fresh exact trajectory replays; checked all group, fund, escrow, individual, care and transfer balances; independently reconstructed all per-round decisions')
