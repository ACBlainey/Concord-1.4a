import model079_reference as old
from model080 import *
import csv
def job(args):
    regime,paid,rate=args
    rows=[]
    for seed in range(5101,5197):
        a=run(seed,regime,paid,f'probe{rate}');b=old.run(seed,regime,paid,rate)
        for x,y in zip(a,b):np.testing.assert_array_equal(x,y)
        rows.append((regime,paid,rate,seed,'PASS'))
    return rows
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=8) as p:
        rows=[row for result in p.map(job,product(('early','late','persistent'),(0,1),(0,1,3,15,30,100))) for row in result]
    with open(ROOT/'bridge_checks.csv','w') as f:
        w=csv.writer(f);w.writerow(('regime','paid','rate','seed','full_15_array_bridge'));w.writerows(rows)
    print(f'{len(rows)} exact full-array V079 bridges',flush=True)
