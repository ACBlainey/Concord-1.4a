import model086 as m, model085_reference as old
from itertools import product
from concurrent.futures import ProcessPoolExecutor
import numpy as np
def bridge(x):
 regime,paid=x
 for seed in range(6301,6309):
  for p in m.ROUTES+('c4_pace_hi1',):
   a=m.run(seed,regime,paid,p+':R0');b=old.run(seed,regime,paid,p)
   assert len(b)==23 and all(np.array_equal(x,y) for x,y in zip(a,b)),(seed,regime,paid,p)
 return 40
if __name__=='__main__':
 with ProcessPoolExecutor(max_workers=4) as ex:print(sum(ex.map(bridge,product(m.REGIMES086,(0,1)))),'exact 23-array parent bridges',flush=True)
