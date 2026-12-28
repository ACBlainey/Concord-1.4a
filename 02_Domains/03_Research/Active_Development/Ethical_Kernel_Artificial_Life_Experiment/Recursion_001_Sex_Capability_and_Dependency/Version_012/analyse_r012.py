"""Independent V012 production-state reconstruction and paired evaluation."""
import numpy as np,csv,pathlib
from analyse_r011 import FIELDS as OLD_FIELDS,SHAPE as OLD_SHAPE
ROOT=pathlib.Path(__file__).resolve().parent
SEEDS=np.arange(8301,8349);GEOS=('aligned','scrambled');AMPS=(.7,1.1,1.3)
SCENARIOS=('quiet','primary_loss','alternate_loss','common_mode','primary_transport','short_primary')
POLICIES=('single_reserve','fixed_active','fixed_warm','fixed_cold10','flex_active','flex_warm','flex_cold0','flex_cold10','flex_cold5','flex_cold10_early','flex_cold10_high')
# kind, headroom, exercise interval, early
SPEC=((0,0,0,False),(1,0,0,False),(2,0,0,False),(3,0,10,False),(1,1,0,False),(2,1,0,False),(3,1,0,False),(3,1,10,False),(3,1,5,False),(3,1,10,True),(3,3,10,False))
FIELDS=(*OLD_FIELDS,'idle_potential','headroom_B','startup_B','exercise_B','readiness_age','mode','remaining','started','tested')
F={k:i for i,k in enumerate(FIELDS)}
SHAPE=(48,2,3,6,11,120,4,58);BSHAPE=SHAPE[:5]+(3,)
METS=('pre_unmet','shock_unmet','post_unmet','total_unmet','event_unmet','event_demand','strict_shock','strict_total','max_region_unmet','max_region_shortage_fraction','recovery_delay','onset_usable_B','shock_B_arrival','event_B_arrival','first_full_Q_event','first_full_Q_event_all_sites','pre_overhead','shock_overhead','post_overhead','total_overhead','total_maint','total_head','total_start','total_exercise','total_idle','pre_idle','onset_age_avg','event_Q_gross_live','pre_reserve_moves','shock_service_moves','all_expired_B','all_discard_B','end_B','shock_full_periods','exercise_count','start_count','full_Q_periods_event')
M={k:i for i,k in enumerate(METS)}
def supply(gross,e,p):
 # First dimension(s) are matched worlds, last two are time/site.
 kind,head,interval,early=SPEC[p];ret=np.empty(gross.shape+(15,),dtype=np.uint8)
 age=np.zeros(gross.shape[:-2]+(gross.shape[-1],),dtype=np.int16);remaining=age.copy()
 started=np.zeros_like(age,dtype=bool);previous=False
 for t in range(120):
  G=gross[...,t,:].astype(np.int16);qcap=G//2 if kind else np.zeros_like(G)
  event=40<=t<(44 if e==5 else 80);plost=event and e in (1,3,4,5);qlost=event and e in (2,3)
  request=kind>=2 and ((30<=t<80) if early else plost)
  if request and not previous:remaining[:]=2 if kind==2 else 2+np.minimum(10,age//4);started[:]=False
  if not request:remaining[:]=0;started[:]=False
  full=np.ones_like(age,dtype=bool) if kind==1 else (remaining==0)&request&(not qlost)
  start=(kind>=2)&full&request&(~started);started|=start
  qplan=np.where(full,qcap,qcap//2 if kind==2 else 0)
  if head and qlost:qplan[:]=0
  primary=G-qplan if head else G-qcap
  idle=G-primary-qplan;lp=primary if plost else np.zeros_like(G);lq=qplan if qlost else np.zeros_like(G)
  live=G-idle-lp-lq;charge=np.where(full|request,1,int(kind==2 and t%2==0)) if kind else 0
  maint=np.minimum(live,charge);live-=maint
  hd=np.minimum(live,head);live-=hd
  st=np.where(start,np.minimum(live,2),0);live-=st
  exercise=(kind==3 and not request and not qlost and interval>0 and t%interval==0)&(live>=2)
  test=2*exercise;live-=test
  if not kind:age[:]=0
  else:age=np.where((full&(not qlost)&(qplan>0))|exercise,0,age+1)
  mode=np.full_like(age,5) if not kind else np.where(full,0,(3 if request else 1) if kind==2 else (4 if request else 2))
  old_remaining=remaining.copy()
  if request and not qlost:remaining=np.maximum(remaining-1,0)
  if qlost:assert np.array_equal(old_remaining,remaining)
  vals=(primary,qplan,lp,lq,maint,idle,hd,st,test,age,mode,remaining,start,exercise,live)
  assert (G==live+lp+lq+maint+idle+hd+st+test).all() and (live>=0).all()
  ret[...,t,:,:]=np.stack(vals,axis=-1)
  previous=request
 return ret
def csvsave(name,header,rows):
 with open(ROOT/name,'w') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
def run(old_path):
 raw=np.memmap(ROOT/'raw012.bin',mode='r',dtype=np.uint8,shape=SHAPE)
 old=np.memmap(old_path,mode='r',dtype=np.uint8,shape=OLD_SHAPE)
 bound=np.fromfile(ROOT/'bounds012.bin',dtype='<u2').reshape(BSHAPE)
 count=0
 for p,op in [(0,1),(1,6)]:
  for e in range(5):
   assert np.array_equal(raw[:,:,:,e,p,:,:,:49],old[:,:,:,e,op]);count+=48*2*3*120*4*49
 print('PASS V011 exact fixed controls',count,'uint8 comparisons',flush=True)
 for e in range(1,6):assert np.array_equal(raw[:,:,:,e,:,:40],raw[:,:,:,0,:,:40])
 print('PASS all matched prefixes before event',flush=True)
 inp=np.fromfile(ROOT/'worlds.bin',dtype=np.uint8).reshape(48,2,4,120,4,6)[:,:,[0,2,3]]
 for p in range(11):
  for e in range(6):
   x=raw[:,:,:,e,p]
   independent=supply(inp[...,2],e,p)
   assert np.array_equal(x[...,44:58],independent[...,:14]),(p,e,'production state')
   assert np.array_equal(x[...,F['arrival_B']],independent[...,14]),(p,e,'net arrival')
   assert np.array_equal(x[...,F['end_B']],x[...,36:44].sum(-1))
   assert np.array_equal(x[...,F['recovered_overflow_source']].sum(-1),x[...,F['fresh_reserve_received']].sum(-1))
   assert np.array_equal(x[...,F['aged_reserve_sent']].sum(-1),x[...,F['aged_reserve_received']].sum(-1))
   assert (x[...,F['transport']].sum(-1)+x[...,F['reserve_movements']].sum(-1)<=x[...,0,F['transport_capacity']]).all()
 print('PASS independent state/deadline, all production ledger, costs, reserve and movement checks',flush=True)
 metrics=np.empty(SHAPE[:5]+(len(METS),),float)
 for ix in np.ndindex(SHAPE[:5]):
  x=raw[ix].astype(np.int16);d=x[...,F['demand']];unmet=d-x[...,F['delivered']];tot=unmet.sum(1);full=tot==0
  pre=slice(0,40);shock=slice(40,80);post=slice(80,120);event=slice(40,44 if ix[3]==5 else 80);ev_len=4 if ix[3]==5 else 40
  stock=x[39,:,F['end_B']];expiry=x[39,:,F['B_expiry_offset_1']]
  z=x[event];fullQ=(z[...,F['mode']]==0)&(z[...,F['gross_alternate']]>z[...,F['lost_alternate']])
  first=np.flatnonzero(fullQ.any(1));firstall=np.flatnonzero(fullQ.all(1))
  recover=np.flatnonzero(np.convolve(full[post].astype(int),np.ones(10,dtype=int),'valid')==10)
  def su(k,sl=slice(None)):return x[sl,:,F[k]].sum()
  def costs(sl=slice(None)):return sum(su(k,sl) for k in ('maintenance_B','headroom_B','startup_B','exercise_B'))
  metrics[ix]=[tot[pre].sum(),tot[shock].sum(),tot[post].sum(),tot.sum(),tot[event].sum(),48*ev_len,full[shock].all(),full.all(),unmet.sum(0).max(),(unmet.sum(0)/d.sum(0)).max(),int(recover[0]) if len(recover) else -1,(stock-expiry).sum(),su('arrival_B',shock),su('arrival_B',event),int(first[0]) if len(first) else -1,int(firstall[0]) if len(firstall) else -1,costs(pre),costs(shock),costs(post),costs(),su('maintenance_B'),su('headroom_B'),su('startup_B'),su('exercise_B'),su('idle_potential'),su('idle_potential',pre),x[39,:,F['readiness_age']].mean(),su('gross_alternate',event)-su('lost_alternate',event),su('reserve_movements',pre),su('transport',shock),su('expired_B'),su('final_discarded_B'),x[-1,:,F['end_B']].sum(),full[shock].sum(),su('tested'),su('started'),fullQ.all(1).sum()]
  assert 1920-tot[shock].sum()<=bound[ix][1]
  if bound[ix][2]:assert not full[shock].all()
 splits=(('discovery',np.arange(32)),('holdout',np.arange(32,48)));rng=np.random.default_rng(10012)
 summary=[];pairs=[];seed_rows=[]
 contrasts=[*( (p,0) for p in range(1,11)),*((p,1) for p in range(2,11)),(4,1),(5,2),(7,3),(5,4),(6,4),(7,4),(8,4),(7,6),(8,7),(9,7),(10,7)]
 contrasts=list(dict.fromkeys(contrasts))
 compare=[M[k] for k in ('pre_unmet','shock_unmet','event_unmet','post_unmet','total_unmet','onset_usable_B','event_B_arrival','total_overhead','max_region_shortage_fraction','pre_idle')]
 for gi,g in enumerate(GEOS):
  for ai,a in enumerate(AMPS):
   for ei,e in enumerate(SCENARIOS):
    for pi,p in enumerate(POLICIES):
     for si,seed in enumerate(SEEDS):seed_rows.append([seed,'discovery' if si<32 else 'holdout',g,a,e,p,*bound[si,gi,ai,ei,pi],*metrics[si,gi,ai,ei,pi]])
     for split,ids in splits:
      z=metrics[ids,gi,ai,ei,pi];b=bound[ids,gi,ai,ei,pi];avg=z.mean(0);counts=[]
      for k in ('recovery_delay','first_full_Q_event','first_full_Q_event_all_sites'):
       r=z[:,M[k]];avg[M[k]]=np.median(r[r>=0]) if (r>=0).any() else np.nan;counts.append(int((r>=0).sum()))
      summary.append([g,a,e,p,split,len(ids),int(b[:,2].sum()),b[:,0].mean(),b[:,1].mean(),*counts,*avg])
    for split,ids in splits:
     for p,o in contrasts:
      delta=metrics[ids,gi,ai,ei,p]-metrics[ids,gi,ai,ei,o];boot=rng.integers(0,len(ids),(3000,len(ids)))
      for k in compare:
       v=delta[:,k];lo,hi=np.quantile(v[boot].mean(1),[.025,.975])
       pairs.append([g,a,e,split,POLICIES[p],POLICIES[o],METS[k],len(ids),v.mean(),lo,hi,int((v<0).sum()),int((v==0).sum()),int((v>0).sum())])
 csvsave('summary.csv',['geography','amplitude','scenario','policy','split','worlds','infeasible_worlds','mean_ideal_shock_delivery','mean_aggregate_upper_bound','recovery_observed','Q_observed','Q_all_observed',*METS],summary)
 csvsave('seed_metrics.csv',['seed','split','geography','amplitude','scenario','policy','ideal_shock_delivery','aggregate_upper_bound','impossible',*METS],seed_rows)
 csvsave('paired.csv',['geography','amplitude','scenario','split','policy','comparator','metric','worlds','mean_difference','bootstrap95_lo','bootstrap95_hi','negative','equal','positive'],pairs)
 np.savez_compressed(ROOT/'metrics.npz',metrics=metrics,bounds=bound,fields=METS,seeds=SEEDS,geographies=GEOS,amplitudes=AMPS,scenarios=SCENARIOS,policies=POLICIES)
 print('PASS complete paired metrics, bounds and censoring',flush=True)
if __name__=='__main__':
 import sys
 run(sys.argv[1] if len(sys.argv)>1 else ROOT/'raw011.bin')
