import model080_reference as old
from model081 import *
import csv
def job(args):
    regime,paid,p,q=args
    rows=[]
    for seed in range(5301,5333):
        a=run(seed,regime,paid,p);b=old.run(seed,regime,paid,q)
        for x,y in zip(a,b):np.testing.assert_array_equal(x,y)
        rows.append((regime,paid,p,seed,'PASS'))
    return rows
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=8) as p:
        rows=[row for result in p.map(job,[(regime,paid,p,q) for regime,paid,(p,q) in product(REGIMES081,(0,1),(('hard','probe0'),('trip3','probe3'),('trip15','probe15'),('trip_adapt','adaptive_3_30_1')))]) for row in result]
    with open(ROOT/'bridge_checks.csv','w') as f:
        w=csv.writer(f);w.writerow(('regime','paid','policy','seed','full_16_array_bridge'));w.writerows(rows)
    print(f'{len(rows)} exact full-array V080 bridges',flush=True)
