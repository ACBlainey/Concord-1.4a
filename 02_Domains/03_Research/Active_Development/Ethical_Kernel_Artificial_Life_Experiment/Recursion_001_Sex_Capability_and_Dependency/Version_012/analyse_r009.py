"""V009 summary and paired analyses. Exact raw records are uint8."""
import numpy as np,csv,pathlib
from generate_r009 import SEEDS,AMPS,T,S
ROOT=pathlib.Path(__file__).resolve().parent
GEOS=('aligned','scrambled'); SCENARIOS=('quiet','B_interruption','equipment_half','specialist_half','infra_half','transport_cut'); POLICIES=('local','materials','network','mobile')
FIELDS=('demand','arrival_A','arrival_B','accepted_A','accepted_B','expired_A','expired_B','overflow_A','overflow_B','start_A','start_B','end_A','end_B','used_A','used_B','equipment','specialist','infra','used_equipment','used_specialist','used_infra','delivered','host_service','import_A','import_B','import_specialist','remote_origin','remote_host','transport','transport_capacity')
F={x:i for i,x in enumerate(FIELDS)}
SHAPE=(48,2,4,6,4,120,4,30); BSHAPE=(48,2,4,6,3)
METRICS=('pre_unmet','shock_unmet','post_unmet','total_unmet','pre_full_periods','shock_full_periods','post_full_periods','total_full_periods','strict_full_shock','strict_full_total','max_region_unmet','max_region_shortage_fraction','recovery_delay','end_A','end_B','expired_A','expired_B','overflow_A','overflow_B','transport_used','shock_transport_used','shock_transport_full_periods','remote_service','mobile_specialist','shock_stock_abundant_deficit_periods','shock_all_complements_abundant_deficit_periods','shock_unused_equipment_at_deficit','shock_unused_specialist_at_deficit','shock_unused_infra_at_deficit','shock_end_A_at_deficit','shock_end_B_at_deficit')
M={x:i for i,x in enumerate(METRICS)}
def savecsv(name,header,rows):
 with open(ROOT/name,'w') as f:
  wr=csv.writer(f);wr.writerow(header);wr.writerows(rows)
def run():
 raw=np.memmap(ROOT/'raw.bin',dtype='uint8',mode='r',shape=SHAPE)
 bound=np.fromfile(ROOT/'bounds.bin',dtype='<u2').reshape(BSHAPE)
 # Every matched pre-shock scenario prefix equals quiet; transport cap is unchanged there.
 for e in range(1,6):
  assert np.array_equal(raw[:,:,:,e,:,:40],raw[:,:,:,0,:,:40])
 # Aggregate exogenous quantities equal across placements across all policy arms.
 for name in ('demand','arrival_A','arrival_B','equipment','specialist','infra'):
  assert np.array_equal(raw[:,0,...,F[name]].sum(axis=-1),raw[:,1,...,F[name]].sum(axis=-1))
 # Recompute metrics in batches for low memory.
 metrics=np.empty(SHAPE[:5]+(len(METRICS),),dtype=np.float64)
 for a in np.ndindex(SHAPE[:5]):
  x=raw[a].astype(np.int16);d=x[:,:,F['demand']];out=x[:,:,F['delivered']];unmet=d-out;total=unmet.sum(axis=1);full=(total==0);shock=slice(40,80);recover=slice(80,120);pre=slice(0,40)
  hit=np.flatnonzero(np.convolve(full[recover].astype(int),np.ones(10,dtype=int),'valid')==10)
  pre_A=(x[:,:,F['start_A']]-x[:,:,F['expired_A']]+x[:,:,F['accepted_A']]).sum(axis=1)
  pre_B=(x[:,:,F['start_B']]-x[:,:,F['expired_B']]+x[:,:,F['accepted_B']]).sum(axis=1)
  ab=(pre_A>=48)&(pre_B>=48); cap=(x[:,:,F['equipment']].sum(axis=1)>=48)&(x[:,:,F['specialist']].sum(axis=1)>=48)&(x[:,:,F['infra']].sum(axis=1)>=48)
  missing=(~full[shock]); transit=x[:,:,F['transport']].sum(axis=1)
  def su(name):return x[:,:,F[name]].sum()
  def unused(offered,used):return ((x[shock,:,F[offered]]-x[shock,:,F[used]]).sum(axis=1)*missing).sum()
  vals=[total[pre].sum(),total[shock].sum(),total[recover].sum(),total.sum(),full[pre].sum(),full[shock].sum(),full[recover].sum(),full.sum(),full[shock].all(),full.all(),unmet.sum(axis=0).max(),(unmet.sum(axis=0)/d.sum(axis=0)).max(),int(hit[0]) if len(hit) else -1,
   x[-1,:,F['end_A']].sum(),x[-1,:,F['end_B']].sum(),su('expired_A'),su('expired_B'),su('overflow_A'),su('overflow_B'),transit.sum(),transit[shock].sum(),(transit[shock]==x[shock,0,F['transport_capacity']]).sum(),su('remote_origin'),su('import_specialist'),
   (ab[shock]&missing).sum(),(ab[shock]&cap[shock]&missing).sum(),unused('equipment','used_equipment'),unused('specialist','used_specialist'),unused('infra','used_infra'),(x[shock,:,F['end_A']].sum(axis=1)*missing).sum(),(x[shock,:,F['end_B']].sum(axis=1)*missing).sum()]
  metrics[a]=vals
  b=bound[a[:4]]
  assert 1920-total[shock].sum()<=b[1]
  assert not (b[2] and full[shock].all())
 print('PASS readback prefix equality, aggregate matching and bound checks',flush=True)
 summary=[];seeds=[];pairs=[];rng=np.random.default_rng(9009)
 splits=(('discovery',np.arange(32)),('holdout',np.arange(32,48)))
 compmetrics=('shock_unmet','total_unmet','post_unmet','shock_full_periods','max_region_unmet','max_region_shortage_fraction','shock_transport_used','expired_A','expired_B','overflow_A','overflow_B','shock_all_complements_abundant_deficit_periods')
 for gi,g in enumerate(GEOS):
  for ai,amp in enumerate(AMPS):
   for ei,e in enumerate(SCENARIOS):
    for pi,p in enumerate(POLICIES):
     for si,seed in enumerate(SEEDS):
      seeds.append([seed,'discovery' if si<32 else 'holdout',g,amp,e,p,*bound[si,gi,ai,ei],*metrics[si,gi,ai,ei,pi]])
     for split,ix in splits:
      z=metrics[ix,gi,ai,ei,pi]; mean=z.mean(axis=0); rec=z[:,M['recovery_delay']]; mean[M['recovery_delay']]=np.median(rec[rec>=0]) if (rec>=0).any() else np.nan
      b=bound[ix,gi,ai,ei]
      summary.append([g,amp,e,p,split,len(ix),*b.mean(axis=0),int(b[:,2].sum()),int((rec>=0).sum()),*mean])
    for split,ix in splits:
     for p,o in ((1,0),(2,1),(3,2),(3,0)):
      diff=metrics[ix,gi,ai,ei,p]-metrics[ix,gi,ai,ei,o]
      boot=rng.integers(0,len(ix),(3000,len(ix)))
      for k in compmetrics:
       v=diff[:,M[k]];lo,hi=np.quantile(v[boot].mean(axis=1),[.025,.975])
       pairs.append([g,amp,e,split,POLICIES[p],POLICIES[o],k,len(ix),v.mean(),lo,hi,int((v<0).sum()),int((v==0).sum()),int((v>0).sum())])
 # spatial effect separately within each fixed arm, as scrambled minus aligned.
 spatial=[]
 for ai,amp in enumerate(AMPS):
  for ei,e in enumerate(SCENARIOS):
   for pi,p in enumerate(POLICIES):
    for split,ix in splits:
     diff=metrics[ix,1,ai,ei,pi]-metrics[ix,0,ai,ei,pi]
     boot=rng.integers(0,len(ix),(3000,len(ix)))
     for k in compmetrics:
      v=diff[:,M[k]];lo,hi=np.quantile(v[boot].mean(1),[.025,.975]);spatial.append([amp,e,p,split,k,len(ix),v.mean(),lo,hi,int((v<0).sum()),int((v==0).sum()),int((v>0).sum())])
 savecsv('summary.csv',['geography','amplitude','scenario','policy','split','worlds','ideal_shock_delivery','aggregate_upper_bound','impossible_fraction','impossible_worlds','recovery_observed',*METRICS],summary)
 savecsv('seed_metrics.csv',['seed','split','geography','amplitude','scenario','policy','ideal_shock_delivery','aggregate_upper_bound','impossible',*METRICS],seeds)
 savecsv('paired.csv',['geography','amplitude','scenario','split','policy','comparator','metric','worlds','mean_difference','bootstrap95_lo','bootstrap95_hi','negative','equal','positive'],pairs)
 savecsv('spatial_paired.csv',['amplitude','scenario','policy','split','metric','worlds','scrambled_minus_aligned','bootstrap95_lo','bootstrap95_hi','negative','equal','positive'],spatial)
 np.savez_compressed(ROOT/'metrics.npz',metrics=metrics,bounds=bound,fields=METRICS,seeds=SEEDS,geographies=GEOS,amplitudes=AMPS,scenarios=SCENARIOS,policies=POLICIES)
 for ai,amp in enumerate(AMPS):
  for gi,g in enumerate(GEOS):
   for ei,e in enumerate(SCENARIOS):
    z=metrics[32:,gi,ai,ei]; b=bound[32:,gi,ai,ei]
    print(g,amp,e,'bound_fail',int(b[:,2].sum()),'bound_delivery',f'{b[:,0].mean():.1f}','firm_bound',f'{b[:,1].mean():.1f}','shock percent served',*[round(100*(1-z[:,p,M['shock_unmet']].mean()/1920),2) for p in range(4)],'full shock',*[int(z[:,p,M['strict_full_shock']].sum()) for p in range(4)],'post shortage',*[round(z[:,p,M['post_unmet']].mean(),1) for p in range(4)])
if __name__=='__main__':run()
