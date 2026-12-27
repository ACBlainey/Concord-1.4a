import numpy as np, csv, pathlib, hashlib
from model_r008 import POLICIES, SCENARIOS, CASES, METRICS, v, ON,T
ROOT=pathlib.Path(__file__).resolve().parent
splits=(('discovery',np.arange(32)),('holdout',np.arange(32,48)))
D={m:i for i,m in enumerate(METRICS)}
comparisons=('shock_food_unmet','shock_care_unmet','post_food_unmet','post_care_unmet','total_food_unmet','total_care_unmet','shock_joint_full','post_joint_full','total_joint_full','final_stock','training_forgone','qualified','max_recipient_gap','max_recipient_total_unmet','longest_joint_gap','stock_at_shock','qualified_at_shock')
def csv_save(name,header,rows):
 with open(ROOT/name,'w') as f:
  writer=csv.writer(f);writer.writerow(header);writer.writerows(rows)
def run():
 f=np.load(ROOT/'raw.npz');m=f['metrics'];bound=f['bounds']
 summary=[];paired=[];seed_rows=[]
 rng=np.random.default_rng(8008)
 for ci,n in enumerate(CASES):
  for ei,(a,d,l) in enumerate(SCENARIOS):
   for si,seed in enumerate(v.SEEDS):
    for pi,policy in enumerate(POLICIES):
     seed_rows.append([seed,'discovery' if si<32 else 'holdout',n,a,d,l,policy,int(bound[si,ci,ei,0]),int(bound[si,ci,ei,1]),*m[si,ci,ei,pi]])
   for split,ix in splits:
    for subset,sel in [('all',ix),('certified',ix[bound[ix,ci,ei,0]])]:
     if len(sel)==0:continue
     for pi,policy in enumerate(POLICIES):
      z=m[sel,ci,ei,pi]; mean=z.mean(axis=0)
      # Censored time-to-event fields: report observed conditional median and
      # event count separately, never average the -1 sentinel.
      for x in ('recovery_10_delay','refill_360_delay'):
       obs=z[:,D[x]]; mean[D[x]]=np.median(obs[obs>=0]) if np.any(obs>=0) else np.nan
      summary.append([n,a,d,l,policy,split,subset,len(sel),int(bound[sel,ci,ei,0].sum()),int(bound[sel,ci,ei,1].sum()),int((z[:,D['recovery_10_delay']]>=0).sum()),int((z[:,D['refill_360_delay']]>=0).sum()),*mean])
     for pi,oi in ((1,0),(2,0),(3,0),(2,1),(3,1),(3,2)):
      p=POLICIES[pi];o=POLICIES[oi];diff=m[sel,ci,ei,pi]-m[sel,ci,ei,oi]
      ix2=rng.integers(0,len(sel),(3000,len(sel)))
      for key in comparisons:
       vdiff=diff[:,D[key]];lo,hi=np.quantile(vdiff[ix2].mean(axis=1),[.025,.975])
       paired.append([n,a,d,l,split,subset,p,o,key,len(sel),vdiff.mean(),lo,hi])
 csv_save('seed_metrics.csv',['seed','split','n','amplitude','duration','extra_unavailability','policy','joint_bound_infeasible','material_bound_infeasible',*METRICS],seed_rows)
 csv_save('summary.csv',['n','amplitude','duration','extra_unavailability','policy','split','subset','worlds','certified_joint','certified_material','recovery_10_observed','refill_360_observed',*METRICS],summary)
 csv_save('paired.csv',['n','amplitude','duration','extra_unavailability','split','subset','policy','comparator','metric','worlds','mean_difference','bootstrap95_lo','bootstrap95_hi'],paired)
 for n,a,d,l in [(6,1.5,0,0),(12,1.5,0,0),(6,.45,40,0),(6,.45,40,.2),(6,.65,40,.2),(6,.85,40,.2),(12,.45,40,.2),(12,.65,40,.2),(12,.85,40,.2),(12,.65,20,.2)]:
  print('CASE',n,a,d,l)
  for r in summary:
   if tuple(r[:4])==(n,a,d,l) and r[5]=='holdout' and r[6]=='all':
    m1={k:r[12+i] for i,k in enumerate(METRICS)}
    print(r[4],'bound',r[8], 'rec',r[10], ' '.join(f'{x}={m1[x]:.1f}' for x in ('shock_food_unmet','shock_care_unmet','post_food_unmet','post_care_unmet','shock_joint_full','post_joint_full','qualified','qualified_at_shock','training_forgone','stock_at_shock','final_stock','longest_joint_gap','recovery_10_delay')))
if __name__=='__main__':run()
