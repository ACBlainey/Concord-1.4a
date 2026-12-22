import model083 as m, model082_reference as old
from itertools import product
from concurrent.futures import ProcessPoolExecutor
import numpy as np
def bridge(x):
 regime,paid=x
 for seed in range(5701,5717):
  for p in ('low10','pace48','hard','trip15'):
   a=m.run(seed,regime,paid,p+':count40');b=old.run(seed,regime,paid,p)
   assert len(b)==20 and all(np.array_equal(x,y) for x,y in zip(a,b)),(seed,regime,paid,p)
 return 64
if __name__=='__main__':
 with ProcessPoolExecutor(max_workers=4) as ex:print(sum(ex.map(bridge,product(old.REGIMES082,(0,1)))),'exact 20-array parent bridges',flush=True)
