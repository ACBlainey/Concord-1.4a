from model_r002 import *
import csv,gzip
from collections import defaultdict
from pathlib import Path
def verify(r):
    with np.load(f'raw_r{r:.2f}.npz') as z:
        a=z['series'];assert np.array_equal(z['seeds'],SEEDS) and list(z['metrics'])==MET and list(z['designs'])==[d[0] for d in D]
    k=lambda n:a[...,MET.index(n)].astype(np.int64)
    assert np.all(k('population')==60+k('births')-k('starved')-k('aged'))
    assert np.all(k('food')==k('food')[:,:,0,None]+k('regrown')-k('eaten'))
    assert np.all(k('body_energy')==840+k('eaten')-k('spent')-k('lost'))
    assert np.all(k('proposals')==k('births')+k('blocked_mate')+k('blocked_consent')+k('blocked_space'))
    assert np.all(k('dependent')+k('mature')==k('population'))
    assert np.all(k('adult_f')+k('adult_m')==k('mature'))
    assert np.all(k('births')==k('matured_births')+k('immature_deaths')+k('dependent'))
    assert np.all(k('care_requests')==k('care_delivered')+k('care_unmet'))
    assert np.all(k('care_delivered')==k('f_given')+k('m_given'))
    assert np.all(k('f_actions')+k('m_actions')==k('f_adult_actions')+k('m_adult_actions')+k('child_actions'))
    for sex,g in [('f','female'),('m','male')]:assert np.all(k(g)==30+k(sex+'_birth')-k(sex+'_starved')-k(sex+'_aged'))
    ref=Path('../r001')/f'raw_r{r:.2f}.npz'
    with np.load(ref) as z:
        names=[row[0] for row in z['designs']];assert np.array_equal(z['seeds'],SEEDS)
        for new,prev in [('H_base','pair_r68'),('A_base','pair_d1_r68')]:
            j=[d[0] for d in D].index(new);i=names.index(prev)
            assert np.array_equal(a[j,:,:,:len(old.MET)],z['series'][i])
    print(r,'96 exact baseline time series matches',flush=True)
    prev={}
    with gzip.open(Path('../r001')/f'lives_r{r:.2f}.csv.gz','rt') as f:
        for v in csv.DictReader(f):
            if v['design'] in ('pair_r68','pair_d1_r68'):
                prev['H_base' if v['design']=='pair_r68' else 'A_base',int(v['seed']),int(v['id'])]=[v[q] for q in LIFE[:14]]
    by=defaultdict(list)
    with gzip.open(f'lives_r{r:.2f}.csv.gz','rt') as f:
        for v in csv.DictReader(f):
            design=v.pop('design');seed=int(v.pop('seed'))
            if (design,seed,int(v['id'])) in prev:assert prev.pop((design,seed,int(v['id'])))==[v[q] for q in LIFE[:14]]
            by[design,seed].append([x if key=='status' else int(x) for key,x in v.items()])
    assert not prev
    assert len(by)==len(D)*len(SEEDS)
    ix={m:i for i,m in enumerate(LIFE)}
    for j,d in enumerate(D):
        name,delta,Dm,growth,care,tc=d
        for k,seed in enumerate(SEEDS):
            rows=by[name,int(seed)];ss=a[j,k];last=dict(zip(MET,ss[-1]))
            ids={v[0]:v for v in rows}
            assert len(ids)==len(rows)==60+last['births'] and set(ids)==set(range(len(ids)))
            assert sum(v[7]=='alive' for v in rows)==last['population']
            assert sum(v[7]=='starved' for v in rows)==last['starved']
            assert sum(v[7]=='aged' for v in rows)==last['aged']
            assert sum(v[14]>=0 and v[3]>0 for v in rows)==last['matured_births']
            assert sum(v[14]<0 and v[7]!='alive' for v in rows)==last['immature_deaths']
            assert sum(v[15] for v in rows)==last['care_requests'] and sum(v[16] for v in rows)==sum(v[17] for v in rows)==last['care_delivered']
            assert sum(v[21] for v in rows)==last['orphan_ticks'] and sum(v[22] for v in rows)==last['child_harvest']
            for sex,s in [(0,'f'),(1,'m')]:
                life=[v for v in rows if v[1]==sex]
                assert sum(v[17] for v in life)==last[s+'_given'] and sum(v[18] for v in life)==last[s+'_care_events'] and sum(v[19] for v in life)==last[s+'_lost_cap']
                assert sum(v[20] for v in life)==last[s+'_adult_actions']
                pop=np.zeros(T+2,int);ad=np.zeros(T+2,int)
                for v in life:
                    _,_,cap,b,mo,fa,t,status,age,energy,harvest,actions,contrib,children,mt,req,rec,given,cev,lost,aa,orph,ch=v
                    assert t-b==age==actions and rec<=req and aa<=actions
                    if b==0:assert mo==fa==-1 and mt==0
                    else:
                        assert ids[mo][1]==0 and ids[fa][1]==1
                        for p in [ids[mo],ids[fa]]:
                            assert p[3]<b<=p[6] and 0<=p[14]<=b
                        if mt>=0:assert mt==b+Dm
                    pop[b]+=1
                    if mt>=0:ad[mt]+=1
                    if status!='alive':
                        pop[t]-=1
                        if mt>=0:ad[t]-=1
                assert np.array_equal(np.cumsum(pop)[:T+1],ss[:,MET.index('female' if sex==0 else 'male')])
                assert np.array_equal(np.cumsum(ad)[:T+1],ss[:,MET.index('adult_'+s)])
            if k in (0,32):
                ar,ev=simulate(int(seed),r,d);assert np.array_equal(ar,ss) and ev==rows
    print(r,len(by),'ledgers, individual genealogies, adult trajectories and care accounting verified; 48 exact new replays',flush=True)
if __name__=='__main__':
    for r in ENVS:verify(r)
