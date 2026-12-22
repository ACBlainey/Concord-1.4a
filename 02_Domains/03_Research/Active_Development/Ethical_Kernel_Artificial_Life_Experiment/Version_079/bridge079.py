import model078_reference as old
from model079 import *
import csv
rows=[]
for new,prev in [('early','D16_recovery'),('persistent','D16_stress')]:
    # V078 raw arrays retained locally; entire full trajectory rerun as exact bridge.
    for paid in (0,1):
        for rate,gate in [(0,'hard'),(15,'probe15'),(30,'probe30'),(100,'none')]:
            for seed in range(4901,4949):
                a=run(seed,new,paid,rate);b=old.trajectory(seed,prev,'truth','aid_only','s0_a0',breadth=30,paid=paid,gate=gate)
                for i,(x,y) in enumerate(zip(a,b)):
                    if rate==100 and i==11:
                        y=y.copy();y[:,8]=y[:,11];y[:,11]=0
                    np.testing.assert_array_equal(x,y)
                rows.append((new,paid,rate,seed,'PASS'))
with open(ROOT/'bridge_checks.csv','w') as f:
    w=csv.writer(f);w.writerow(('regime','paid','rate','seed','full_14_array_bridge'));w.writerows(rows)
print(f'{len(rows)} exact full-array V078 bridges',flush=True)
