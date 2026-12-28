"""V009 exogenous matched regional worlds, preregistered."""
import pathlib,numpy as np
ROOT=pathlib.Path(__file__).resolve().parent
SEEDS=np.arange(8301,8349); AMPS=np.array([.7,.9,1.1,1.3]); T=120; S=4
# input channels demand, stock A/B arrivals, K/L/U offered per-period capacity
def generate():
 x=np.empty((len(SEEDS),2,len(AMPS),T,S,6),dtype=np.uint8)
 for i,seed in enumerate(SEEDS):
  r=np.random.default_rng(int(seed)+100000)
  demand_order=r.permutation(S)
  scrambled=np.array([r.permutation(S) for _ in range(5)])
  variability=r.uniform(.8,1.2,(T,5,S))
  ranked=np.array([8,13,17,24])[None,None,:]*variability
  for g in range(2):
   for a,amp in enumerate(AMPS):
    x[i,g,a,:,:,0]=0
    x[i,g,a,:,demand_order,0]=np.array([8,10,14,16])[:,None]
    for j in range(5):
     perm=demand_order if g==0 else scrambled[j]
     for k,site in enumerate(perm):x[i,g,a,:,site,j+1]=np.floor(ranked[:,j,k]*amp).astype(np.uint8)
  assert np.array_equal(x[i,0].sum(axis=-2),x[i,1].sum(axis=-2))
 assert np.all(x[...,0].sum(axis=-1)==48)
 x.tofile(ROOT/'worlds.bin')
 print('PASS exogenous aggregate daily match for each geography/seed/amplitude; inputs',x.shape,flush=True)
if __name__=='__main__':generate()
