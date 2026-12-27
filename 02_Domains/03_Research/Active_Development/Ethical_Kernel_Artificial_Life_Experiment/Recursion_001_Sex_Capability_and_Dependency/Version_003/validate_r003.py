from model_r003 import *
from pathlib import Path
from collections import defaultdict
import csv,gzip
def verify(r):
    with np.load(f'raw_r{r:.2f}.npz') as z:
        a=z['series'];assert np.array_equal(z['seeds'],SEEDS) and list(z['metrics'])==MET and list(z['designs'])==[d[0] for d in D]
    k=lambda n:a[...,MET.index(n)].astype(np.int64)
    assert np.all(k('population')==60+k('births')-k('starved')-k('aged'))
    assert np.all(k('food')==k('food')[:,:,0,None]+k('regrown')-k('eaten'))
    assert np.all(k('body_energy')==840+k('eaten')-k('spent')-k('lost'))
    assert np.all(k('proposals')==k('births')+k('blocked_mate')+k('blocked_consent')+k('blocked_space')+k('plan_deferrals'))
    assert np.all(k('dependent')+k('mature')==k('population'))
    assert np.all(k('adult_f')+k('adult_m')==k('mature'))
    assert np.all(k('births')==k('matured_births')+k('immature_deaths')+k('dependent'))
    assert np.all(k('care_requests')==k('care_delivered')+k('care_unmet'))
    assert np.all(k('care_delivered')==k('f_given')+k('m_given')+k('reserve_draws'))
    assert np.all(k('f_given')+k('m_given')==k('parent_given')+k('fallback_given'))
    assert np.all(k('reserve_stock')==k('reserve_deposits')-k('reserve_draws')-k('reserve_release_child')-k('reserve_refund_parent')-k('reserve_loss'))
    assert np.all(k('reserve_stock')>=0)
    assert np.all(k('orphan_fulfilled')<=k('orphan_demand')) and np.all(k('no_parent_fulfilled')<=k('no_parent_demand'))
    assert np.all(k('orphan_ticks')<=k('no_parent_ticks'))
    for sex,g in [('f','female'),('m','male')]:assert np.all(k(g)==30+k(sex+'_birth')-k(sex+'_starved')-k(sex+'_aged'))
    with np.load(Path('../r002')/f'raw_r{r:.2f}.npz') as z:
        names=list(z['designs']);assert np.array_equal(z['seeds'],SEEDS)
        for x,y in [('H_base','H_care_B24'),('A_base','A_care_B24')]:
            j=[d[0] for d in D].index(x);i=names.index(y)
            assert np.array_equal(a[j,:,:,:len(prev.MET)],z['series'][i])
    print(r,'96 exact historical baseline time series matches',flush=True)
    before={}
    with gzip.open(Path('../r002')/f'lives_r{r:.2f}.csv.gz','rt') as f:
        for v in csv.DictReader(f):
            if v['design'] in ('H_care_B24','A_care_B24'):before[v['design'].split('_')[0]+'_base',int(v['seed']),int(v['id'])]=[v[q] for q in prev.LIFE]
    by=defaultdict(list)
    with gzip.open(f'lives_r{r:.2f}.csv.gz','rt') as f:
        for v in csv.DictReader(f):
            design=v.pop('design');seed=int(v.pop('seed'));key=design,seed,int(v['id'])
            if key in before:assert before.pop(key)==[v[q] for q in prev.LIFE]
            by[design,seed].append([x if key=='status' else int(x) for key,x in v.items()])
    assert not before and len(by)==len(D)*len(SEEDS)
    ix={m:i for i,m in enumerate(LIFE)}
    for j,d in enumerate(D):
        name,delta,B,Q,fr,pr,outage=d
        for i,seed in enumerate(SEEDS):
            rows=by[name,int(seed)];ss=a[j,i];last=dict(zip(MET,ss[-1]))
            ids={v[0]:v for v in rows};assert len(ids)==len(rows)==60+last['births'] and set(ids)==set(range(len(ids)))
            assert sum(v[7]=='alive' for v in rows)==last['population']
            assert sum(v[7]=='starved' for v in rows)==last['starved'] and sum(v[7]=='aged' for v in rows)==last['aged']
            assert sum(v[14]>=0 and v[3]>0 for v in rows)==last['matured_births']
            assert sum(v[15] for v in rows)==last['care_requests'] and sum(v[16] for v in rows)==last['care_delivered']
            assert sum(v[17] for v in rows)+last['reserve_draws']==last['care_delivered']
            assert sum(v[23] for v in rows)==sum(v[24] for v in rows)==last['reserve_deposits']==last['births']*Q
            for n,m in [('reserve_drawn','reserve_draws'),('fallback_given','fallback_given'),('fallback_received','fallback_given'),('reserve_release_child','reserve_release_child'),('reserve_refund_received','reserve_refund_parent'),('reserve_loss_child','reserve_loss'),('no_parent_ticks','no_parent_ticks'),('orphan_demand','orphan_demand'),('orphan_fulfilled','orphan_fulfilled'),('no_parent_demand','no_parent_demand'),('no_parent_fulfilled','no_parent_fulfilled')]:assert sum(v[ix[n]] for v in rows)==last[m]
            for sex,s in [(0,'f'),(1,'m')]:
                pop=np.zeros(T+2,int);ad=np.zeros(T+2,int)
                for v in rows:
                    if v[1]!=sex:continue
                    _,_,_,b,mo,fa,t,status,age,_,_,actions,_,_,mt,*_=v
                    assert t-b==age==actions
                    if b==0:assert mo==fa==-1 and mt==0 and v[ix['reserve_funded']]==0
                    else:
                        assert ids[mo][1]==0 and ids[fa][1]==1 and v[ix['reserve_funded']]==Q
                        for p in (ids[mo],ids[fa]):assert p[3]<b<=p[6] and 0<=p[14]<=b
                        if mt>=0:assert mt==b+24
                    pop[b]+=1
                    if mt>=0:ad[mt]+=1
                    if status!='alive':
                        pop[t]-=1
                        if mt>=0:ad[t]-=1
                assert np.array_equal(np.cumsum(pop)[:T+1],ss[:,MET.index('female' if sex==0 else 'male')])
                assert np.array_equal(np.cumsum(ad)[:T+1],ss[:,MET.index('adult_'+s)])
            if i in (0,32):
                ar,ev=simulate(int(seed),r,d);assert np.array_equal(ar,ss) and ev==rows
    print(r,len(by),'all ledgers, individual genealogies, adult histories and reserve accounting verified; 48 exact new replays',flush=True)
if __name__=='__main__':
    for r in ENVS:verify(r)
