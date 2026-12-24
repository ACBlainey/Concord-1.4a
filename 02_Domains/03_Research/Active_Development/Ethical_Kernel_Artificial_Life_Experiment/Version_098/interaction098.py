# Exploratory interaction contrast, added after prespecified results.
import csv,numpy as np
from model098 import *
r=np.random.default_rng(98002)
with np.load('raw_d16_scarce.npz') as z:m=z['metrics']
def get(n):return m[next(i for i,c in enumerate(CELLS) if c[0]==n and c[-2:]==(.3,1)),:,0]
x=get('sep_a4')-get('separation')-get('o_a4q1')+get('overlap')
with open('interaction098.csv','w',newline='') as f:
 w=csv.writer(f);w.writerow(['contrast','split','n','mean_pp','low95','high95'])
 for name,sl in [('discovery',slice(0,32)),('holdout',slice(32,48)),('all',slice(None))]:
  v=x[sl];a,b=np.percentile(v[r.integers(len(v),size=(2000,len(v)))].mean(1),[2.5,97.5]);w.writerow(['separation x aid',name,len(v),v.mean(),a,b])
