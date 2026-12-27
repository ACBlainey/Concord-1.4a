"""V007 frontier test; uses the byte-identical V006 model and seed plan."""
import csv, pathlib, math
import numpy as np
import model_r006 as v
ROOT=pathlib.Path(__file__).resolve().parent
ARMS=(*v.ARMS,'material_only','physical','consent_no_overhead','adaptive')
AMP=np.arange(45,176,5,dtype=float)/100
START=np.array([0.,360.,1200.]); CAP=1200.; NEED=120.; EPS=1e-7
T=v.T
# fields: first seven match V006. For material_only, delivered=0 is deliberate
# and NOT a service allocation; do not count it as an actual care policy.
FIELDS=v.DAILY_FIELDS
METRICS=('food_full','care_full','joint_full','active_joint','strict','reserve_end','harvest','unmet_food','care_requested','care_delivered','care_time','overhead','forgone_harvest','care_fraction','first_joint_shortfall')
CATEGORIES=('observed_full','coordination','readiness','voluntary_trained_capacity','joint_physical','absolute_material')
# Every interval [i,j) length, i=0 uses initial stock, i>0 uses storage cap.
i,j=np.triu_indices(T+1,1); lengths=(j-i)*NEED
REQS=np.stack([lengths-np.where(i==0,R,CAP) for R in START])
def greedy(cap,remaining,elig,rate,need):
    idx=np.argsort(cap/rate,kind='stable')
    times=remaining[idx]*elig[idx]; potential=times*rate[idx]
    before=np.cumsum(potential)-potential
    delivered=np.minimum(potential,np.maximum(0.,need-before))
    care=np.zeros(v.N); care[idx]=delivered/rate[idx]
    assert np.all(care<=remaining+EPS) and not np.any(care[~elig]>EPS)
    assert abs(delivered.sum()-min(need,potential.sum()))<EPS
    return care,delivered.sum()

def upper_bounds(w,n,onset,actual):
    cap,willing,trained,roster,avail,eco,circle_order=w
    dep=np.zeros(v.N,bool); dep[roster[:n]]=True
    upper=np.empty((4,T,len(FIELDS)))
    for t in range(T):
        d=dep if t>=onset else np.zeros(v.N,bool)
        remain=np.where(d,0.,avail[t]); req=d.sum()*240.
        base=np.dot(cap,remain)/100.
        upper[0,t]=[req,0.,base,0.,0.,0.,eco[t]]
        for idx,eligible,rate in [(1,~d,np.full(v.N,1.6)),(2,willing&~d,np.where(trained,1.6,1.))]:
            care,delivered=greedy(cap,remain,eligible,rate,req)
            forgone=np.dot(cap,care)/100.
            upper[idx,t]=[req,delivered,base-forgone,forgone,care.sum(),0.,eco[t]]
        g,s=actual[1,t],actual[2,t]
        # Full delivery preferred. If neither has full care, maximise its amount.
        # If equal, maximise remaining harvest. Ties choose generalist.
        best=max([g,s],key=lambda x:(x[1]>=req-EPS,round(x[1],8),x[2]))
        # Both full -> gross harvest (avoid floating service tie).
        if g[1]>=req-EPS and s[1]>=req-EPS: best=g if g[2]>=s[2] else s
        upper[3,t]=best
        assert upper[1,t,1]+EPS>=upper[2,t,1] and upper[2,t,1]+EPS>=best[1]
        # When lower envelope covers all care, upper also must cover all.
        if best[1]>=req-EPS:
            assert base+EPS>=upper[1,t,2]>=upper[2,t,2]-EPS
            assert upper[2,t,2]>=best[2]-EPS
            for x in actual[:,t,:]:
                if x[1]>=req-EPS: assert best[2]+EPS>=x[2] or (x[4]+x[5]>best[4]+best[5] and False)
        assert np.all(upper[:,t,2]>=-EPS)
    return upper

def thresholds(y):
    cs=np.concatenate(([0.],np.cumsum(y)))
    denom=cs[j]-cs[i]
    ratios=np.divide(REQS,denom,out=np.full(REQS.shape,-np.inf),where=denom>1e-12)
    ratios=np.where((denom<=1e-12)&(REQS>EPS),np.inf,ratios)
    return np.maximum(0.,ratios.max(axis=1))

def exact_food(y,a,start,tol=EPS):
    reserve=start
    for output in y*a:
        remainder=reserve+output-NEED
        if remainder < -tol: return False
        reserve=min(CAP,max(0.,remainder))
    return True

def vet_threshold(y,th):
    for start,a in zip(START,th):
        if np.isfinite(a):
            assert exact_food(y,a,start,1e-6)
            assert exact_food(y,a+1e-7,start)
            if a>1e-6: assert not exact_food(y,a-1e-6,start)
        else:
            assert not exact_food(y,1e8,start)

def metrics(d,material_only=False):
    # material-only diagnostic ignores care by explicit convention for feasibility;
    # care delivery and care fraction still record no service.
    care_full=d[:,0]-d[:,1]<EPS
    valid=np.ones(T,bool) if material_only else care_full
    active=d[:,0]>0
    shape=(len(START),len(AMP)); reserve=np.broadcast_to(START[:,None],shape).copy()
    food_count=np.zeros(shape); joint_count=np.zeros(shape); active_count=np.zeros(shape); unmet_total=np.zeros(shape); first=np.full(shape,T+1.); gross_sum=np.zeros(shape)
    output=AMP[:,None]*(d[:,2]*d[:,6])[None,:]
    for t in range(T):
        available=reserve+output[:,t][None,:]
        unmet=np.maximum(0.,NEED-available); remain=np.maximum(0.,available-NEED); overflow=np.maximum(0.,remain-CAP)
        reserve=np.minimum(CAP,remain)
        assert np.allclose(available,NEED-unmet+reserve+overflow)
        food=unmet<EPS; joint=food&valid[t]
        food_count+=food; joint_count+=joint; active_count+=joint*active[t]; unmet_total+=unmet; gross_sum+=output[:,t]
        first=np.where((first==T+1)&~joint,t+1,first)
    return np.stack([food_count/T,np.full(shape,care_full.mean()),joint_count/T,active_count/active.sum() if active.any() else joint_count/T,(joint_count==T).astype(float),reserve,gross_sum/T,unmet_total/T,np.full(shape,d[:,0].mean()),np.full(shape,d[:,1].mean()),np.full(shape,d[:,4].mean()),np.full(shape,d[:,5].mean()),np.broadcast_to(AMP[None,:]*np.mean(d[:,3]*d[:,6]),shape),np.full(shape,d[:,1].sum()/d[:,0].sum() if active.any() else 1.),first],axis=-1)

def run():
    shape=(len(v.SEEDS),len(v.CASES),len(ARMS))
    daily=np.empty((*shape,T,len(FIELDS))); food_threshold=np.empty((*shape,len(START))); joint_threshold=np.empty_like(food_threshold)
    allmetrics=np.empty((*shape,len(START),len(AMP),len(METRICS))); categories=np.empty((len(v.SEEDS),len(v.CASES),3,len(START),len(AMP)),dtype=np.uint8)
    for si,seed in enumerate(v.SEEDS):
        w=v.world(int(seed))
        for ci,(n,onset) in enumerate(v.CASES):
            actual=np.array([v.allocation(w,n,onset,arm)[0] for arm in v.ARMS])
            upper=upper_bounds(w,n,onset,actual)
            d=np.concatenate([actual,upper]); daily[si,ci]=d
            for ai,record in enumerate(d):
                y=record[:,2]*record[:,6]
                th=thresholds(y); vet_threshold(y,th); food_threshold[si,ci,ai]=th
                full=(record[:,0]-record[:,1]<EPS).all() or ai==3
                jt=th if full else np.repeat(np.inf,len(START)); joint_threshold[si,ci,ai]=jt
                m=metrics(record,ai==3); allmetrics[si,ci,ai]=m
                assert np.array_equal(m[:,:,4].astype(bool),AMP[None,:]>=jt[:,None]-1e-10)
                assert np.all(np.diff(th)<=EPS)
            J=joint_threshold[si,ci]
            assert np.all(J[3]<=J[4]+EPS) and np.all(J[4]<=J[5]+EPS) and np.all(J[5]<=J[6]+EPS)
            assert all(np.all(J[6]<=J[a]+EPS) for a in range(3))
            strict=allmetrics[si,ci,:,:,:,4].astype(bool)
            for ai in range(3):
                categories[si,ci,ai]=np.select([strict[ai],strict[6],strict[5],strict[4],strict[3]],[0,1,2,3,4],default=5)
            if n==0:
                assert np.allclose(d,d[0]); assert np.all(J==J[0])
            if onset:
                assert np.array_equal(d[:,:onset],daily[si,0,:,:onset])
        print('World',seed,'passed',flush=True)
    # V006 readback on overlapping amplitude and start, all published summary metrics.
    lookup={k:i for i,k in enumerate(METRICS)}
    comparisons=0; max_error=0.
    for r in csv.DictReader(open(ROOT/'v006_summary.csv')):
        ci=v.CASES.index((int(r['n']),int(r['onset']))); ai=ARMS.index(r['arm']); mi=np.where(np.isclose(AMP,float(r['amplitude'])))[0][0]; sl=slice(0,32) if r['split']=='discovery' else slice(32,48)
        for k in METRICS[:-1]:
            val=allmetrics[sl,ci,ai,1,mi,lookup[k]].mean()
            err=abs(val-float(r[k]));max_error=max(max_error,err); comparisons+=1
            assert err<1e-7,(r,k,val,err)
    np.savez_compressed(ROOT/'raw_metrics.npz',daily=daily,fields=FIELDS,food_threshold=food_threshold,joint_threshold=joint_threshold,metrics=allmetrics,metric_fields=METRICS,categories=categories,category_fields=CATEGORIES,arms=ARMS,cases=v.CASES,seeds=v.SEEDS,amplitudes=AMP,initial_reserves=START)
    print(f'PASS: {np.prod(shape)*len(START)*len(AMP)} sweep trajectories; {np.prod(shape)*len(START)} exact continuous threshold validations; {comparisons} V006 summary comparisons, max abs error {max_error:.3g}',flush=True)
if __name__=='__main__':run()
