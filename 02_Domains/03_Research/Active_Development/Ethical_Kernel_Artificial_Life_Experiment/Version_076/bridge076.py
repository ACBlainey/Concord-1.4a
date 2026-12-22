import csv
from model076 import *
from model075_reference import trajectory as parent
records=[]
for regime,mode,policy in product(REGIMES,MODES,POLICIES):
    for seed in range(4301,4305):
        for a,b in zip(trajectory(seed,regime,mode,policy)[:7],parent(seed,regime,mode,policy)):
            np.testing.assert_array_equal(a,b)
        records.append((regime,mode,policy,seed,'exact'))
with open(ROOT/'bridge_checks.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(('regime','mode','policy','seed','result'));w.writerows(records)
print(f'{len(records)} exact full V075 trajectories (all seven inherited arrays)')
