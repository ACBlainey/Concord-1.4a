import csv
from model077 import *
from model076_reference import trajectory as parent
records=[]
for regime,price,L,arm in product(EXPERIMENT_REGIMES,COSTS,DURATIONS,ARMS):
    for seed in range(4501,4505):
        for a,b in zip(trajectory(seed,regime,'truth','aid_only',arm,price,L)[:9],parent(seed,regime,'truth','aid_only',arm,price,L)):
            np.testing.assert_array_equal(a,b)
        records.append((regime,price,L,arm,seed,'exact'))
with open(ROOT/'bridge_checks.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(('regime','safety_price','duration','arm','seed','result'));w.writerows(records)
print(f'{len(records)} exact full V076 trajectories (all nine inherited arrays)')
