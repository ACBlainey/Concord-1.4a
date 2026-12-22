import csv,json
from model074 import *
from model073_reference import trajectory as old_trajectory
records=[]
for d,drift,mode,policy in product(DIST,DRIFT,MODES,('none','peer')):
    response='both' if policy=='peer' else 'none'
    for seed in range(3901,3917):
        for a,b in zip(trajectory(seed,d,drift,mode,policy)[:4],old_trajectory(seed,d,drift,T,mode,response)):
            np.testing.assert_array_equal(a,b)
        records.append((d,drift,mode,policy,seed,'exact'))
with open(ROOT/'bridge_checks.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(('distance','drift','mode','policy','seed','result'));w.writerows(records)
print(f'{len(records)} exact full V073 trajectory bridges (all four original arrays)')
