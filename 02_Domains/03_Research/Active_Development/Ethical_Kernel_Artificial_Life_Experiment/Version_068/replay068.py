"""Replay first fresh seed of every physical context, using saved inputs."""
from rush068 import *
n=0
for cap,external in product(CAPS,LOSS):
    with np.load(ROOT/f'results_C{cap}_L{external}.npz',allow_pickle=False) as b:
        m=json.loads(str(b['metadata']));s=b['summaries'];w=b['waves'];t=b['traces'];inp=b['inputs']
    q=len(BRIDGE)
    for j,(d,source,scout,ledger,rule) in enumerate(m["contexts"]):
        a,c,z=simulate(cap,d,source,external,scout,ledger,rule,*inp[q])
        assert np.array_equal(a,s[j,q]) and np.array_equal(c,w[j,q]) and np.array_equal(z,t[j,q])
        n+=1
print(f"{n} exact fresh seed replays: full summaries, waves, traces matched.")
