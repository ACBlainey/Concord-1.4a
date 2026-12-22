import csv,json
import numpy as np
from model073 import *
def write(name,rows):
    with open(ROOT/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def ratio(x,y):return float(x.sum()/y.sum()) if y.sum()>0 else ''
def context(d,c):return dict(distance=d,drift=c[0],threshold=c[1],policy=c[2],response=c[3])
draw=np.random.default_rng(1073).integers(0,len(SEEDS),(2000,len(SEEDS)))
out=[];curves=[];boots=[];replayed=0
for d in DIST:
    with np.load(ROOT/f'results_D{d}.npz',allow_pickle=False) as z:
        md=json.loads(str(z['metadata']));ctxs=[tuple(c) for c in md['contexts']]
        a=z['results'];ind=z['individuals'];ex=z['extras'];ix=z['individual_extras'];ini=z['initial'];initial=ini.sum(axis=1);rank=z['rank']
        assert md['seed_ids']==list(SEEDS)
        names=('initial','rank','pairs','high','drift_u','audit_u')
        saved=[z[k] for k in names]
        for k,seed in enumerate(SEEDS):
            for s,arr in zip(saved,environment(seed)):np.testing.assert_array_equal(s[k],arr)
        poorest=np.argsort(ini,axis=1,kind='stable')[:,:15];richest=np.argsort(ini,axis=1,kind='stable')[:,-15:]
        metric={}
        for j,c in enumerate(ctxs):
            v,p,x,y=a[j],ind[j],ex[j],ix[j]
            f=lambda k:v[:,:,FIELDS.index(k)].astype(np.int64);q=lambda k:p[:,:,IFIELDS.index(k)].astype(np.int64)
            g=lambda k:x[:,:,XFIELDS.index(k)].astype(np.int64);h=lambda k:y[:,:,YFIELDS.index(k)].astype(np.int64)
            for aa,bb in zip(trajectory(SEEDS[0],d,*c),(v[0],p[0],x[0],y[0])):np.testing.assert_array_equal(aa,bb)
            replayed+=1
            total=f('personal')+f('fund')+f('estate')
            prev=np.column_stack((initial,total[:,:-1]))
            assert np.all(total==prev+f('harvest')-f('travel')-f('maintenance')-f('audit_cost'))
            prevfund=np.column_stack((np.full(len(SEEDS),4*N),f('fund')[:,:-1]))
            assert np.all(g('pool_paid')<=np.maximum(0,prevfund-32))
            assert np.all(f('fund')==prevfund-g('pool_paid')+f('fund_contribution')-f('audit_cost'))
            assert np.all(f('fund')>=0) and np.all(g('pool_demand')==g('pool_paid')+g('pool_unmet'))
            alive=f('alive');prealive=np.column_stack((np.full(len(SEEDS),N),alive[:,:-1]))
            assert np.all(alive==prealive-f('trip_deaths')-f('maintenance_deaths'))
            assert np.all(q('wealth').sum(axis=1)==f('personal')[:,-1]) and np.all((q('wealth')>0).sum(axis=1)==alive[:,-1])
            assert np.all(f('accepted')==f('stale_accepted')+f('productive'))
            assert np.all(f('lie_accepted')==0) and np.all(f('false_lie_flag')==0)
            assert np.all(f('fees_total')==4*f('accepted')) and np.all(f('fund_contribution')==f('accepted'))
            assert np.all(g('theft_events')==g('theft_need_events')+g('theft_above_events'))
            if c[2]!='fixed20':assert np.all(g('theft_above_events')==0)
            assert np.all(f('theft_units')==g('theft_need_units')+g('theft_above_units'))
            assert np.all(g('poor_after_pool')<=g('poor_before_pool'))
            assert np.all(h('direct_received').sum(axis=1)==h('direct_given').sum(axis=1))
            for k,l in [('direct_received','direct_aid'),('direct_events_received','direct_aid_events'),('pool_received','pool_paid'),('pool_events_received','pool_recipients'),('theft_events_received','theft_events'),('theft_events_suffered','theft_events')]:
                assert np.all(h(k).sum(axis=1)==g(l).sum(axis=1))
            assert np.all(h('theft_lost').sum(axis=1)==f('theft_units').sum(axis=1))
            for key,l in [('theft','theft_units'),('fees_paid','fees_total'),('refund_paid','refund'),('trip_death','trip_deaths'),('maintenance_death','maintenance_deaths'),('travel','travel'),('harvest','harvest'),('maintenance','maintenance')]:
                assert np.all(q(key).sum(axis=1)==f(l).sum(axis=1))
            assert np.all(q('refund_received').sum(axis=1)+q('estate_refund_received').sum(axis=1)==f('refund').sum(axis=1))
            # Exact personal resource accounting per person, including expenses and transfers.
            assert np.all(q('wealth')==ini-4+q('fees_received')-q('fees_paid')+q('harvest')-q('travel')-q('maintenance')+q('theft')-h('theft_lost')+h('direct_received')-h('direct_given')+h('pool_received')-q('refund_paid')+q('refund_received'))
            iw=q('wealth');marked=np.take_along_axis(iw,rank[:,:12],axis=1);others=np.take_along_axis(iw,rank[:,12:],axis=1)
            low=np.take_along_axis(iw,poorest,axis=1);high=np.take_along_axis(iw,richest,axis=1)
            m=dict(survival_pct=alive[:,-1]/N*100,operating_wealth_per_agent=(f('personal')[:,-1]+f('fund')[:,-1])/N,personal_per_agent=f('personal')[:,-1]/N,fund_per_agent=f('fund')[:,-1]/N,
                marked_wealth=marked.mean(axis=1),others_wealth=others.mean(axis=1),marked_survival_pct=(marked>0).mean(axis=1)*100,others_survival_pct=(others>0).mean(axis=1)*100,
                poorest_wealth=low.mean(axis=1),richest_wealth=high.mean(axis=1),poorest_survival_pct=(low>0).mean(axis=1)*100,richest_survival_pct=(high>0).mean(axis=1)*100)
            for k in ('theft_units','trip_deaths','maintenance_deaths','productive','audit_cost','funded_audit','requested_audit','refund','suspensions','blocked_positive','harvest','travel'):
                m[k]=f(k).sum(axis=1).astype(float)
            for k in XFIELDS:m[k]=g(k).sum(axis=1).astype(float)
            metric[c]=m
            row={**context(d,c),**{k:float(n.mean()) for k,n in m.items()}}
            row['need_theft_frequency_pct']=100*ratio(m['theft_need_events'],m['need_opps']) if m['need_opps'].sum() else ''
            row['above_theft_frequency_pct']=100*ratio(m['theft_above_events'],m['above_opps']) if m['above_opps'].sum() else ''
            row['audit_funded_pct']=100*ratio(m['funded_audit'],m['requested_audit']) if m['requested_audit'].sum() else ''
            row['mean_theft_recipient_pre']=ratio(m['theft_recipient_pre_sum'],m['theft_events'])
            row['mean_theft_donor_pre']=ratio(m['theft_donor_pre_sum'],m['theft_events'])
            row['mean_theft_donor_post']=ratio(m['theft_donor_post_sum'],m['theft_events'])
            row['mean_aid_recipient_pre']=ratio(m['aid_recipient_pre_sum'],m['direct_aid_events'])
            row['mean_aid_donor_post']=ratio(m['aid_donor_post_sum'],m['direct_aid_events'])
            row['pool_demand_pct']=100*ratio(m['pool_paid'],m['pool_demand']) if m['pool_demand'].sum() else ''
            row['extinct_pct']=100*float(np.mean(alive[:,-1]==0))
            out.append(row)
            for k in range(ROUNDS):
                curves.append({**context(d,c),'round':k+1,'survival_pct':float(alive[:,k].mean()/N*100),'operating_wealth_per_agent':float((f('personal')[:,k]+f('fund')[:,k]).mean()/N),'theft_units':float(f('theft_units')[:,k].mean()),'direct_aid':float(g('direct_aid')[:,k].mean()),'pool_paid':float(g('pool_paid')[:,k].mean())})
        for drift,T in product(DRIFT,THRESH):
            pairs=[((p,r),('truth',r)) for p in POLICIES if p!='truth' for r in RESPONSES]+[((p,'both'),(p,'none')) for p in POLICIES]
            pairs += [((p,r),(q,r)) for p,q in [('need20','fixed20'),('aid20','need20'),('aid100','need100'),('aid_then_need20','need20'),('pool_then_need20','need20'),('pool_only','pool_then_need20')] for r in RESPONSES]
            for (p,r),(q,s) in pairs:
                m=metric[(drift,T,p,r)];n=metric[(drift,T,q,s)]
                for k in ('survival_pct','operating_wealth_per_agent','marked_wealth','poorest_survival_pct','poorest_wealth'):
                    delta=m[k]-n[k];lo,hi=np.percentile(delta[draw].mean(axis=1),[2.5,97.5])
                    boots.append({**context(d,(drift,T,p,r)),'comparator_policy':q,'comparator_response':s,'metric':k,'paired_mean':float(delta.mean()),'lower':float(lo),'upper':float(hi),'seeds':len(SEEDS),'resamples':len(draw)})
write('outcomes073.csv',out);write('curves073.csv',curves);write('bootstrap073.csv',boots)
print(f'{len(out)} contexts, {len(curves)} round summaries, {len(boots)} paired contrasts, {replayed} exact full trajectory replays; all personal, resource, fund, and transfer balances checked')
