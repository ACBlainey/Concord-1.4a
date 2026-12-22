import model084 as m, model083_reference as old
from itertools import product
from concurrent.futures import ProcessPoolExecutor
import numpy as np
def bridge(x):
 regime,paid=x
 for seed in range(5901,5909):
  for p in m.PARENT:
   a=m.run(seed,regime,paid,p);b=old.run(seed,regime,paid,p)
   assert len(b)==21 and all(np.array_equal(x,y) for x,y in zip(a,b)),(seed,regime,paid,p)
 return 48
if __name__=='__main__':
 with ProcessPoolExecutor(max_workers=4) as ex:print(sum(ex.map(bridge,product(old.REGIMES083,(0,1)))),'exact 21-array parent bridges',flush=True)
