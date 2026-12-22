import csv,json,hashlib
from pathlib import Path
from itertools import product
import numpy as np
from model069 import ROOT, CYCLES,SEEDS,SCOPES,RATES,UPKEEP,LOSS,POLICIES,FIELDS,trajectory
def write(name, rows):
    assert rows
    with open(ROOT/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def metrics(a,initial_wealth):
    f=lambda k:a[:,:,FIELDS.index(k)].astype(float)
    end=f('wealth')[:,-1]
    funded=f('funded');req=f('requested');d=f('distance');far=d==16
    scouted=np.any(funded>0,axis=1)
    first=np.where(scouted,np.argmax(funded,axis=1)+1,0)
    return dict(end_survival_pct=f('alive')[:,-1]/1.2,end_wealth_per_founder=end/120,end_personal_per_founder=f('personal')[:,-1]/120,end_fund_per_founder=f('fund')[:,-1]/120,
        wealth_change_per_founder=(end-initial_wealth)/120,first12_increment=(f('wealth')[:,11]-initial_wealth)/120,last12_increment=(end-f('wealth')[:,23])/120,
        trip_death_pct=f('trip_deaths').sum(axis=1)/1.2,upkeep_death_pct=f('upkeep_deaths').sum(axis=1)/1.2,
        ever_funded=scouted.astype(float)*100,first_funded_cycle_or_zero=first,requested=req.sum(axis=1),funded=funded.sum(axis=1),far_opportunities=far.sum(axis=1),far_funded=(funded*far).sum(axis=1),
        far_positive_trips=(f('positive_trips')*far).sum(axis=1),far_net_per_founder=((f('harvest')-f('travel')-f('fee'))*far).sum(axis=1)/120,
        total_harvest_per_founder=f('harvest').sum(axis=1)/120,total_travel_per_founder=f('travel').sum(axis=1)/120,
        total_fee_per_founder=f('fee').sum(axis=1)/120,total_maintenance_per_founder=f('maintenance').sum(axis=1)/120,contribution_per_founder=f('contribution').sum(axis=1)/120)
def context(scope,ctx):
    rate,upkeep,loss,policy=ctx
    return dict(scope=scope,error_rate=rate,upkeep=upkeep,loss=loss,policy=policy)
out=[];curves=[];boots=[];replay=0
draw=np.random.default_rng(1069).integers(0,len(SEEDS),size=(2000,len(SEEDS)))
for scope in SCOPES:
    with np.load(ROOT/f'results_{scope}.npz',allow_pickle=False) as z:
        md=json.loads(str(z['metadata'])); data=z['results']
        contexts=[tuple(c) for c in md['contexts']]
        ini=z['inputs'][:,0].sum(axis=1)
        assert md['inputs_sha256']==hashlib.sha256(z['inputs'].tobytes()).hexdigest()
        assert md['seed_ids']==list(SEEDS)
        allm={}
        for idx,ctx in enumerate(contexts):
            a=data[idx];c=context(scope,ctx);m=metrics(a,ini);allm[ctx]=m
            np.testing.assert_array_equal(a[0],trajectory(SEEDS[0],scope,*ctx));replay+=1
            np.testing.assert_array_equal(a[:,:,FIELDS.index('capacity')],z['capacity'])
            np.testing.assert_array_equal(a[:,:,FIELDS.index('mismatch')],z['u']<ctx[0])
            f=lambda k:a[:,:,FIELDS.index(k)]
            assert np.all(f('wealth')==f('personal')+f('fund'))
            assert np.all(f('capacity')==f('harvest')+f('end_stock')+f('external_loss'))
            prev=np.column_stack((ini,f('wealth')[:,:-1]))
            assert np.all(f('wealth')==prev+f('harvest')-f('travel')-f('maintenance')-f('fee'))
            prevfund=np.column_stack((np.zeros(len(SEEDS)),f('fund')[:,:-1]))
            assert np.all(f('fee')<=prevfund)
            assert np.all(f('fund')==prevfund-f('fee')+f('contribution'))
            prev_alive=np.column_stack((np.full(len(SEEDS),120),f('alive')[:,:-1]))
            assert np.all(f('alive')==prev_alive-f('trip_deaths')-f('upkeep_deaths'))
            row={**c,**{k:float(v.mean()) for k,v in m.items()}}
            row['first_funded_given_funded']=float(m['first_funded_cycle_or_zero'][m['ever_funded']>0].mean()) if row['ever_funded']>0 else ''
            row['far_funded_pct']=100*row['far_funded']/row['far_opportunities'] if row['far_opportunities'] else ''
            row['all_founders_survived_pct']=100*np.mean(f('alive')[:,-1]==120)
            row['extinct_pct']=100*np.mean(f('alive')[:,-1]==0)
            out.append(row)
            curves.append({**c,'cycle':0,'survival_pct':100,'wealth_per_founder':float(ini.mean()/120),'personal_per_founder':float(ini.mean()/120),'fund_per_founder':0.,'funded_pct':0.})
            for k in range(CYCLES):
                curves.append({**c,'cycle':k+1,'survival_pct':float(f('alive')[:,k].mean()/1.2),'wealth_per_founder':float(f('wealth')[:,k].mean()/120),'personal_per_founder':float(f('personal')[:,k].mean()/120),'fund_per_founder':float(f('fund')[:,k].mean()/120),'funded_pct':float(f('funded')[:,k].mean()*100)})
        for rate,upkeep,loss in product(RATES,UPKEEP,LOSS):
            for p,q in [('invest_far','ledger'),('invest_far','passive'),('ledger','feedback'),('feedback','initial_only'),('invest_all','invest_far'),('invest_expensive','invest_far')]:
                a,b=allm[(rate,upkeep,loss,p)],allm[(rate,upkeep,loss,q)]
                for metric in ('end_survival_pct','end_wealth_per_founder'):
                    diff=a[metric]-b[metric];lo,hi=np.percentile(diff[draw].mean(axis=1),[2.5,97.5])
                    boots.append({**context(scope,(rate,upkeep,loss,p)),'comparator':q,'metric':metric,'paired_mean':float(diff.mean()),'lower':float(lo),'upper':float(hi),'seeds':len(SEEDS),'resamples':len(draw)})
write('outcomes069.csv',out);write('curves069.csv',curves);write('bootstrap069.csv',boots)
print(f'{len(out)} contexts, {len(curves)} timepoints, {len(boots)} bootstrap contrasts; {replay} exact replay trajectories; all raw balance checks passed')
