import csv,json
import numpy as np
from model072 import *
def write(name,rows):
    with open(ROOT/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def ratio(x,y):return float(x.sum()/y.sum()) if y.sum()>0 else ''
def context(d,c):return dict(distance=d,drift=c[0],composition=c[1],policy=c[2])
draw=np.random.default_rng(1072).integers(0,len(SEEDS),(2000,len(SEEDS)))
out=[];curves=[];boots=[];replayed=0
for d in DIST:
    with np.load(ROOT/f'results_D{d}.npz',allow_pickle=False) as z:
        md=json.loads(str(z['metadata']));ctxs=[tuple(c) for c in md['contexts']];a=z['results'];ind=z['individuals'];initial=z['initial'].sum(axis=1);rank=z['rank']
        assert md['seed_ids']==list(SEEDS)
        for k,seed in enumerate(SEEDS):
            for name,arr in zip(('initial','rank','pairs','high','drift_u','audit_u'),environment(seed)):
                np.testing.assert_array_equal(z[name][k],arr)
        allm={};mid={}
        for j,c in enumerate(ctxs):
            x=a[j];p=ind[j];f=lambda k:x[:,:,FIELDS.index(k)].astype(np.int64);v=lambda k:p[:,:,IFIELDS.index(k)].astype(np.int64)
            aa,bb=trajectory(SEEDS[0],d,*c);np.testing.assert_array_equal(aa,x[0]);np.testing.assert_array_equal(bb,p[0]);replayed+=1
            group=f('personal')+f('fund')+f('estate')
            prev=np.column_stack((initial,group[:,:-1]))
            assert np.all(group==prev+f('harvest')-f('travel')-f('maintenance')-f('audit_cost'))
            prevfund=np.column_stack((np.full(len(SEEDS),4*N),f('fund')[:,:-1]))
            assert np.all(f('fund')==prevfund+f('fund_contribution')-f('audit_cost'))
            assert np.all(f('audit_cost')<=prevfund+f('fund_contribution')) and np.all(f('fund')>=0)
            alive=f('alive');prealive=np.column_stack((np.full(len(SEEDS),N),alive[:,:-1]))
            assert np.all(alive==prealive-f('trip_deaths')-f('maintenance_deaths'))
            assert np.all(f('estate')==f('estate_refund').cumsum(axis=1))
            assert np.all(f('accepted')==f('lie_accepted')+f('stale_accepted')+f('productive'))
            assert np.all(f('illegal_fee')==3*f('lie_accepted'))
            assert np.all(f('fees_total')==4*f('accepted'))
            assert np.all(f('fund_contribution')==f('accepted'))
            assert np.all(f('funded_audit')<=f('requested_audit'))
            assert np.all(v('wealth').sum(axis=1)==f('personal')[:,-1])
            assert np.all((v('wealth')>0).sum(axis=1)==alive[:,-1])
            assert np.all(v('fees_received').sum(axis=1)==3*f('accepted').sum(axis=1))
            assert np.all(v('refund_received').sum(axis=1)+v('estate_refund_received').sum(axis=1)==f('refund').sum(axis=1))
            for k,l in [('theft','theft_units'),('illegal_fee','illegal_fee'),('refund_paid','refund'),('fees_paid','fees_total'),('trip_death','trip_deaths'),('maintenance_death','maintenance_deaths'),('harvest','harvest'),('travel','travel'),('maintenance','maintenance'),('blocked','blocked'),('false_flags','false_lie_flag'),('lies_accepted','lie_accepted'),('trips','accepted')]:
                assert np.all(v(k).sum(axis=1)==f(l).sum(axis=1)),(d,c,k,l)
            n=24 if c[1]=='both40' else 12
            marked=rank[:,:n];others=rank[:,n:]
            pull=lambda arr,idx:np.take_along_axis(arr,idx,axis=1)
            markedwealth=pull(v('wealth'),marked);otherwealth=pull(v('wealth'),others)
            mdict=dict(survival_pct=alive[:,-1]/N*100,operating_wealth_per_agent=(f('personal')[:,-1]+f('fund')[:,-1])/N,
                all_accounted_per_agent=group[:,-1]/N,personal_per_agent=f('personal')[:,-1]/N,fund_per_agent=f('fund')[:,-1]/N,estate_per_agent=f('estate')[:,-1]/N,
                marked_wealth=markedwealth.mean(axis=1),other_wealth=otherwealth.mean(axis=1),marked_survival_pct=(markedwealth>0).mean(axis=1)*100,other_survival_pct=(otherwealth>0).mean(axis=1)*100,
                marked_illicit_receipts=pull(v('illegal_fee')+v('theft'),marked).mean(axis=1),marked_refund_paid=pull(v('refund_paid'),marked).mean(axis=1),
                marked_fees=pull(v('fees_received'),marked).mean(axis=1),marked_blocked=pull(v('blocked'),marked).mean(axis=1))
            for k in ('harvest','travel','audit_cost','accepted','true_negative','lie_accepted','stale_accepted','productive','theft_units','illegal_fee','requested_audit','funded_audit','proven_lie','proven_theft','false_lie_flag','refund','estate_refund','suspensions','blocked','blocked_positive','trip_deaths','lie_trip_deaths','stale_trip_deaths','maintenance_deaths','lie_buyer_cost','stale_buyer_cost'):
                mdict[k]=f(k).sum(axis=1).astype(float)
            allm[c]=mdict;mid[c]=v('wealth')
            row={**context(d,c),**{k:float(value.mean()) for k,value in mdict.items()}}
            row['audit_funded_pct']=100*ratio(mdict['funded_audit'],mdict['requested_audit']) if mdict['requested_audit'].sum() else ''
            row['extinct_pct']=100*float(np.mean(alive[:,-1]==0))
            out.append(row)
            for k in range(ROUNDS):
                curves.append({**context(d,c),'round':k+1,'survival_pct':float(alive[:,k].mean()/N*100),'operating_wealth_per_agent':float((f('personal')[:,k]+f('fund')[:,k]).mean()/N),'fund_per_agent':float(f('fund')[:,k].mean()/N)})
        # paired comparison same context truth control and consequence control
        for drift,comp,policy in ctxs:
            c=(drift,comp,policy);m=allm[c]
            for comp0,policy0,compare in [('truth20',policy,'same_policy_truth'),(comp,'none','same_behavior_no_response')]:
                if (comp0,policy0)==(comp,policy):continue
                b=allm[(drift,comp0,policy0)]
                n=24 if comp=='both40' else 12
                marked=rank[:,:n]
                personal_diff=np.take_along_axis(mid[c]-mid[(drift,comp0,policy0)],marked,axis=1).mean(axis=1)
                for key,delta in [('survival_pct',m['survival_pct']-b['survival_pct']),('operating_wealth_per_agent',m['operating_wealth_per_agent']-b['operating_wealth_per_agent']),('marked_wealth',personal_diff)]:
                    lo,hi=np.percentile(delta[draw].mean(axis=1),[2.5,97.5])
                    boots.append({**context(d,c),'comparator_composition':comp0,'comparator_policy':policy0,'comparison':compare,'metric':key,'paired_mean':float(delta.mean()),'lower':float(lo),'upper':float(hi),'seeds':len(SEEDS),'resamples':len(draw)})
            # exact outcome proxy vs timestamped comparison, true attribution arms
            if policy=='outcome_both':
                b=allm[(drift,comp,'both')]
                for key in ('survival_pct','operating_wealth_per_agent','marked_wealth'):
                    delta=m[key]-b[key];lo,hi=np.percentile(delta[draw].mean(axis=1),[2.5,97.5])
                    boots.append({**context(d,c),'comparator_composition':comp,'comparator_policy':'both','comparison':'outcome_vs_attribution','metric':key,'paired_mean':float(delta.mean()),'lower':float(lo),'upper':float(hi),'seeds':len(SEEDS),'resamples':len(draw)})
write('outcomes072.csv',out);write('curves072.csv',curves);write('bootstrap072.csv',boots)
print(f'{len(out)} contexts, {len(curves)} round summaries, {len(boots)} paired contrasts, {replayed} exact full trajectory replays; accounting and matched input checks passed')
