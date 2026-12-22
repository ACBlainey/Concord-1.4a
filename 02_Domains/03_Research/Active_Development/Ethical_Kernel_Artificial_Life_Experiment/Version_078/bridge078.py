import csv
from model078 import *
from model077_reference import trajectory as parent
records=[]
for regime,arm,(breadth,paid) in product(EXPERIMENT_REGIMES,FRESH_ARMS,CONFIGS):
    for seed in range(4701,4705):
        for a,b in zip(trajectory(seed,regime,'truth','aid_only',arm,1,6,breadth=breadth,paid=paid)[:11],parent(seed,regime,'truth','aid_only',arm,1,6,breadth=breadth,paid=paid)):
            np.testing.assert_array_equal(a,b)
        records.append((regime,arm,breadth,paid,seed,'exact'))
with open(ROOT/'bridge_checks.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(('regime','arm','breadth','paid','seed','result'));w.writerows(records)
print(f'{len(records)} exact full V077 trajectories (all eleven inherited arrays)')
