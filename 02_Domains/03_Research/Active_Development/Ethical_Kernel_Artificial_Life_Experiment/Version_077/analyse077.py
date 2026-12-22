import csv,json
import numpy as np
from model077 import *
def write(name,rows):
    with open(ROOT/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def context(regime,c):return dict(regime=regime,arm=c[0],breadth=c[1],paid=c[2])
def ratio(a,b):return float(a.sum()/b.sum()) if b.sum() else float('nan')
draw=np.random.default_rng(1077).integers(0,len(SEEDS),(2000,len(SEEDS)))
out=[];curves=[];boots=[];replay=0
for regime in EXPERIMENT_REGIMES:
    with np.load(ROOT/f'results_{regime}.npz',allow_pickle=False) as z:
        md=json.loads(str(z['metadata']));ctxs=[tuple(c) for c in md['contexts']]
        arr=[z[k] for k in ('results','individuals','extras','individual_extras','justice','individual_justice','decisions','harm','individual_harm','coordination','assignments')]
        ini=z['initial'];rank=z['rank'];gr=z['guard_rank'];ar=z['override_rank'];tol=z['tolerance'];initial=ini.sum(axis=1)
        assert md['seed_ids']==list(SEEDS)
        saved=[z[k] for k in ('initial','rank','pairs','high','drift_u','audit_u','security_u','guard_rank','override_rank','tolerance','highrisk_u','harm_u')]
        for k,seed in enumerate(SEEDS):
            for aa,bb in zip(saved,environment(seed)):np.testing.assert_array_equal(aa[k],bb)
        poor=np.argsort(ini,axis=1,kind='stable')[:,:15];metric={}
        orig=z['pairs'][:,:,:,1]
        for n,c in enumerate(ctxs):
            arm,breadth,paid=c;price,L=1,6;v,p,x,y,j,k,dec,har,ih,coord,assign=[a[n] for a in arr]
            for aa,bb in zip(trajectory(SEEDS[0],regime,'truth','aid_only',arm,price,L,breadth=breadth,paid=paid),[a[n,0] for a in arr]):np.testing.assert_array_equal(aa,bb)
            replay+=1
            f=lambda s:v[:,:,FIELDS.index(s)].astype(np.int64)
            g=lambda s:x[:,:,XFIELDS.index(s)].astype(np.int64)
            h=lambda s:y[:,:,YFIELDS.index(s)].astype(np.int64)
            u=lambda s:p[:,:,IFIELDS.index(s)].astype(np.int64)
            a=lambda s:j[:,:,JFIELDS.index(s)].astype(np.int64)
            b=lambda s:k[:,:,KFIELDS.index(s)].astype(np.int64)
            e=lambda s:har[:,:,HFIELDS.index(s)].astype(np.int64)
            l=lambda s:ih[:,:,LFIELDS.index(s)].astype(np.int64)
            cfield=lambda s:coord[:,:,CFIELDS.index(s)].astype(np.int64)
            S=lambda s:s.sum(axis=1)
            total=f('personal')+f('fund')+f('estate')+a('escrow')
            overhead=f('audit_cost')+a('security_cost')+a('case_cost')+a('aid_admin')+a('facility')+e('safety_cost')+cfield('coord_cost')
            prev=np.column_stack((initial,total[:,:-1]));prevfund=np.column_stack((np.full(len(SEEDS),4*N),f('fund')[:,:-1]))
            assert np.all(total==prev+f('harvest')-f('travel')-f('maintenance')-overhead)
            assert np.all(f('fund')==prevfund+f('fund_contribution')-a('aid_admin')-g('pool_paid')-cfield('coord_cost'))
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
            assert np.all(e('executed')==f('accepted')) and np.all(e('exposures')==f('accepted')-f('trip_deaths'))
            if arm.startswith('s0_'):assert not np.any(e('unguarded_high')) and not np.any(e('avoidable_draw'))
            if arm.endswith('_a0'):assert not np.any(e('overridden'))
            for k0 in range(0,PAIRS,breadth):
                np.testing.assert_array_equal(np.sort(assign[:,:,k0:k0+breadth],axis=2),np.sort(orig[:,:,k0:k0+breadth],axis=2))
            assert np.all(cfield('eligible_offers')==cfield('original_willing')+cfield('original_refused')+cfield('original_unavailable'))
            assert np.all(cfield('eligible_offers')==cfield('final_willing')+cfield('final_override')+cfield('unused_offers'))
            assert np.all(cfield('eligible_buyers')==cfield('final_willing')+cfield('final_override')+cfield('unused_buyers'))
            assert np.all(cfield('final_willing')>=cfield('original_willing'))
            assert np.all(cfield('final_willing')+cfield('final_override')==f('accepted')) and np.all(cfield('final_override')==e('overridden'))
            assert np.all(cfield('recovered_refused')<=cfield('original_refused')) and np.all(cfield('recovered_unavailable')<=cfield('original_unavailable'))
            assert np.all(cfield('moved_executed')<=np.sum(assign!=orig,axis=2))
            assert np.all(cfield('groups_requested')==cfield('groups_funded')+cfield('groups_unfunded'))
            assert np.all(cfield('coord_cost')==paid*(cfield('groups_funded')+2*cfield('moved_executed')))
            assert np.all(sum(cfield(f'{cl}_tol{t}') for cl in ('high','low') for t in (2,10,30))==f('accepted'))
            assert np.all(sum(cfield(f'high_willing_tol{t}') for t in (2,10,30))<=cfield('final_willing'))
            if breadth==1:assert not np.any(cfield('moved_executed')) and not np.any(cfield('groups_requested'))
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
            for name in CFIELDS:m[name]=S(cfield(name))
            metric[c]=m
            out.append({**context(regime,c),**{name:float(values.mean()) for name,values in m.items()},
                        'harm_per_100_exposures':100*ratio(m['harm'],m['exposures']),
                        'override_pct_offers':100*ratio(m['overridden'],m['offers']),
                        'override_pct_refusals':100*ratio(m['overridden'],m['refusals']),
                        'refusals_pct_offers':100*ratio(m['refusals'],m['offers']),'refused_recovered_pct':100*ratio(m['recovered_refused'],m['original_refused']),'total_eligible_offer_util_pct':100*ratio(m['accepted'],m['eligible_offers'])})
            for t in range(ROUNDS):curves.append({**context(regime,c),'round':t+1,'survival_pct':float(alive[:,t].mean()/N*100),'operating_wealth':float((f('personal')[:,t]+f('fund')[:,t]).mean()/N),'harvest':float(f('harvest')[:,t].mean()),'harm':float(e('harm')[:,t].mean()),'overridden':float(e('overridden')[:,t].mean()),'recovering':float(e('recover_active')[:,t].mean()),'safety_cost':float(e('safety_cost')[:,t].mean()),'coord_cost':float(cfield('coord_cost')[:,t].mean()),'recovered_refused':float(cfield('recovered_refused')[:,t].mean()),'recovered_unavailable':float(cfield('recovered_unavailable')[:,t].mean()),'accepted':float(f('accepted')[:,t].mean())})
        comparisons=[]
        for arm in FRESH_ARMS:
            comparisons.extend(((arm,b,p),(arm,1,0)) for b,p in CONFIGS if b!=1)
            comparisons.extend(((arm,b,1),(arm,b,0)) for b in (3,10,30))
            comparisons.extend(((arm,large,p),(arm,small,p)) for large,small in ((10,3),(30,10)) for p in (0,1))
        for b,p in CONFIGS:
            comparisons.extend(((a,b,p),(q,b,p)) for a,q in [('s0_a0','s0_a100'),('s20_a0','s20_a100'),('s100_a0','s100_a100'),('s0_a0','s100_a0'),('s0_a100','s100_a100'),('s20_a20','s0_a0')])
        for c,q in comparisons:
            m=metric[c];n=metric[q]
            for name in ('survival_pct','operating_wealth','poorest_survival_pct','harm','avoidable_draw','overridden','harvest','recover_active','coord_cost','recovered_refused','recovered_unavailable'):
                delta=m[name]-n[name];lo,hi=np.percentile(delta[draw].mean(axis=1),[2.5,97.5])
                boots.append({**context(regime,c),'comparator_arm':q[0],'comparator_breadth':q[1],'comparator_paid':q[2],'metric':name,'paired_mean':float(delta.mean()),'lower':float(lo),'upper':float(hi),'seeds':len(SEEDS),'resamples':len(draw)})
write('outcomes077.csv',out);write('curves077.csv',curves);write('bootstrap077.csv',boots)
print(f'{len(out)} contexts, {len(curves)} round summaries, {len(boots)} paired contrasts, {replay} exact fresh replays; all resource, fund, personal, consent, harm and coordination ledgers and within-block assignments checked')
