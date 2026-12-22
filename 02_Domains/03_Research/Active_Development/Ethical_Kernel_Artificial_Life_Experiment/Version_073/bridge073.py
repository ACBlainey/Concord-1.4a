from model073 import *
import csv
rows=[]
for d in DIST:
    with np.load(ROOT.parent/'v072'/f'results_D{d}.npz',allow_pickle=False) as z:
        md=json.loads(str(z['metadata']));ctxs=[tuple(c) for c in md['contexts']];seeds=md['seed_ids'];a=z['results'];b=z['individuals']
        for drift,mode,response in product(DRIFT,('truth','fixed20'),RESPONSES):
            j=ctxs.index((drift,'truth20' if mode=='truth' else 'theft20',response))
            for seed in range(3701,3717):
                i=seeds.index(seed);r,s,*_=trajectory(seed,d,drift,16,mode,response)
                np.testing.assert_array_equal(r,a[j,i]);np.testing.assert_array_equal(s,b[j,i]);rows.append((d,drift,mode,response,seed,'exact'))
with open(ROOT/'bridge_checks.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(('distance','drift','mode','response','seed','status'));w.writerows(rows)
print(f'{len(rows)} complete exact V072 trajectories, {len(rows)*ROUNDS} round records, {len(rows)*N} final individual records')
