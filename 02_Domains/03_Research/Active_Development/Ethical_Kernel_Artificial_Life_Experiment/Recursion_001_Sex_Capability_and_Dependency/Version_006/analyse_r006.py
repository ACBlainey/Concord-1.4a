import csv, pathlib, numpy as np
from collections import defaultdict
ROOT=pathlib.Path(__file__).resolve().parent
rows=list(csv.DictReader(open(ROOT/'seed_metrics.csv')))
metrics=['food_full','care_full','joint_full','active_joint','strict','reserve_end','harvest','unmet_food','care_requested','care_delivered','care_time','overhead','forgone_harvest','care_fraction']
groups=defaultdict(list)
for r in rows: groups[int(r['n']),int(r['onset']),r['arm'],float(r['amplitude']),r['split']].append(r)
summary=[]
for key,g in sorted(groups.items()):
    summary.append([*key,len(g),*[np.mean([float(r[m]) for r in g]) for m in metrics]])
with open(ROOT/'summary.csv','w') as f:
    writer=csv.writer(f);writer.writerow(['n','onset','arm','amplitude','split','worlds',*metrics]);writer.writerows(summary)
pairs=[]
# Paired mean differences and seed bootstrap intervals, independently split.
rng=np.random.default_rng(6006)
for n,onset in sorted({k[:2] for k in groups}):
 for a in sorted({k[3] for k in groups}):
  for split in ['discovery','holdout']:
   for arm,other in [('generalist','restricted'),('specialist','generalist'),('specialist','restricted')]:
    g={int(r['seed']):r for r in groups[n,onset,arm,a,split]}
    h={int(r['seed']):r for r in groups[n,onset,other,a,split]}
    assert g.keys()==h.keys()
    ix=rng.integers(0,len(g),(3000,len(g)))
    for metric in metrics:
     d=np.array([float(g[k][metric])-float(h[k][metric]) for k in sorted(g)])
     lo,hi=np.quantile(d[ix].mean(1),[.025,.975]); pairs.append([n,onset,a,split,arm,other,metric,len(g),d.mean(),lo,hi])
with open(ROOT/'paired.csv','w') as f:
 w=csv.writer(f);w.writerow(['n','onset','amplitude','split','arm','comparator','metric','worlds','mean_difference','bootstrap_95_lo','bootstrap_95_hi']);w.writerows(pairs)
print('DISCOVERY / HOLDOUT: joint fully provided periods (%); strict all-period feasibility (%); mean harvest and care delivery (%).')
for n,onset in sorted({k[:2] for k in groups}):
 print(f'CASE {n}, onset {onset}')
 for a in [.55,.65,.75,.85,1,1.15]:
  out=[]
  for arm in ['restricted','generalist','specialist']:
   for split in ['discovery','holdout']:
    g=groups[n,onset,arm,a,split]
    vals={m:np.mean([float(r[m]) for r in g]) for m in metrics}
    out.append(f'{arm[:3]} {split[0]} {vals["joint_full"]*100:.1f}/{vals["strict"]*100:.1f}/{vals["harvest"]:.1f}/{vals["care_fraction"]*100:.1f}')
  print(a,' | '.join(out))
