import model088 as m, model087_reference as old
from itertools import product
from concurrent.futures import ProcessPoolExecutor
import numpy as np
def bridge(x):
 regime,paid=x
 for seed in range(6701,6709):
  for p in ['A8Recur:0:R','A8Recur:16:R','A8Recur:24:R','A8Recur:16:G4','A8Recur:16:F4']:
   a=m.run(seed,regime,paid,p);b=old.run(seed,regime,paid,p)
   assert len(b)==28 and all(np.array_equal(x,y) for x,y in zip(a,b)),(seed,regime,paid,p)
 return 40
if __name__=='__main__':
 with ProcessPoolExecutor(max_workers=4) as ex:print(sum(ex.map(bridge,product(m.REGIMES088,(0,1)))),'exact 28-array parent bridges',flush=True)
