from model_r004 import *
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
    for j,d in enumerate(D):
        if d[3]:continue
        assert np.all(k('care_unmet')[j]==k('material_unmet')[j]+k('labour_unmet')[j])
        assert np.all(k('care_delivered')[j]==k('F_work_units')[j]+k('M_work_units')[j])
        assert np.all(k('care_delivered')[j]==k('parent_work_units')[j]+k('nonparent_units')[j])
        assert np.all(k('time_service')[j]==8*k('skill8_work_units')[j]+12*k('skill12_work_units')[j]+15*k('general_work_units')[j])
        assert np.all(k('time_standby')[j]==d[6]*k('role_ticks')[j])
        assert np.all(k('time_service')[j]+k('time_standby')[j]<=100*(k('f_adult_actions')[j]+k('m_adult_actions')[j]))
        assert np.all(k('reserve_work_units')[j]==k('reserve_draws')[j])
    matches={'H_legacy0':'H_base','A_legacy0':'A_base','H_legacy16':'H_reserve16','A_legacy16':'A_reserve16'}
    with np.load(Path('../r003')/f'raw_r{r:.2f}.npz') as z:
        names=list(z['designs']);assert np.array_equal(z['seeds'],SEEDS)
        for x,y in matches.items():
            j=[d[0] for d in D].index(x);i=names.index(y);assert np.array_equal(a[j,:,:,:len(prev.MET)],z['series'][i])
    print(r,'192 exact historical baseline time series matches',flush=True)
    before={};reverse={v:k for k,v in matches.items()}
    with gzip.open(Path('../r003')/f'lives_r{r:.2f}.csv.gz','rt') as f:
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
        name,delta,Q,legacy,prop,skill,standby,rad,rnd=d
        for i,seed in enumerate(SEEDS):
            rows=by[name,int(seed)];ss=a[j,i];last=dict(zip(MET,ss[-1]));ids={v[0]:v for v in rows}
            assert len(ids)==len(rows)==60+last['births'] and set(ids)==set(range(len(ids)))
            assert sum(v[7]=='alive' for v in rows)==last['population']
            assert sum(v[7]=='starved' for v in rows)==last['starved'] and sum(v[7]=='aged' for v in rows)==last['aged']
            assert sum(v[14]>=0 and v[3]>0 for v in rows)==last['matured_births']
            assert sum(v[15] for v in rows)==last['care_requests'] and sum(v[16] for v in rows)==last['care_delivered']
            assert sum(v[17] for v in rows)+last['reserve_draws']==last['care_delivered']
            assert sum(v[23] for v in rows)==sum(v[24] for v in rows)==last['reserve_deposits']==last['births']*Q
            if not legacy:
                assert sum(v[ix['units_served']] for v in rows)==last['care_delivered']
                assert sum(v[ix['units_served']]>0 for v in rows)==last['unique_workers']
                for n,m in [('role_ticks','role_ticks'),('role_active_ticks','role_active_ticks'),('worker_ticks','worker_ticks'),('role_units','role_units'),('nonparent_units','nonparent_units'),('reserve_units','reserve_work_units'),('service_time','time_service'),('standby_time','time_standby'),('role_mature_actions','role_mature_actions'),('role_mature_starved','role_mature_starved'),('nonrole_mature_actions','nonrole_mature_actions'),('nonrole_mature_starved','nonrole_mature_starved')]:assert sum(v[ix[n]] for v in rows)==last[m]
                assert sum(v[ix['units_served']] for v in rows if v[2]<=3)==last['lowcap_work_units'] and sum(v[ix['units_served']] for v in rows if v[2]>=5)==last['highcap_work_units']
                for v in rows:
                    assert v[ix['role_member']]==int(uniform(int(seed),0,v[0],401)<prop)
                    assert v[ix['potential_skill']]==(8 if uniform(int(seed),0,v[0],509)<.5 else 12)
                    assert v[ix['role_active_ticks']]<=v[ix['role_ticks']] and v[ix['role_units']]<=v[ix['units_served']]
                    assert v[ix['standby_time']]==standby*v[ix['role_ticks']]
                    assert v[ix['service_time']]+v[ix['standby_time']]<=100*v[ix['adult_actions']]
            for sex,s in [(0,'f'),(1,'m')]:
                pop=np.zeros(T+2,int);ad=np.zeros(T+2,int)
                for v in rows:
                    if v[1]!=sex:continue
                    _,_,_,b,mo,fa,t,status,age,_,_,actions,_,_,mt,*_=v;assert t-b==age==actions
                    if b==0:assert mo==fa==-1 and mt==0
                    else:
                        assert ids[mo][1]==0 and ids[fa][1]==1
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
    print(r,len(by),'all ledgers, individual genealogies, reserve, adult histories, and labour accounting validated; 56 exact new replays',flush=True)
if __name__=='__main__':
    for r in ENVS:verify(r)
