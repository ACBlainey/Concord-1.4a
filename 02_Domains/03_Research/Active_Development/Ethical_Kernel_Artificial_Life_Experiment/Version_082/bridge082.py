import model082 as m,model081_reference as old
from itertools import product
from concurrent.futures import ProcessPoolExecutor
import numpy as np
def bridge(args):
 r,paid=args
 for seed in range(5501,5517):
  for p in m.LEGACY:
   a=m.run(seed,r,paid,p);b=old.run(seed,r,paid,p)
   assert len(b)==18 and all(np.array_equal(x,y) for x,y in zip(a,b)),(seed,r,paid,p)
 return 128
if __name__=='__main__':
 with ProcessPoolExecutor(max_workers=4) as ex:print(sum(ex.map(bridge,product(old.REGIMES081,(0,1)))),'exact legacy bridges',flush=True)
