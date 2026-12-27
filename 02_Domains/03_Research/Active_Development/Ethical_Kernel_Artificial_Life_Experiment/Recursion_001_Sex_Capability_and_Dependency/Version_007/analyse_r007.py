"""Analyse both the preregistered discovery and holdout worlds."""
import numpy as np, csv, pathlib, hashlib
from model_r007 import ARMS, AMP, START, CATEGORIES, METRICS, metrics, v
ROOT=pathlib.Path(__file__).resolve().parent
def savecsv(name,header,rows):
    with open(ROOT/name,'w') as f:
        w=csv.writer(f);w.writerow(header);w.writerows(rows)
def sha(x):return hashlib.sha256(x.tobytes(order='C')).hexdigest()
def run():
    f=np.load(ROOT/'raw_metrics.npz'); m=f['metrics']; J=f['joint_threshold']; F=f['food_threshold']; C=f['categories']
    splits=[('discovery',slice(0,32)),('holdout',slice(32,48))]
    summary=[]; thresholds=[]; categories=[]; paired=[]; seeds=[]
    for ci,(n,onset) in enumerate(v.CASES):
      for ri,reserve in enumerate(START):
       for ai,arm in enumerate(ARMS):
        for si,seed in enumerate(v.SEEDS):
         seeds.append([seed,'discovery' if si<32 else 'holdout',n,onset,reserve,arm,J[si,ci,ai,ri],F[si,ci,ai,ri]])
        for split,sl in splits:
         j=J[sl,ci,ai,ri]; finite=j[np.isfinite(j)]
         thresholds.append([n,onset,reserve,arm,split,len(j),len(finite),len(j)-len(finite),*(np.quantile(finite,[0,.25,.5,.75,1]) if len(finite) else [np.nan]*5)])
         for mi,a in enumerate(AMP):
          z=m[sl,ci,ai,ri,mi]
          summary.append([n,onset,reserve,arm,split,a,len(z),*z.mean(axis=0)])
          if ai<3:
           counts=np.bincount(C[sl,ci,ai,ri,mi],minlength=len(CATEGORIES))
           categories.append([n,onset,reserve,arm,split,a,len(z),*counts])
    rng=np.random.default_rng(7007)
    for ci,(n,onset) in enumerate(v.CASES):
      for ri,reserve in enumerate(START):
       for arm,other in [('specialist','generalist'),('adaptive','specialist'),('physical','adaptive'),('consent_no_overhead','adaptive'),('physical','material_only')]:
        for split,sl in splits:
         a=J[sl,ci,ARMS.index(arm),ri];b=J[sl,ci,ARMS.index(other),ri]
         both=np.isfinite(a)&np.isfinite(b); diff=a[both]-b[both]
         if len(diff):
          sampling=rng.integers(0,len(diff),(3000,len(diff)))
          lo,hi=np.quantile(diff[sampling].mean(axis=1),[.025,.975]);mean=diff.mean()
         else: lo=hi=mean=np.nan
         paired.append([n,onset,reserve,arm,other,split,len(a),len(diff),int((np.isfinite(a)&~np.isfinite(b)).sum()),int((~np.isfinite(a)&np.isfinite(b)).sum()),mean,lo,hi])
    savecsv('summary.csv',['n','onset','reserve','arm','split','amplitude','worlds',*METRICS],summary)
    savecsv('threshold_summary.csv',['n','onset','reserve','arm','split','worlds','finite','infinite','finite_min','finite_q25','finite_median','finite_q75','finite_max'],thresholds)
    savecsv('threshold_by_seed.csv',['seed','split','n','onset','reserve','arm','joint_min_amp','food_min_amp'],seeds)
    savecsv('classification.csv',['n','onset','reserve','arm','split','amplitude','worlds',*CATEGORIES],categories)
    savecsv('paired.csv',['n','onset','reserve','arm','comparator','split','worlds','finite_pairs','finite_arm_only','finite_comparator_only','mean_difference','bootstrap95_lo','bootstrap95_hi'],paired)
    # Lossless factorization of the amplitude/reserve sweep: material and metrics
    # are recalculated solely from stored daily quantities and fixed parameters;
    # hash the original entire float64 matrix and verify exact roundtrip.
    data={k:f[k] for k in f.files if k!='metrics'}
    data['metrics_sha256']=sha(m)
    np.savez_compressed(ROOT/'factor_raw.npz',**data)
    for ci,(n,onset) in enumerate(v.CASES):
      print(f'CASE n={n} onset={onset}: holdout, initial 360')
      for ai,arm in enumerate(ARMS):
       j=J[32:,ci,ai,1]; finite=j[np.isfinite(j)]
       print(arm,'finite',len(finite),'median finite',round(float(np.median(finite)),4) if len(finite) else 'none','strict by amplitude',[(a,int(m[32:,ci,ai,1,np.where(np.isclose(AMP,a))[0][0],4].sum())) for a in [.65,.75,.85,1.,1.15,1.35,1.75]])
      print('holdout adaptive thresholds with varying initial reserve:',[(r,int(np.isfinite(J[32:,ci,6,ri]).sum()),round(float(np.median(J[32:,ci,6,ri][np.isfinite(J[32:,ci,6,ri])])),4) if np.isfinite(J[32:,ci,6,ri]).any() else None) for ri,r in enumerate(START)])
    print('ARCHIVE metrics_sha256',sha(m))
def verify():
    f=np.load(ROOT/'factor_raw.npz');d=f['daily']; rebuilt=np.empty((*d.shape[:3],len(START),len(AMP),len(METRICS)))
    for idx in np.ndindex(d.shape[:3]): rebuilt[idx]=metrics(d[idx],idx[-1]==3)
    assert sha(rebuilt)==str(f['metrics_sha256'])
    print('PASS exact bytewise factorized metrics recovery',sha(rebuilt))
if __name__=='__main__':
 import sys
 if 'verify' in sys.argv:verify()
 else:run()
