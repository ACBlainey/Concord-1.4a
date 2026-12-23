"""Explicitly post-hoc contrast: asynchronous worst-region benefit vs total survival."""
import csv,numpy as np
r=list(csv.DictReader(open('seeds095.csv')))
def select(m):
    return [v for v in r if int(v['D'])==16 and float(v['P'])==0 and v['mode']==m and int(v['L'])==0 and int(v['C'])==0 and int(v['F'])==0]
rng=np.random.default_rng(95099)
with open('diagnostic095.csv','w',newline='') as f:
    o=csv.writer(f);o.writerow(['contrast','split','metric','delta','low95','high95','n'])
    for metric in ('survival','min_region_survival','wealth'):
        for sp in ('discovery','holdout'):
            a={v['seed']:float(v[metric]) for v in select('dedicated2_independent2') if v['split']==sp}
            b={v['seed']:float(v[metric]) for v in select('independent4') if v['split']==sp}
            x=np.array([a[k]-b[k] for k in sorted(a)]);lo,hi=np.percentile(x[rng.integers(0,len(x),(2000,len(x)))].mean(axis=1),[2.5,97.5])
            o.writerow(['async dedicated2_independent2 minus independent4',sp,metric,x.mean(),lo,hi,len(x)])
