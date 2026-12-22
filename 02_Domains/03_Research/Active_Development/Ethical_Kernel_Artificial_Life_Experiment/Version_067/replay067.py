"""Reproduce first seed of every context using archived input arrays."""
from rush067 import *
n=0
for prefix,caps,renews in [('results',CAPS,RENEW),('supplement',(0,12),(0,))]:
    for cap,renew in product(caps,renews):
        with np.load(ROOT/f'{prefix}_C{cap}_R{renew}.npz',allow_pickle=False) as b:
            m=json.loads(str(b['metadata']));s=b['summaries'];w=b['waves'];t=b['traces'];inp=b['inputs']
        for j,(d,source,feedback,rule) in enumerate(m['contexts']):
            a,c,z=simulate(cap,d,source,renew,feedback,rule,*inp[0])
            assert np.array_equal(a,s[j,0]) and np.array_equal(c,w[j,0]) and np.array_equal(z,t[j,0])
            n+=1
print(f'{n} exact replay checks: first seed of every primary and supplement context; summary, waves and full tick trace match saved evidence.')
