from model_r005 import *
from pathlib import Path
from collections import defaultdict
import csv,gzip
def verify(r):
    with np.load(f'raw_r{r:.2f}.npz') as z:a=z['series'];assert np.array_equal(z['seeds'],SEEDS) and list(z['metrics'])==MET and list(z['designs'])==[d[0] for d in D]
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
    assert np.all(k('reserve_stock')==k('reserve_deposits')-k('reserve_draws')-k('reserve_release_child')-k('reserve_refund_parent')-k('reserve_loss'))
    assert np.all(k('reserve_stock')>=0)
    assert np.all(k('care_unmet')==k('material_unmet')+k('labour_unmet'))
    assert np.all(k('care_delivered')==k('F_work_units')+k('M_work_units'))
    assert np.all(k('care_delivered')==k('parent_work_units')+k('nonparent_units'))
    assert np.all(k('time_service')==8*k('skill8_work_units')+12*k('skill12_work_units')+15*k('general_work_units'))
    assert np.all(k('poll_time')==2*k('poll_reports'))
    assert np.all(k('comp_admin_time')==2*k('comp_paid'))
    assert np.all(k('comp_claims')==k('comp_paid')+k('comp_unpaid'))
    assert np.all(k('comp_paid')==k('F_comp_received')+k('M_comp_received'))
    assert np.all(k('comp_paid')==k('F_comp_given')+k('M_comp_given'))
    assert np.all(k('comp_paid')==k('comp_direct_paid')+k('comp_pool_paid'))
    assert np.all(k('role_ticks')<=k('potential_ticks'))
    assert np.all(k('time_service')+k('time_standby')+k('poll_time')+k('comp_admin_time')<=100*(k('f_adult_actions')+k('m_adult_actions')))
    for j,d in enumerate(D):
        assert np.all(k('time_standby')[j]==d[3]*k('role_ticks')[j]+k('switch_extra_time')[j])
        if d[4]<0:assert not k('forecast_ticks')[j].any()
        else:assert np.array_equal(k('forecast_ticks')[j],np.broadcast_to(np.arange(T+1),(len(SEEDS),T+1)))
    matches={p+'_'+x:p+'_'+y for p in ('H','A') for x,y in [('fixed10','skill10'),('fixed25','skill25'),('fixed25free','skill25free')]}
    with np.load(Path('../r004')/f'raw_r{r:.2f}.npz') as z:
        names=list(z['designs']);assert np.array_equal(z['seeds'],SEEDS)
        for x,y in matches.items():
            j=[d[0] for d in D].index(x);i=names.index(y);assert np.array_equal(a[j,:,:,:len(prev.MET)],z['series'][i])
    print(r,'288 exact historical baseline time series matches',flush=True)
    before={};reverse={v:k for k,v in matches.items()}
    with gzip.open(Path('../r004')/f'lives_r{r:.2f}.csv.gz','rt') as f:
        for v in csv.DictReader(f):
            if v['design'] in reverse:before[reverse[v['design']],int(v['seed']),int(v['id'])]=[v[q] for q in prev.LIFE]
    by=defaultdict(list)
    with gzip.open(f'lives_r{r:.2f}.csv.gz','rt') as f:
        for v in csv.DictReader(f):
            d=v.pop('design');seed=int(v.pop('seed'));key=d,seed,int(v['id'])
            if key in before:assert before.pop(key)==[v[q] for q in prev.LIFE]
            by[d,seed].append([x if key=='status' else int(x) for key,x in v.items()])
    assert not before and len(by)==len(D)*len(SEEDS)
    ix={m:i for i,m in enumerate(LIFE)}
    for j,d in enumerate(D):
        name,delta,p,standby,buf,poll,esc,pay,K=d
        for i,seed in enumerate(SEEDS):
            rows=by[name,int(seed)];ss=a[j,i];last=dict(zip(MET,ss[-1]));ids={v[0]:v for v in rows}
            assert len(ids)==len(rows)==60+last['births'] and set(ids)==set(range(len(ids)))
            assert sum(v[7]=='alive' for v in rows)==last['population']
            assert sum(v[7]=='starved' for v in rows)==last['starved'] and sum(v[7]=='aged' for v in rows)==last['aged']
            assert sum(v[14]>=0 and v[3]>0 for v in rows)==last['matured_births']
            assert sum(v[15] for v in rows)==last['care_requests'] and sum(v[16] for v in rows)==last['care_delivered']
            assert sum(v[17] for v in rows)+last['reserve_draws']==last['care_delivered']
            assert sum(v[23] for v in rows)==sum(v[24] for v in rows)==last['reserve_deposits']==16*last['births']
            for n,m in [('potential_ticks','potential_ticks'),('poll_reports','poll_reports'),('poll_time','poll_time'),('escalations','escalations'),('comp_claims','comp_claims'),('comp_received','comp_paid'),('comp_given','comp_paid'),('comp_admin_time','comp_admin_time'),('comp_unpaid','comp_unpaid'),('units_served','care_delivered'),('service_time','time_service'),('standby_time','time_standby')]:assert sum(v[ix[n]] for v in rows)==last[m]
            for v in rows:
                if K:assert v[ix['nonparent_units']]==K*v[ix['comp_claims']]+v[ix['partial_credit']] and 0<=v[ix['partial_credit']]<K
                else:assert v[ix['comp_claims']]==v[ix['comp_given']]==v[ix['comp_received']]==0
                assert v[ix['comp_received']]+v[ix['comp_unpaid']]==v[ix['comp_claims']]
                assert v[ix['role_ticks']]<=v[ix['potential_ticks']]
                assert v[ix['service_time']]+v[ix['standby_time']]+v[ix['poll_time']]+v[ix['comp_admin_time']]<=100*v[ix['adult_actions']]
            for sex,s in [(0,'f'),(1,'m')]:
                pop=np.zeros(T+2,int);ad=np.zeros(T+2,int)
                for v in rows:
                    if v[1]!=sex:continue
                    _,_,_,b,mo,fa,t,status,age,_,_,actions,_,_,mt,*_=v;assert t-b==age==actions
                    if b==0:assert mo==fa==-1 and mt==0
                    else:
                        assert ids[mo][1]==0 and ids[fa][1]==1
                        for par in (ids[mo],ids[fa]):assert par[3]<b<=par[6] and 0<=par[14]<=b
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
    print(r,len(by),'all ledgers, genealogy, resource/compensation and labour accounting validated; 56 exact new replays',flush=True)
if __name__=='__main__':
    for r in ENVS:verify(r)
