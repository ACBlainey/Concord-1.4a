import csv
from model075 import *
from model074_reference import trajectory as old_trajectory,POLICIES as OLD_POLICIES
records=[]
for d,drift,mode,policy in product(DIST,DRIFT,('truth','need20','need100','fixed20'),OLD_POLICIES):
    for seed in range(4101,4109):
        for a,b in zip(trajectory(seed,constant_schedule(d,drift),mode,policy)[:6],old_trajectory(seed,d,drift,mode,policy)):
            np.testing.assert_array_equal(a,b)
        records.append((d,drift,mode,policy,seed,'exact'))
with open(ROOT/'bridge_checks.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(('distance','drift','mode','policy','seed','result'));w.writerows(records)
print(f'{len(records)} exact full V074 trajectories (all six original arrays)')
