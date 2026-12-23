"""Post-hoc interrogation of the severe-home visitor funnel; no changes to model."""
import csv
import numpy as np
from model093 import *
from validate093 import stacked
d=stacked()
with open('diagnostic093.csv','w',newline='') as f:
    o=csv.writer(f);o.writerow(['env','severe_person_rounds','willing_affordable','suitable_neighbor','resident_vacancy','actual_visit'])
    for env in ('async','partial','sync'):
        with np.load(f'raw_{env}_c1.npz') as z:
            a=z['actions'][:,CELLS.index((0,4))];w=z['stocks'][:-1,CELLS.index((0,4))]
        p=risk(d,env).transpose(1,0,2)
        base=(w>0)&(p[:,:,HOME]==.85)
        willing=base&~d['alone'].transpose(1,0,2)&d['willing'].transpose(1,0,2)&(w>1)
        any_offer=np.zeros_like(base);any_free=np.zeros_like(base)
        for g in range(4):
            adj=np.isin((HOME-g)%4,[1,3]);pr=p[:,:,g,None]
            offer=adj&(pr<=TOL[d['tol'].transpose(1,0,2)])&(5*(1-pr)-1>1.5)
            vacancy=(a[:,:,HOME==g]==3).sum(axis=2)<12
            any_offer|=offer;any_free|=offer&vacancy[:,:,None]
        o.writerow([env,*[v.sum()/72 for v in (base,willing,willing&any_offer,willing&any_free,base&(a>=4))]])
