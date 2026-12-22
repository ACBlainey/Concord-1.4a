"""V067-S1 separate no-success correction runs."""
from rush067 import *
from functools import partial
if __name__=="__main__":
    with ProcessPoolExecutor(max_workers=2) as pool:
        for s in pool.map(partial(batch,sources=("truth","false_high"),prefix="supplement"),((0,0),(12,0))):print(s,flush=True)
