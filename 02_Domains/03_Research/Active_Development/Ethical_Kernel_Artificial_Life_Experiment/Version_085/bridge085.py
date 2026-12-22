import model085 as m, model084_reference as old
from itertools import product
from concurrent.futures import ProcessPoolExecutor
import numpy as np
def bridge(x):
 regime,paid=x
 for seed in range(6101,6109):
  for p in m.CONTROL085:
   a=m.run(seed,regime,paid,p);b=old.run(seed,regime,paid,p)
   assert len(b)==22 and all(np.array_equal(x,y) for x,y in zip(a,b)),(seed,regime,paid,p)
 return 40
if __name__=='__main__':
 with ProcessPoolExecutor(max_workers=4) as ex:print(sum(ex.map(bridge,product(old.REGIMES084,(0,1)))),'exact 22-array parent bridges',flush=True)
