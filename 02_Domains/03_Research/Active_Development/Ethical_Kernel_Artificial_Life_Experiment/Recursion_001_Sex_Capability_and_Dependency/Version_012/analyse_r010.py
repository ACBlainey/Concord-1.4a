import numpy as np,csv,pathlib
from analyse_r009 import FIELDS as OLD_FIELDS,SHAPE as OLD_SHAPE
ROOT=pathlib.Path(__file__).resolve().parent
SEEDS=np.arange(8301,8349); GEOS=('aligned','scrambled'); AMPS=(.7,1.1,1.3); AMPIX=(0,2,3)
SCENARIOS=('quiet','B_interruption','B_and_transport_cut')
POLICIES=('baseline','post12_L2','post12_L10','post24_L2','post24_L10','post36_L2','post36_L10','pre36_L2','pre36_L10','post36_L30')
LEADS=(0,2,10,2,10,2,10,2,10,30); TARGETS=(0,12,12,24,24,36,36,36,36,36)
FIELDS=(*OLD_FIELDS,'recovered_overflow_source','fresh_reserve_received','aged_reserve_sent','aged_reserve_received','reserve_movements','final_discarded_B',*[f'B_expiry_offset_{i}' for i in range(1,9)])
F={x:i for i,x in enumerate(FIELDS)}
SHAPE=(48,2,3,3,10,120,4,44); BSHAPE=(48,2,3,3,3)
METS=('pre_unmet','shock_unmet','post_unmet','total_unmet','pre_full','shock_full','post_full','total_full','strict_shock','strict_total','max_region_unmet','max_region_shortage_fraction','recovery_delay','refill96_delay','onset_B','onset_usable_B','onset_expire_next','onset_target_regions','onset_min_B','shock_expired_B','shock_used_B','end_B','all_expired_B','pre_expired_B','pre_discard_B','all_discard_B','pre_service_moves','pre_reserve_moves','pre_total_moves','pre_movement_full_periods','shock_service_moves','shock_movement_full_periods','pre_recovered_overflow','pre_aged_transfer','pre_spare_B_at_deficit','pre_all_complements_abundant_deficit','pre_total_B_arrival','pre_usable_stock_avg','actual_reserve_active_periods')
M={k:i for i,k in enumerate(METS)}
def csvsave(name,header,rows):
 with open(ROOT/name,'w') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
def run():
 raw=np.memmap(ROOT/'raw010.bin',mode='r',dtype='uint8',shape=SHAPE)
 old=np.memmap(ROOT/'raw.bin',mode='r',dtype='uint8',shape=OLD_SHAPE)
 bound=np.fromfile(ROOT/'bounds010.bin',dtype='<u2').reshape(BSHAPE)
 count=0
 for a,orig in enumerate(AMPIX):
  for e in range(2):
   assert np.array_equal(raw[:,:,a,e,0,:,:,:30],old[:,:,orig,e,3]);count+=48*2*120*4*30
 for p,lead in enumerate(LEADS):
  if p:assert np.array_equal(raw[...,p,:40-lead,:,:],raw[...,0,:40-lead,:,:])
 for e in (1,2):
  assert np.array_equal(raw[:,:,:,e,:,:40],raw[:,:,:,0,:,:40])
 print('PASS exact V009 mobile baseline comparison',count,'uint8 fields; matched pre-warning and pre-shock prefixes',flush=True)
 # Verify raw age buckets and exact source/receipt accounting independently.
 assert np.array_equal(raw[...,36:44].sum(axis=-1),raw[...,F['end_B']])
 assert np.array_equal(raw[...,F['recovered_overflow_source']].sum(axis=-1),raw[...,F['fresh_reserve_received']].sum(axis=-1))
 assert np.array_equal(raw[...,F['aged_reserve_sent']].sum(axis=-1),raw[...,F['aged_reserve_received']].sum(axis=-1))
 metrics=np.empty(SHAPE[:5]+(len(METS),),float)
 for ix in np.ndindex(SHAPE[:5]):
  x=raw[ix].astype(np.int16);p=ix[-1]
  d=x[:,:,F['demand']];delivery=x[:,:,F['delivered']];unmet=d-delivery;tot=unmet.sum(1);full=tot==0
  pre=slice(0,40);shock=slice(40,80);post=slice(80,120)
  count=np.convolve(full[post].astype(int),np.ones(10,dtype=int),'valid');recover=np.flatnonzero(count==10)
  refill=np.flatnonzero(x[post,:,F['end_B']].sum(1)>=96)
  stock=x[39,:,F['end_B']];expiry=x[39,:,F['B_expiry_offset_1']]
  valid=stock-expiry
  service_moves=x[:,:,F['transport']].sum(1);res_move=x[:,:,F['reserve_movements']].sum(1);moves=service_moves+res_move
  availableA=(x[:,:,F['start_A']]-x[:,:,F['expired_A']]+x[:,:,F['accepted_A']]).sum(1)
  availableB=(x[:,:,F['start_B']]-x[:,:,F['expired_B']]+x[:,:,F['accepted_B']]).sum(1)
  abundant=(availableA>=48)&(availableB>=48)&(x[:,:,F['equipment']].sum(1)>=48)&(x[:,:,F['specialist']].sum(1)>=48)&(x[:,:,F['infra']].sum(1)>=48)
  def su(name,sl=slice(None)):return x[sl,:,F[name]].sum()
  metrics[ix]=[
   tot[pre].sum(),tot[shock].sum(),tot[post].sum(),tot.sum(),full[pre].sum(),full[shock].sum(),full[post].sum(),full.sum(),full[shock].all(),full.all(),
   unmet.sum(0).max(),(unmet.sum(0)/d.sum(0)).max(),int(recover[0]) if len(recover) else -1,int(refill[0]) if len(refill) else -1,
   stock.sum(),valid.sum(),expiry.sum(),(stock>=TARGETS[p]).sum(),stock.min(),su('expired_B',shock),su('used_B',shock),x[-1,:,F['end_B']].sum(),su('expired_B'),su('expired_B',pre),su('final_discarded_B',pre),su('final_discarded_B'),service_moves[pre].sum(),res_move[pre].sum(),moves[pre].sum(),(moves[pre]==24).sum(),service_moves[shock].sum(),(service_moves[shock]==x[shock,0,F['transport_capacity']]).sum(),su('recovered_overflow_source',pre),su('aged_reserve_sent',pre), # replaced below
   0,0,0,0,0]
  metrics[ix+(M['pre_spare_B_at_deficit'],)]=(x[pre,:,F['end_B']].sum(1)*~full[pre]).sum()
  metrics[ix+(M['pre_all_complements_abundant_deficit'],)]=(abundant[pre]&~full[pre]).sum()
  metrics[ix+(M['pre_total_B_arrival'],)]=su('arrival_B',pre)
  metrics[ix+(M['pre_usable_stock_avg'],)]=(x[pre,:,F['end_B']].sum(1)-x[pre,:,F['B_expiry_offset_1']].sum(1)).mean()
  metrics[ix+(M['actual_reserve_active_periods'],)]=(res_move[pre]>0).sum()
  assert (moves<=x[:,0,F['transport_capacity']]).all()
  assert 1920-tot[shock].sum()<=bound[ix[:4]][1]
 splits=(('discovery',np.arange(32)),('holdout',np.arange(32,48)))
 summary=[];pairs=[];seed_rows=[];rng=np.random.default_rng(10010)
 compare=tuple(M[x] for x in ('pre_unmet','shock_unmet','post_unmet','total_unmet','onset_B','onset_usable_B','shock_expired_B','pre_discard_B','all_expired_B','pre_reserve_moves','pre_total_moves','pre_full','max_region_shortage_fraction'))
 contrasts=[(p,0) for p in range(1,10)]+[(3,1),(5,3),(4,2),(6,4),(2,1),(4,3),(6,5),(9,6),(7,5),(8,6)]
 for gi,g in enumerate(GEOS):
  for ai,a in enumerate(AMPS):
   for ei,e in enumerate(SCENARIOS):
    for pi,p in enumerate(POLICIES):
     for si,seed in enumerate(SEEDS):
      seed_rows.append([seed,'discovery' if si<32 else 'holdout',g,a,e,p,*bound[si,gi,ai,ei],*metrics[si,gi,ai,ei,pi]])
     for split,ids in splits:
      z=metrics[ids,gi,ai,ei,pi];mean=z.mean(0);r=z[:,M['recovery_delay']];f=z[:,M['refill96_delay']]
      for field,q in [('recovery_delay',r),('refill96_delay',f)]:mean[M[field]]=np.median(q[q>=0]) if (q>=0).any() else np.nan
      summary.append([g,a,e,p,split,len(ids),int(bound[ids,gi,ai,ei,2].sum()),int((r>=0).sum()),int((f>=0).sum()),*mean])
    for split,ids in splits:
     for p,o in contrasts:
      delta=metrics[ids,gi,ai,ei,p]-metrics[ids,gi,ai,ei,o]
      bootstrap=rng.integers(0,len(ids),(3000,len(ids)))
      for k in compare:
       v=delta[:,k];lo,hi=np.quantile(v[bootstrap].mean(1),[.025,.975])
       pairs.append([g,a,e,split,POLICIES[p],POLICIES[o],METS[k],len(ids),v.mean(),lo,hi,int((v<0).sum()),int((v==0).sum()),int((v>0).sum())])
 csvsave('summary.csv',['geography','amplitude','scenario','policy','split','worlds','infeasible_worlds','recovery_observed','refill96_observed',*METS],summary)
 csvsave('seed_metrics.csv',['seed','split','geography','amplitude','scenario','policy','ideal_shock_delivery','aggregate_upper_bound','impossible',*METS],seed_rows)
 csvsave('paired.csv',['geography','amplitude','scenario','split','policy','comparator','metric','worlds','mean_difference','bootstrap95_lo','bootstrap95_hi','negative','equal','positive'],pairs)
 np.savez_compressed(ROOT/'metrics.npz',metrics=metrics,bounds=bound,fields=METS,seeds=SEEDS,geographies=GEOS,amplitudes=AMPS,scenarios=SCENARIOS,policies=POLICIES)
 for gi,g in enumerate(GEOS):
  for ai,a in enumerate(AMPS):
   for ei,e in enumerate(SCENARIOS):
    print('CASE',g,a,e)
    for pi,p in enumerate(POLICIES):
     z=metrics[32:,gi,ai,ei,pi].mean(0)
     print(p,' '.join(f'{k}={z[M[k]]:.2f}' for k in ('pre_unmet','shock_unmet','post_unmet','total_unmet','onset_B','onset_usable_B','pre_reserve_moves','pre_recovered_overflow','pre_aged_transfer','shock_expired_B','pre_discard_B')))
if __name__=='__main__':run()
