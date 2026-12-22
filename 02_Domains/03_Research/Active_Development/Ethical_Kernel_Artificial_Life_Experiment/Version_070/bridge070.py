import csv,json
from model070 import *
rows=[]
for scope in SCOPES:
    with np.load(ROOT.parent/'v069'/f'results_{scope}.npz',allow_pickle=False) as z:
        md=json.loads(str(z['metadata']));ctxs=[tuple(c) for c in md['contexts']]; seeds=md['seed_ids']; a=z['results']
        for rate,upkeep,policy in product(RATES,UPKEEP,('initial_only','ledger','invest_far')):
            j=ctxs.index((rate,upkeep,0,policy))
            for seed in range(3101,3117):
                i=seeds.index(seed);w,th=initial(seed)
                _,r=generation(w,th,0,scope,rate,upkeep,policy,environment(seed),0)
                np.testing.assert_array_equal(r,a[j,i,:LENGTH])
                rows.append((scope,rate,upkeep,policy,seed,'exact'))
with open(ROOT/'bridge_checks.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(('scope','error_rate','upkeep','policy','seed','status'));w.writerows(rows)
print(f'{len(rows)} exact first-generation prefixes ({len(rows)*LENGTH} cycles)')
