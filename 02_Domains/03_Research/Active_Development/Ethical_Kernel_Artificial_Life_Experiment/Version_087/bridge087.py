import model087 as m, model086_reference as old
from itertools import product
from concurrent.futures import ProcessPoolExecutor
import numpy as np
def bridge(x):
 regime,paid=x
 for seed in range(6501,6509):
  for route,u,mode in [('A8Recur',0,'R'),('A8Recur',16,'R'),('A8Recur',24,'R'),('A8Recur',16,'P'),('c4_pace_hi1_strict',16,'R')]:
   a=m.run(seed,regime,paid,f'{route}:{u}:{mode}');b=old.run(seed,regime,paid,f'{route}:{mode}{u}')
   assert len(b)==26 and all(np.array_equal(x,y) for x,y in zip(a,b)),(seed,regime,paid,route,u,mode)
 return 40
if __name__=='__main__':
 with ProcessPoolExecutor(max_workers=4) as ex:print(sum(ex.map(bridge,product(m.REGIMES087,(0,1)))),'exact 26-array parent bridges',flush=True)
