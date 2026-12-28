"""Fixed V011 metrics, exact baseline comparisons, paired bootstrap and hypothetical two-case crossing."""
import numpy as np, pathlib,csv
from analyse_r010 import FIELDS as OLD_FIELDS,SHAPE as OLD_SHAPE
ROOT=pathlib.Path(__file__).resolve().parent
SEEDS=np.arange(8301,8349); GEOS=('aligned','scrambled'); AMPS=(.7,1.1,1.3); AMPIX=(0,2,3)
SCENARIOS=('quiet','primary_loss','alternate_loss','common_mode','primary_transport')
POLICIES=('single_no_reserve','single_reserve','split25_c0','split25_c1','split25_c3','split50_c0','split50_c1','split50_c3')
FRACS=(0,0,1,1,1,2,2,2);COSTS=(0,0,0,1,3,0,1,3)
FIELDS=(*OLD_FIELDS,'gross_primary','gross_alternate','lost_primary','lost_alternate','maintenance_B')
F={k:i for i,k in enumerate(FIELDS)}
SHAPE=(48,2,3,5,8,120,4,49); BSHAPE=SHAPE[:5]+(3,)
METS=('pre_unmet','shock_unmet','post_unmet','total_unmet','strict_shock','strict_total','max_region_unmet','max_region_shortage_fraction','recovery_delay','onset_B','onset_usable_B','shock_B_arrival','shock_B_used','pre_maintenance','shock_maintenance','post_maintenance','total_maintenance','shock_lost_primary','shock_lost_alternate','pre_reserve_moves','pre_service_moves','shock_service_moves','all_expired_B','all_discard_B','end_B','shock_full_periods','pre_full_periods','post_full_periods')
M={k:i for i,k in enumerate(METS)}
def csvsave(name,header,rows):
 with open(ROOT/name,'w') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
def run(old_path):
 raw=np.memmap(ROOT/'raw011.bin',mode='r',dtype=np.uint8,shape=SHAPE)
 old=np.memmap(old_path,mode='r',dtype=np.uint8,shape=OLD_SHAPE)
 bound=np.fromfile(ROOT/'bounds011.bin',dtype='<u2').reshape(BSHAPE)
 count=0
 for p,op in [(0,0),(1,4)]:
  for e,oe in [(0,0),(1,1),(2,0),(3,1),(4,2)]:
   assert np.array_equal(raw[:,:,:,e,p,:,:,:44],old[:,:,:,oe,op]);count+=48*2*3*120*4*44
 print('PASS exact V010 mobile and reserve-only matched controls:',count,'uint8 fields',flush=True)
 for e in (1,2,3,4):
  assert np.array_equal(raw[:,:,:,e,:,:40],raw[:,:,:,0,:,:40])
 for p in (2,5):
  for e in (0,3):
   assert np.array_equal(raw[:,:,:,e,p,:,:,:44],raw[:,:,:,e,1,:,:,:44])
 print('PASS matched pre-event prefixes and zero-overhead split service equivalence quiet/common-mode',flush=True)
 inp=np.fromfile(ROOT/'worlds.bin',dtype=np.uint8).reshape(48,2,4,120,4,6)[:,:,[0,2,3]]
 for p in range(8):
  for e in range(5):
   x=raw[:,:,:,e,p].astype(np.int16)
   gross=inp[...,2].astype(np.int16);q=gross*FRACS[p]//4
   lp=np.zeros_like(gross);lq=lp.copy()
   if e in (1,3,4):lp[...,40:80,:]=(gross-q)[...,40:80,:]
   if e in (2,3):lq[...,40:80,:]=q[...,40:80,:]
   maint=np.minimum(gross-lp-lq,COSTS[p])
   for field,v in [('gross_primary',gross-q),('gross_alternate',q),('lost_primary',lp),('lost_alternate',lq),('maintenance_B',maint),('arrival_B',gross-lp-lq-maint)]:
    assert np.array_equal(x[...,F[field]],v),(p,e,field)
   assert np.array_equal(x[...,F['end_B']],x[...,36:44].sum(-1))
   assert np.array_equal(x[...,F['recovered_overflow_source']].sum(-1),x[...,F['fresh_reserve_received']].sum(-1))
   assert np.array_equal(x[...,F['aged_reserve_sent']].sum(-1),x[...,F['aged_reserve_received']].sum(-1))
   trans=x[...,F['transport']].sum(-1)+x[...,F['reserve_movements']].sum(-1)
   assert (trans<=x[...,0,F['transport_capacity']]).all()
 print('PASS independent gross production, losses, maintenance, net input, reserve and movement checks',flush=True)
 metrics=np.empty(SHAPE[:5]+(len(METS),),float)
 for ix in np.ndindex(SHAPE[:5]):
  x=raw[ix].astype(np.int16);d=x[...,F['demand']];unmet=d-x[...,F['delivered']];tot=unmet.sum(1);full=tot==0
  pre=slice(0,40);shock=slice(40,80);post=slice(80,120);stock=x[39,:,F['end_B']];expiry=x[39,:,F['B_expiry_offset_1']]
  recover=np.flatnonzero(np.convolve(full[post].astype(int),np.ones(10,dtype=int),'valid')==10)
  def su(k,sl=slice(None)):return x[sl,:,F[k]].sum()
  metrics[ix]=[tot[pre].sum(),tot[shock].sum(),tot[post].sum(),tot.sum(),full[shock].all(),full.all(),unmet.sum(0).max(),(unmet.sum(0)/d.sum(0)).max(),int(recover[0]) if len(recover) else -1,stock.sum(),(stock-expiry).sum(),su('arrival_B',shock),su('used_B',shock),su('maintenance_B',pre),su('maintenance_B',shock),su('maintenance_B',post),su('maintenance_B'),su('lost_primary',shock),su('lost_alternate',shock),su('reserve_movements',pre),su('transport',pre),su('transport',shock),su('expired_B'),su('final_discarded_B'),x[-1,:,F['end_B']].sum(),full[shock].sum(),full[pre].sum(),full[post].sum()]
  assert 1920-tot[shock].sum()<=bound[ix][1]
  if bound[ix][2]: assert not full[shock].all()
 splits=(('discovery',np.arange(32)),('holdout',np.arange(32,48)))
 summary=[];pairs=[];seed_rows=[];threshold=[];rng=np.random.default_rng(10011)
 contrasts=[(0,1),*[(p,1) for p in range(2,8)],(3,2),(4,2),(4,3),(6,5),(7,5),(7,6),(5,2),(6,3),(7,4)]
 compare=[M[k] for k in ('pre_unmet','shock_unmet','post_unmet','total_unmet','onset_usable_B','shock_B_arrival','total_maintenance','max_region_shortage_fraction','pre_reserve_moves')]
 for gi,g in enumerate(GEOS):
  for ai,a in enumerate(AMPS):
   for ei,e in enumerate(SCENARIOS):
    for pi,p in enumerate(POLICIES):
     for si,seed in enumerate(SEEDS):
      seed_rows.append([seed,'discovery' if si<32 else 'holdout',g,a,e,p,*bound[si,gi,ai,ei,pi],*metrics[si,gi,ai,ei,pi]])
     for split,ids in splits:
      z=metrics[ids,gi,ai,ei,pi];b=bound[ids,gi,ai,ei,pi];avg=z.mean(0);r=z[:,M['recovery_delay']];avg[M['recovery_delay']]=np.median(r[r>=0]) if (r>=0).any() else np.nan
      summary.append([g,a,e,p,split,len(ids),int(b[:,2].sum()),b[:,0].mean(),b[:,1].mean(),int((r>=0).sum()),*avg])
    for split,ids in splits:
     for p,o in contrasts:
      delta=metrics[ids,gi,ai,ei,p]-metrics[ids,gi,ai,ei,o]
      bootstrap=rng.integers(0,len(ids),(3000,len(ids)))
      for k in compare:
       v=delta[:,k];lo,hi=np.quantile(v[bootstrap].mean(1),[.025,.975])
       pairs.append([g,a,e,split,POLICIES[p],POLICIES[o],METS[k],len(ids),v.mean(),lo,hi,int((v<0).sum()),int((v==0).sum()),int((v>0).sum())])
      if ei:
       quiet=(metrics[ids,gi,ai,0,p,M['total_unmet']]-metrics[ids,gi,ai,0,o,M['total_unmet']]).mean()
       shock=delta[:,M['total_unmet']].mean()
       if shock==quiet:cross=np.nan;status='equal_all' if quiet==0 else ('always_lower' if quiet<0 else 'always_higher')
       else:
        cross=quiet/(quiet-shock)
        if 0<=cross<=1:status='crossing'
        else:cross=np.nan;status='always_lower' if quiet<0 and shock<0 else 'always_higher'
       threshold.append([g,a,e,split,POLICIES[p],POLICIES[o],quiet,shock,cross,status])
 csvsave('summary.csv',['geography','amplitude','scenario','policy','split','worlds','infeasible_worlds','mean_ideal_shock_delivery','mean_aggregate_upper_bound','recovery_observed',*METS],summary)
 csvsave('seed_metrics.csv',['seed','split','geography','amplitude','scenario','policy','ideal_shock_delivery','aggregate_upper_bound','impossible',*METS],seed_rows)
 csvsave('paired.csv',['geography','amplitude','scenario','split','policy','comparator','metric','worlds','mean_difference','bootstrap95_lo','bootstrap95_hi','negative','equal','positive'],pairs)
 csvsave('crossings.csv',['geography','amplitude','shock_case','split','policy','comparator','quiet_total_unmet_difference','crisis_total_unmet_difference','hypothetical_crossing_frequency','status'],threshold)
 np.savez_compressed(ROOT/'metrics.npz',metrics=metrics,bounds=bound,fields=METS,seeds=SEEDS,geographies=GEOS,amplitudes=AMPS,scenarios=SCENARIOS,policies=POLICIES)
 print('PASS all paired summaries, recovery censoring, aggregate bounds and two-case arithmetic',flush=True)
if __name__=='__main__':
 import sys
 run(sys.argv[1] if len(sys.argv)>1 else ROOT/'raw010.bin')
