import csv,json
import numpy as np
from model076 import *
def write(name,rows):
    with open(ROOT/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def context(regime,c):return dict(regime=regime,safety_price=c[0],duration=c[1],arm=c[2])
def ratio(a,b):return float(a.sum()/b.sum()) if b.sum() else float('nan')
draw=np.random.default_rng(1076).integers(0,len(SEEDS),(2000,len(SEEDS)))
out=[];curves=[];boots=[];replay=0
for regime in EXPERIMENT_REGIMES:
    with np.load(ROOT/f'results_{regime}.npz',allow_pickle=False) as z:
        md=json.loads(str(z['metadata']));ctxs=[tuple(c) for c in md['contexts']]
        arr=[z[k] for k in ('results','individuals','extras','individual_extras','justice','individual_justice','decisions','harm','individual_harm')]
        ini=z['initial'];rank=z['rank'];gr=z['guard_rank'];ar=z['override_rank'];tol=z['tolerance'];initial=ini.sum(axis=1)
        assert md['seed_ids']==list(SEEDS)
        saved=[z[k] for k in ('initial','rank','pairs','high','drift_u','audit_u','security_u','guard_rank','override_rank','tolerance','highrisk_u','harm_u')]
        for k,seed in enumerate(SEEDS):
            for aa,bb in zip(saved,environment(seed)):np.testing.assert_array_equal(aa[k],bb)
        poor=np.argsort(ini,axis=1,kind='stable')[:,:15];metric={}
        ref_index=ctxs.index((1,2,'risk_off'))
        for n,c in enumerate(ctxs):
            price,L,arm=c;v,p,x,y,j,k,dec,har,ih=[a[n] for a in arr]
            for aa,bb in zip(trajectory(SEEDS[0],regime,'truth','aid_only',arm,price,L),[a[n,0] for a in arr]):np.testing.assert_array_equal(aa,bb)
            replay+=1
            f=lambda s:v[:,:,FIELDS.index(s)].astype(np.int64)
            g=lambda s:x[:,:,XFIELDS.index(s)].astype(np.int64)
            h=lambda s:y[:,:,YFIELDS.index(s)].astype(np.int64)
            u=lambda s:p[:,:,IFIELDS.index(s)].astype(np.int64)
            a=lambda s:j[:,:,JFIELDS.index(s)].astype(np.int64)
            b=lambda s:k[:,:,KFIELDS.index(s)].astype(np.int64)
            e=lambda s:har[:,:,HFIELDS.index(s)].astype(np.int64)
            l=lambda s:ih[:,:,LFIELDS.index(s)].astype(np.int64)
            S=lambda s:s.sum(axis=1)
            total=f('personal')+f('fund')+f('estate')+a('escrow')
            overhead=f('audit_cost')+a('security_cost')+a('case_cost')+a('aid_admin')+a('facility')+e('safety_cost')
            prev=np.column_stack((initial,total[:,:-1]));prevfund=np.column_stack((np.full(len(SEEDS),4*N),f('fund')[:,:-1]))
            assert np.all(total==prev+f('harvest')-f('travel')-f('maintenance')-overhead)
            assert np.all(f('fund')==prevfund+f('fund_contribution')-a('aid_admin')-g('pool_paid'))
            assert np.all(g('pool_paid')<=np.maximum(0,prevfund-32-a('aid_admin')))
            assert np.all(g('pool_demand')==g('pool_paid')+g('pool_unmet'))
            assert np.all(f('fund')>=0) and not np.any(a('escrow')) and not np.any(k)
            alive=f('alive'); prealive=np.column_stack((np.full(len(SEEDS),N),alive[:,:-1]))
            assert np.all(alive==prealive-f('trip_deaths')-f('maintenance_deaths'))
            assert np.all(S(u('wealth'))==f('personal')[:,-1]) and np.all(S(u('wealth')>0)==alive[:,-1])
            assert np.all(f('accepted')==f('productive')+f('stale_accepted'))
            assert not np.any(f('lie_accepted')) and not np.any(f('theft_units')) and not np.any(f('audit_cost')) 
            assert np.all(S(u('maintenance'))==S(f('maintenance')))
            assert np.all(S(h('pool_received'))==S(g('pool_paid')))
            for name in ('harvest','travel'):assert np.all(S(u(name))==S(f(name)))
            assert np.all(u('wealth')==ini-4+u('fees_received')-u('fees_paid')+u('harvest')-u('travel')-u('maintenance')+h('pool_received')-l('safety_paid'))
            assert np.all(e('offers')==e('willing')+e('refusals'))
            assert np.all(e('refusals')==e('honored')+e('overridden')+e('banned_refusal'))
            assert np.all(e('executed')==e('willing')-e('banned_willing')+e('overridden'))
            assert np.all(e('executed')==e('guarded')+e('unguarded_high')+e('low_executed'))
            assert np.all(e('exposures')==e('guarded_exposure')+e('unguarded_exposure')+e('low_exposure'))
            assert np.all(e('harm')==e('avoidable_draw')+e('residual_draw')) and np.all(e('harm')==e('harm_overridden')+e('harm_willing'))
            assert np.all(e('harm')<=e('exposures')) and np.all(e('safety_cost')==price*e('guarded'))
            for name,other in [('offers','offers'),('willing','willing'),('refusals','refusals'),('honored','honored'),('overridden','overridden'),('banned_willing','banned_willing'),('banned_refusal','banned_refusal'),('executed','executed'),('exposures','exposures'),('harm','harm'),('avoidable_draw','avoidable_draw'),('harm_overridden','harm_overridden'),('recovery_rounds','recover_active'),('safety_paid','safety_cost'),('provided_guard','guarded'),('provided_unguarded','unguarded_high'),('overrode','overridden'),('trip_death_override','trip_death_override'),('recovery_maintenance','recovery_maintenance')]:
                assert np.all(S(l(name))==S(e(other)))
            assert np.all(l('recovery_rounds')<=L*l('harm'))
            assert np.all(e('recover_active')==e('recovery_maintenance'))
            if arm=='risk_off':
                assert not np.any(har) and not np.any(ih)
                for raw in arr:np.testing.assert_array_equal(raw[n],raw[ref_index])
            else:
                assert np.all(e('executed')==f('accepted')) and np.all(e('exposures')==f('accepted')-f('trip_deaths'))
            if arm.startswith('s0_'):assert not np.any(e('unguarded_high')) and not np.any(e('avoidable_draw'))
            if arm.endswith('_a0'):assert not np.any(e('overridden'))
            if arm=='blanket_high_ban':assert not np.any(e('guarded')) and not np.any(e('unguarded_high')) and not np.any(e('overridden'))
            wealth=u('wealth');low=np.take_along_axis(wealth,poor,axis=1)
            m=dict(survival_pct=alive[:,-1]/N*100,operating_wealth=(f('personal')[:,-1]+f('fund')[:,-1])/N,poorest_survival_pct=(low>0).mean(axis=1)*100,
                   overhead=S(overhead),fund=f('fund')[:,-1],wealth_first12_guard_rank=np.take_along_axis(wealth,gr[:,:12],axis=1).mean(axis=1),
                   wealth_other48_guard_rank=np.take_along_axis(wealth,gr[:,12:],axis=1).mean(axis=1),
                   wealth_first12_override_rank=np.take_along_axis(wealth,ar[:,:12],axis=1).mean(axis=1),
                   wealth_other48_override_rank=np.take_along_axis(wealth,ar[:,12:],axis=1).mean(axis=1))
            for tolerance in (2,10,30):
                mask=tol==tolerance
                m[f'survival_tol{tolerance}']=((wealth>0)*mask).sum(axis=1)/20*100
                m[f'wealth_tol{tolerance}']=(wealth*mask).sum(axis=1)/20
                m[f'harm_tol{tolerance}']=(l('harm')*mask).sum(axis=1)
                m[f'override_tol{tolerance}']=(l('overridden')*mask).sum(axis=1)
            for name in ('harvest','travel','maintenance','productive','accepted','trip_deaths','maintenance_deaths'):m[name]=S(f(name))
            for name in ('pool_paid','pool_recipients','pool_demand'):m[name]=S(g(name))
            for name in HFIELDS:m[name]=S(e(name))
            metric[c]=m
            out.append({**context(regime,c),**{name:float(values.mean()) for name,values in m.items()},
                        'harm_per_100_exposures':100*ratio(m['harm'],m['exposures']),
                        'override_pct_offers':100*ratio(m['overridden'],m['offers']),
                        'override_pct_refusals':100*ratio(m['overridden'],m['refusals']),
                        'refusals_pct_offers':100*ratio(m['refusals'],m['offers'])})
            for t in range(ROUNDS):curves.append({**context(regime,c),'round':t+1,'survival_pct':float(alive[:,t].mean()/N*100),'operating_wealth':float((f('personal')[:,t]+f('fund')[:,t]).mean()/N),'harvest':float(f('harvest')[:,t].mean()),'harm':float(e('harm')[:,t].mean()),'overridden':float(e('overridden')[:,t].mean()),'recovering':float(e('recover_active')[:,t].mean()),'safety_cost':float(e('safety_cost')[:,t].mean())})
        for c,L in product(COSTS,DURATIONS):
            pairs=[(arm,'risk_off') for arm in ARMS if arm!='risk_off']+[(arm,'s0_a0') for arm in ARMS if arm not in ('risk_off','s0_a0')]
            pairs += [(f's{s}_a{a}',f's{s}_a0') for s,a in product((0,20,100),(20,100))]
            pairs += [(f's{s}_a{a}',f's0_a{a}') for s,a in product((20,100),(0,20,100))]
            pairs=list(dict.fromkeys(pairs))
            for p,q in pairs:
                m=metric[(c,L,p)];n=metric[(c,L,q)]
                for name in ('survival_pct','operating_wealth','poorest_survival_pct','harm','avoidable_draw','overridden','blocked_positive','safety_cost','harvest','recover_active'):
                    delta=m[name]-n[name];lo,hi=np.percentile(delta[draw].mean(axis=1),[2.5,97.5])
                    boots.append({**context(regime,(c,L,p)),'comparator':q,'metric':name,'paired_mean':float(delta.mean()),'lower':float(lo),'upper':float(hi),'seeds':len(SEEDS),'resamples':len(draw)})
write('outcomes076.csv',out);write('curves076.csv',curves);write('bootstrap076.csv',boots)
print(f'{len(out)} contexts, {len(curves)} round summaries, {len(boots)} paired contrasts, {replay} exact fresh replays; all resource, fund, personal, consent and harm ledgers checked')
