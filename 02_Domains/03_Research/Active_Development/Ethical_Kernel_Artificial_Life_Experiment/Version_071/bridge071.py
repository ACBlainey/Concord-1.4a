from model071 import *
import csv
rows=[]
for scope in SCOPES:
    with np.load(ROOT.parent/'v070'/f'results_{scope}.npz',allow_pickle=False) as z:
        md=json.loads(str(z['metadata']));ctxs=[tuple(c) for c in md['contexts']];seeds=md['seed_ids'];a=z['results'];b=z['boundaries']
        for rate,cost,full in product(RATES,COSTS,FULL):
            j=ctxs.index((rate,UPKEEP,cost,'invest_far',full,True))
            for seed in range(3301,3317):
                i=seeds.index(seed);x,y,g,h=trajectory(seed,scope,rate,cost,full,'verify')
                np.testing.assert_array_equal(x,a[j,i]);np.testing.assert_array_equal(y,b[j,i]);assert not np.any(g) and not np.any(h)
                rows.append((scope,rate,cost,full,seed,'exact'))
with open(ROOT/'bridge_checks.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(('scope','error_rate','birth_cost','full','seed','status'));w.writerows(rows)
print(f'{len(rows)} exact complete parent trajectories; {len(rows)*CYCLES} cycles and {len(rows)*(GENS-1)} boundaries')
