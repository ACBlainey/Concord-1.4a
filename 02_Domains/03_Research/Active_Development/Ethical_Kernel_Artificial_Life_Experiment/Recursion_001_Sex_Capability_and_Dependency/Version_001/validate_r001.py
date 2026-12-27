"""Independent validation against archived aggregates and individual histories."""
from model_r001 import *
from collections import defaultdict
def verify(r):
    with np.load(f'raw_r{r:.2f}.npz') as z:
        a=z['series'];assert np.array_equal(z['seeds'],SEEDS) and np.array_equal(z['metrics'],MET) and np.array_equal(z['designs'],np.array(DESIGNS))
    k=lambda n:a[...,MET.index(n)].astype(np.int64)
    assert np.all(k('population')==60+k('births')-k('starved')-k('aged'))
    for s in ('f','m'):assert np.all(k('female' if s=='f' else 'male')==30+k(s+'_birth')-k(s+'_starved')-k(s+'_aged'))
    assert np.all(k('food')==k('food')[:,:,0,None]+k('regrown')-k('eaten'))
    assert np.all(k('body_energy')==840+k('eaten')-k('spent')-k('lost'))
    assert np.all(k('proposals')==k('births')+k('blocked_mate')+k('blocked_consent')+k('blocked_space'))
    assert np.all(k('population')==k('female')+k('male'))
    assert np.all(k('eaten')==k('f_eaten')+k('m_eaten'))
    by=defaultdict(list)
    with gzip.open(f'lives_r{r:.2f}.csv.gz','rt') as f:
        for row in csv.DictReader(f):
            d=row.pop('design');seed=int(row.pop('seed'));row={k:(v if k=='status' else int(v)) for k,v in row.items()};by[d,seed].append(row)
    assert len(by)==len(SEEDS)*len(DESIGNS)
    for j,design in enumerate(DESIGNS):
        name,radius,var,delta,fshare=design
        for i,seed in enumerate(SEEDS):
            rows=by[name,seed];series=a[j,i];last=dict(zip(MET,series[-1]));ids={v['id']:v for v in rows}
            assert len(ids)==len(rows)==60+last['births'] and set(ids)==set(range(len(ids)))
            assert sum(v['status']=='alive' for v in rows)==last['population']
            assert sum(v['status']=='starved' for v in rows)==last['starved']
            assert sum(v['status']=='aged' for v in rows)==last['aged']
            for sex,g in ((0,'f'),(1,'m')):
                s=[v for v in rows if v['sex']==sex]
                assert sum(v['birth']==0 for v in s)==30
                assert sum(v['birth']>0 for v in s)==last[g+'_birth']
                assert sum(v['actions'] for v in s)==last[g+'_actions']
                assert sum(v['harvest'] for v in s)==last[g+'_eaten']
                assert sum(v['contribution'] for v in s)==last[g+'_contrib']
                assert sum(v['children'] for v in s)==last[g+'_parent']
                assert sum(v['status']=='alive' for v in s)==last['female' if sex==0 else 'male']
            for v in rows:
                if not var:assert v['cap']==4
                else:
                    bound0=2-int(np.ceil(delta)) if v['sex']==0 else 2
                    bound1=6 if v['sex']==0 else 6+int(np.ceil(delta))
                    assert bound0<=v['cap']<=bound1
                assert v['last_tick']-v['birth']==v['age']==v['actions']
                if v['birth']==0:assert v['mother']==v['father']==-1
                else:
                    p=[ids[q] for q in (v['mother'],v['father']) if q>=0]
                    assert len(p)==(2 if radius else 1)
                    if v['mother']>=0:assert ids[v['mother']]['sex']==0
                    if v['father']>=0:assert ids[v['father']]['sex']==1
                    for par in p:assert par['birth']<v['birth']<=par['last_tick'] and par['id']<v['id']
            # reconstruct population for all 501 ticks from genealogy/death records
            for sex,g in ((0,'female'),(1,'male')):
                delta_live=np.zeros(T+2,int)
                for v in rows:
                    if v['sex']!=sex:continue
                    delta_live[v['birth']]+=1
                    if v['status']!='alive':delta_live[v['last_tick']]-=1
                assert np.array_equal(np.cumsum(delta_live)[:T+1],series[:,MET.index(g)])
            # two matched re-executions in each arm, exact aggregate and individual records
            if i in (0,32):
                b,e=simulate(int(seed),r,design)
                assert np.array_equal(series,b)
                assert len(e)==len(rows)
                assert all(list(v.values())==v2 for v,v2 in zip(rows,e))
    print(r,'all',len(by),'trajectory ledgers and genealogies verified;',2*len(DESIGNS),'exact replays',flush=True)
if __name__=='__main__':
    for r in ENVS:verify(r)
