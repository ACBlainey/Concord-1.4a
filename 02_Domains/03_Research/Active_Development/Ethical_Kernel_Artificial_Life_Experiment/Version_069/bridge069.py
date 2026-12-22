"""Validate exact physical metrics against all 288 parent contexts on 16 parent seeds."""
from pathlib import Path
import csv,json
import numpy as np
from model069 import initial,physical,ROOT
parent=ROOT.parent/'v068'
rows=[]
for path in sorted(parent.glob('results_C*_L*.npz')):
    with np.load(path,allow_pickle=False) as z:
        md=json.loads(str(z['metadata'])); a=z['summaries']; seeds=md['seed_ids']; fields=md['summary_fields']
        assert fields
        for j,(d,source,scout,ledger,rule) in enumerate(md['contexts']):
            cap,loss=md['capacity'],md['external_loss_rate']
            for s in range(2801,2817):
                i=seeds.index(s); w,th=initial(s); assert list(z['inputs'][i,0])==w
                observed,g=physical(w,th,list(range(120)),cap,d,source=='mismatch',loss,scout,True,ledger,rule)
                dep,dead,h,t,pos,st,l,obs=observed
                actual=(dep,dep-dead,dead,h,t,h-t,st,l,obs)
                names=('departures','returns','deaths','harvest','travel','net','end_stock','external_loss','scout_observed_stock')
                expected=tuple(int(a[j,i,fields.index(k)]) for k in names)
                assert actual==expected,(path.name,j,s,actual,expected)
                rows.append((cap,loss,d,source,scout,ledger,rule,s,'exact'))
with open(ROOT/'bridge_checks.csv','w',newline='') as f:
    wr=csv.writer(f);wr.writerow(('capacity','external_loss','distance','source','scout','ledger','rule','seed','status'));wr.writerows(rows)
print(f'{len(rows)} exact matches of nine parent physical metrics across all contexts')
