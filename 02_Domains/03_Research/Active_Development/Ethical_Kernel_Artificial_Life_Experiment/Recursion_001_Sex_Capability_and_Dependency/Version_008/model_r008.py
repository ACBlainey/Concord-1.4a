"""V008 mitigation, training and crisis recovery; V006 matched world source."""
import csv, pathlib, numpy as np
import model_r006 as v
ROOT=pathlib.Path(__file__).resolve().parent
N,T=v.N,v.T
ON=40; BASE=1.5; NEED=120.; CAP=1200.; INIT=360.; EPS=1e-7
CASES=(6,12); POLICIES=('none','reactive','warning10','warning30'); TRIGGERS=(T,40,30,10)
SCENARIOS=((1.5,0,0.),)+tuple((a,d,l) for a in (.45,.65,.85) for d in (20,40) for l in (0.,.2))
FIELDS=('amplitude','ecology','care_requested','care_delivered','food_unmet','reserve','harvest','overflow','care_time','readiness_time','training_time','training_forgone','qualified','mode','all_full','available_time')
PERSON=('care_time','readiness_time','training_time','harvest_time','received_care','unmet_care','max_consecutive_care_shortfall')
METRICS=('pre_food_unmet','pre_care_unmet','shock_food_unmet','shock_care_unmet','post_food_unmet','post_care_unmet','total_food_unmet','total_care_unmet','shock_joint_full','post_joint_full','total_joint_full','longest_joint_gap','first_shortfall','recovery_10_delay','refill_360_delay','final_stock','stock_at_shock','stock_at_return','training_time','training_forgone','qualified','max_recipient_gap','max_recipient_total_unmet','initial_optin_candidates','qualified_at_shock','qualified_at_return')

def longest_gap(fail):
    maxg=cur=0
    for x in fail:
        cur=cur+1 if x else 0; maxg=max(maxg,cur)
    return maxg

def first_run(full,n=10):
    if len(full)<n:return -1
    count=np.convolve(np.asarray(full,dtype=int),np.ones(n,dtype=int),'valid')
    hits=np.flatnonzero(count==n)
    return int(hits[0]) if len(hits) else -1

def mode(cap,remaining,eligible,trained,need,specialist,order_g,rate,order_s):
    overhead=np.zeros(N)
    r=remaining.copy()
    use_special=specialist and np.sum(r[trained&eligible])>=100-EPS
    if use_special:
        idx=order_g
        available=r[idx]*(trained&eligible)[idx]
        use=np.minimum(available,np.maximum(0.,100.-(np.cumsum(available)-available)))
        overhead[idx]=use; r-=overhead
    speed=rate if use_special else np.ones(N); idx=order_s if use_special else order_g
    potential=r[idx]*eligible[idx]*speed[idx]
    take=np.minimum(potential,np.maximum(0.,need-(np.cumsum(potential)-potential)))
    care=np.zeros(N); care[idx]=take/speed[idx]
    r-=care; delivered=min(need,float(take.sum()))
    return delivered,float(np.dot(cap,r)/100),r,care,overhead,int(use_special)

def validate_mode(cap,available,eligible,trained,need,option):
    delivered,gross,r,care,overhead,special=option
    assert np.min(r)>=-EPS
    assert np.max(np.abs(r+care+overhead-available))<EPS
    assert not np.any((care+overhead)[~eligible]>EPS)
    assert abs(np.dot(care,np.where(trained,1.6,1.) if special else np.ones(N))-delivered)<EPS
    assert -EPS<=delivered<=need+EPS
    assert abs(np.dot(cap,r)/100-gross)<EPS
    assert abs(overhead.sum()-(100 if special else 0.))<EPS

def choose(g,s,need):
    gf=g[0]>=need-EPS; sf=s[0]>=need-EPS
    if gf and sf:return g if g[1]>=s[1] else s
    if gf:return g
    if sf:return s
    return max((g,s),key=lambda x:(round(x[0],8),x[1]))

def env(w,seed,scenario):
    a,d,extra=scenario
    cap,willing,trained,roster,avail,eco,circle=w
    amplitudes=np.full(T,BASE); available=avail.copy()
    if d:
        amplitudes[ON:ON+d]=a
        dropped=np.random.default_rng(seed+80000).random((T,N))<extra
        available[ON:ON+d]=np.where(dropped[ON:ON+d],0,available[ON:ON+d])
    return amplitudes,available

def candidate_ids(w,seed,dep):
    _,willing,trained,_,_,_,_=w
    r=np.random.default_rng(seed+90000)
    opt=(r.random(N)<.60)&willing&~trained&~dep
    return r.permutation(N)[opt[r.permutation(N)]] if False else np.array([x for x in r.permutation(N) if opt[x]][:8],int)

def physical_bound(w,n,amplitudes,avail,scenario):
    dur=scenario[1]
    if not dur: return False,False
    cap,_,_,roster,_,eco,_=w
    dep=np.zeros(N,bool);dep[roster[:n]]=True
    stock=stock0=CAP; joint_fail=material_fail=False
    order=np.argsort(cap,kind='stable')
    for t in range(ON,ON+dur):
        available=np.where(dep,0.,avail[t])
        a=available[order]; taken=np.minimum(a,np.maximum(0.,n*240./1.6-(np.cumsum(a)-a)))
        if taken.sum()*1.6<n*240.-EPS: joint_fail=True
        mat0=np.dot(cap,available)/100*eco[t]*amplitudes[t]
        mat=np.dot(cap[order],a-taken)/100*eco[t]*amplitudes[t]
        if stock+mat<NEED-EPS: joint_fail=True
        if stock0+mat0<NEED-EPS: material_fail=True
        stock=min(CAP,max(0.,stock+mat-NEED))
        stock0=min(CAP,max(0.,stock0+mat0-NEED))
    assert not material_fail or joint_fail
    return joint_fail,material_fail

def simulate(w,n,seed,scenario,trigger,amplitudes,avail,candidates,cache):
    cap,willing,initial_trained,roster,_,eco,_=w
    ids=roster[:n]; dep=np.zeros(N,bool);dep[ids]=True;eligible=willing&~dep
    order_g=np.argsort(cap,kind='stable')
    trained=initial_trained.copy(); progress=np.zeros(N); stock=INIT
    daily=np.empty((T,len(FIELDS))); per_rec=np.zeros((T,n)); people=np.zeros((N,len(PERSON)))
    training_records=np.zeros((T,len(candidates))) # exact per candidate/time
    qualification=np.zeros((T,len(candidates)),bool)
    dur=scenario[1]
    recent_key=None; rate=order_s=None
    for t in range(T):
        key=trained.tobytes()
        if key!=recent_key:
            rate=np.where(trained,1.6,1.); order_s=np.argsort(cap/rate,kind='stable'); recent_key=key
        remaining=np.where(dep,0.,avail[t]); need=n*240.; multiplier=amplitudes[t]*eco[t]
        ckey=(t,remaining.tobytes(),key)
        if ckey in cache:g,s=cache[ckey]
        else:
            g=mode(cap,remaining,eligible,trained,need,False,order_g,rate,order_s)
            s=mode(cap,remaining,eligible,trained,need,True,order_g,rate,order_s)
            validate_mode(cap,remaining,eligible,trained,need,g)
            validate_mode(cap,remaining,eligible,trained,need,s)
            cache[ckey]=(g,s)
        delivered,gross,left,care,overhead,chosen=choose(g,s,need)
        left=left.copy(); service=np.clip(delivered-np.arange(n)*240.,0.,240.)
        # V006 rotates recipient order by period, same demand and equal status.
        per_rec[t,np.roll(np.arange(n),-(t%n))]=service
        assert abs(per_rec[t].sum()-delivered)<EPS
        training=np.zeros(N)
        if t>=trigger and delivered>=need-EPS and stock+gross*multiplier>=NEED-EPS:
            budget=max(0.,stock+gross*multiplier-NEED)
            for k,j in enumerate(candidates):
                if trained[j]:continue
                time=min(20.,left[j],100.-progress[j])
                unit_cost=cap[j]/100*multiplier
                if unit_cost>EPS:time=min(time,budget/unit_cost)
                time=max(0.,time); training[j]=time; left[j]-=time; progress[j]+=time
                training_records[t,k]=time; budget=max(0.,budget-unit_cost*time)
            if training.sum()>EPS:assert stock+np.dot(cap,left)/100*multiplier>=NEED-EPS
        forgone=np.dot(cap,training)/100*multiplier; harvest=np.dot(cap,left)/100*multiplier
        assert abs(harvest+forgone-gross*multiplier)<EPS
        assert np.max(np.abs(left+care+overhead+training-remaining))<EPS
        assert np.min(left)>=-EPS and np.max(progress)<=100+EPS
        assert not np.any((training>EPS)&~eligible)
        qualified_now=(progress>=100-EPS)&~trained
        # Training completion at END of period; skill used starting next period.
        trained|=qualified_now
        qualification[t]=trained[candidates]
        full_stock=stock+harvest; unmet=max(0.,NEED-full_stock); residual=max(0.,full_stock-NEED)
        overflow=max(0.,residual-CAP); stock=min(CAP,residual)
        assert abs(full_stock-(NEED-unmet+overflow+stock))<EPS
        full=int(unmet<EPS and delivered>=need-EPS)
        daily[t]=[amplitudes[t],eco[t],need,delivered,unmet,stock,harvest,overflow,care.sum(),overhead.sum(),training.sum(),forgone,int(trained[candidates].sum()),chosen,full,remaining.sum()]
        people[:,0]+=care;people[:,1]+=overhead;people[:,2]+=training;people[:,3]+=left;people[ids,4]+=per_rec[t]
    deficit=240.-per_rec; people[ids,5]=deficit.sum(axis=0)
    people[ids,6]=[longest_gap(deficit[:,i]>EPS) for i in range(n)]
    assert abs(people[:,4].sum()-daily[:,3].sum())<EPS
    assert abs(people[:,2].sum()-daily[:,10].sum())<EPS
    assert np.all(np.diff(qualification.astype(int),axis=0)>=0)
    assert np.allclose(training_records.sum(axis=1),daily[:,10])
    # Include no-shock control's nominal trigger and zero-length window.
    end=ON+dur; phase=[slice(0,ON),slice(ON,end),slice(end,T)]
    care_unmet=daily[:,2]-daily[:,3]; full=daily[:,14].astype(bool)
    values=[]
    for sl in phase:values.extend((daily[sl,4].sum(),care_unmet[sl].sum()))
    short=np.flatnonzero(~full); first=int(short[0]+1) if len(short) else T+1
    refill=np.flatnonzero(daily[end:,5]>=INIT-EPS)
    values.extend((daily[:,4].sum(),care_unmet.sum(),int(full[ON:end].sum()),int(full[end:].sum()),int(full.sum()),longest_gap(~full),first,first_run(full[end:]),int(refill[0]) if len(refill) else -1,daily[-1,5],daily[ON-1,5],daily[end-1,5],daily[:,10].sum(),daily[:,11].sum(),daily[-1,12],people[:,6].max(),people[:,5].max(),len(candidates),daily[ON-1,12],daily[end-1,12]))
    return daily,per_rec,people,np.array(values),training_records,qualification

def run():
    shape=(len(v.SEEDS),len(CASES),len(SCENARIOS),len(POLICIES))
    daily=np.empty((*shape,T,len(FIELDS))); per_rec=np.zeros((*shape,T,max(CASES))); people=np.empty((*shape,N,len(PERSON))); metrics=np.empty((*shape,len(METRICS)))
    train=np.zeros((*shape,T,8)); qualifications=np.zeros((*shape,T,8),bool); candidates_all=np.full((len(v.SEEDS),len(CASES),8),-1,int)
    bound=np.zeros(shape[:3]+(2,),bool)
    comparisons=0; maxerr=0.
    for si,seed0 in enumerate(v.SEEDS):
        seed=int(seed0);w=v.world(seed)
        for ci,n in enumerate(CASES):
            dep=np.zeros(N,bool);dep[w[3][:n]]=True
            candidates=candidate_ids(w,seed,dep); candidates_all[si,ci,:len(candidates)]=candidates
            assert (w[1][candidates]&~w[2][candidates]&~dep[candidates]).all()
            # Cache keyed by time, availability, trained roster, per world/case.
            cache={}
            for ei,scenario in enumerate(SCENARIOS):
                amps,avail=env(w,seed,scenario)
                bound[si,ci,ei]=physical_bound(w,n,amps,avail,scenario)
                for pi,trigger in enumerate(TRIGGERS):
                    d,r,p,m,tr,qual=simulate(w,n,seed,scenario,trigger,amps,avail,candidates,cache)
                    daily[si,ci,ei,pi]=d; per_rec[si,ci,ei,pi,:,:n]=r;people[si,ci,ei,pi]=p;metrics[si,ci,ei,pi]=m
                    train[si,ci,ei,pi,:,:len(candidates)]=tr; qualifications[si,ci,ei,pi,:,:len(candidates)]=qual
                    if pi>0:
                        assert np.array_equal(d[:trigger],daily[si,ci,ei,0,:trigger])
                    if bound[si,ci,ei,0]:assert m[8]<scenario[1]
                    if bound[si,ci,ei,1]:assert m[2]>EPS
                if ei:
                    assert np.array_equal(daily[si,ci,ei,:,:ON],daily[si,ci,0,:,:ON])
            # V006 allocation equality for no-training adaptive baseline. Compare
            # daily service, physical production, labour and readiness.
            old=np.stack([v.allocation(w,n,0,name)[0] for name in ('generalist','specialist')])
            for t in range(T):
                g,s=old[:,t]; need=g[0]
                if g[1]>=need-EPS and s[1]>=need-EPS: chosen=g if g[2]>=s[2] else s
                else:chosen=max((g,s),key=lambda x:(x[1]>=need-EPS,round(x[1],8),x[2]))
                now=daily[si,ci,0,0,t]
                diff=np.abs(np.array([now[2],now[3],now[6],now[8],now[9]])-np.array([chosen[0],chosen[1],chosen[2]*chosen[6]*BASE,chosen[4],chosen[5]]))
                comparisons+=len(diff); maxerr=max(maxerr,diff.max())
                assert diff.max()<EPS,(seed,n,t,diff)
        print('World',seed,'passed',flush=True)
    np.savez_compressed(ROOT/'raw.npz',daily=daily,recipient_care=per_rec,people=people,metrics=metrics,training_records=train,qualification=qualifications,candidates=candidates_all,bounds=bound,seeds=v.SEEDS,cases=CASES,scenarios=SCENARIOS,policies=POLICIES,fields=FIELDS,person_fields=PERSON,metric_fields=METRICS,bound_fields=('joint_infeasible','material_infeasible'))
    print(f'PASS {np.prod(shape)} trajectories, {np.prod(shape)*T} periods; {comparisons} V006 comparison fields max abs error {maxerr:.3g}',flush=True)
if __name__=='__main__':run()
