"""Recursion 001 experiment 006; implements the 27 Dec preregistration.
All individuals remain present; daily shortfall is not mortality.
Lossless factorized archive: allocation is amplitude invariant, and material
arrays for each amplitude are recorded separately, float64 throughout.
"""
import numpy as np
import csv, pathlib
ROOT=pathlib.Path(__file__).resolve().parent
N,T=60,120
SEEDS=np.arange(8301,8349)
AMPS=np.array([.55,.65,.75,.85,1,1.15])
ARMS=('restricted','generalist','specialist')
CASES=((0,0),(1,0),(6,0),(12,0),(6,60))
# Explicit implementation choices: ecology clipped to [0,inf), onset
# at zero-indexed period 60; fixed random circles selected at onset.
# Ties use stable roster order; overhead uses 100 available trained time.
# Work time means time remaining for harvesting.
DAILY_FIELDS=('request','delivered','nominal_harvest','nominal_forgone','care_time','overhead','ecology')
MATERIAL_FIELDS=('harvest','food_need','unmet_food','reserve','overflow','forgone_harvest')

def world(seed):
    r=np.random.default_rng(seed)
    cap=r.choice([2.,3.,4.,5.,6.],N,p=[.1,.2,.4,.2,.1]); willing=r.random(N)<.65; trained=(r.random(N)<.5)&willing
    roster=r.permutation(N); avail=(r.random((T,N))>=.10)*100.
    eco=np.clip(r.normal(1,.15,T),0,None)*np.where(r.random(T)<.10,.65,1.)
    circle_order=np.array([r.permutation(N) for _ in range(N)])
    return cap,willing,trained,roster,avail,eco,circle_order

def allocation(w,n,onset,arm):
    cap,willing,trained,roster,avail,eco,circle_order=w
    ids=roster[:n]; dep=np.zeros(N,bool); dep[ids]=True; eligible=willing&~dep
    circles={i:[j for j in circle_order[i] if eligible[j]][:4] for i in ids}
    circles={i:sorted(js,key=lambda j:(cap[j],j)) for i,js in circles.items()}
    gorder=np.argsort(cap,kind='stable'); rate=np.where(trained,1.6,1.)
    sorder=np.argsort(cap/rate,kind='stable')
    daily=np.zeros((T,len(DAILY_FIELDS))); people=np.zeros((N,4)); per_rec=np.zeros((T,N)); status=np.zeros((T,N),bool)
    for t in range(T):
        active=t>=onset and n>0; d=dep if active else np.zeros(N,bool)
        status[t]=d; remaining=avail[t].copy(); remaining[d]=0
        care=np.zeros(N); overhead=np.zeros(N); delivered=0.; recs=np.roll(ids,-(t%n)) if active else []
        skilled=active and arm=='specialist' and remaining[trained&eligible].sum()>=100
        if skilled:
            req=100.
            for j in gorder:
                if not (trained[j] and eligible[j]): continue
                u=min(req,remaining[j]); remaining[j]-=u; overhead[j]+=u; req-=u
                if req<1e-9: break
            assert abs(req)<1e-8
        order=[j for j in (sorder if skilled else gorder) if eligible[j]] if active else []
        for i in recs:
            need=240.
            for j in (circles[i] if arm=='restricted' else order):
                speed=rate[j] if skilled else 1.
                use=min(remaining[j],need/speed); service=use*speed
                remaining[j]-=use; care[j]+=use; need-=service
                if need<1e-9: break
            per_rec[t,i]=240.-max(0,need); delivered+=per_rec[t,i]
        assert np.all(remaining>=-1e-8)
        assert np.allclose(remaining+care+overhead,np.where(d,0,avail[t]))
        assert not np.any((care+overhead)[~eligible])
        assert np.all(per_rec[t]<=240+1e-8) and delivered<=d.sum()*240+1e-8
        assert np.isclose(delivered,np.dot(care,rate if skilled else np.ones(N)))
        gross=np.dot(cap,remaining)/100; forgone=np.dot(cap,care+overhead)/100
        assert np.isclose(gross+forgone,np.dot(cap,np.where(d,0,avail[t]))/100)
        daily[t]=[d.sum()*240,delivered,gross,forgone,care.sum(),overhead.sum(),eco[t]]
        people[:,0]+=care; people[:,1]+=overhead; people[:,2]+=remaining; people[:,3]+=per_rec[t]
    return daily,people,per_rec,status

def material(daily,a):
    harvest=daily[:,2]*daily[:,6]*a; forgone=daily[:,3]*daily[:,6]*a
    out=np.zeros((T,len(MATERIAL_FIELDS))); reserve=360.
    for t,h in enumerate(harvest):
        available=reserve+h; unmet=max(0.,120-available); remaining=max(0.,available-120); overflow=max(0.,remaining-1200); new=min(1200.,remaining)
        assert abs(available-(120-unmet+overflow+new))<1e-7
        assert 0<=new<=1200 and 0<=unmet<=120
        out[t]=[h,120.,unmet,new,overflow,forgone[t]]; reserve=new
    return out

def run():
    daily=np.zeros((len(SEEDS),len(CASES),len(ARMS),T,len(DAILY_FIELDS))); material_data=np.zeros((len(SEEDS),len(CASES),len(ARMS),len(AMPS),T,len(MATERIAL_FIELDS)))
    people=np.zeros((len(SEEDS),len(CASES),len(ARMS),N,4)); recs=np.zeros((len(SEEDS),len(CASES),len(ARMS),T,N)); status=np.zeros((len(SEEDS),len(CASES),T,N),bool)
    rows=[]; traits=[]
    for si,seed in enumerate(SEEDS):
        w=world(int(seed)); traits.append(np.stack([w[0],w[1],w[2]]))
        for ci,(n,onset) in enumerate(CASES):
            for ai,arm in enumerate(ARMS):
                d,p,r,s=allocation(w,n,onset,arm); daily[si,ci,ai]=d; people[si,ci,ai]=p; recs[si,ci,ai]=r; status[si,ci]=s
                for mi,a in enumerate(AMPS):
                    m=material(d,a); material_data[si,ci,ai,mi]=m
                    full_food=m[:,2]<1e-8; full_care=d[:,0]-d[:,1]<1e-8; joint=full_food&full_care
                    active=d[:,0]>0; active_joint=joint[active].mean() if active.any() else joint.mean()
                    rows.append([int(seed),'discovery' if si<32 else 'holdout',n,onset,arm,a,full_food.mean(),full_care.mean(),joint.mean(),active_joint,int(joint.all()),m[-1,3],m[:,0].mean(),m[:,2].mean(),d[:,0].mean(),d[:,1].mean(),d[:,4].mean(),d[:,5].mean(),m[:,5].mean(),(d[:,1].sum()/d[:,0].sum() if n else 1.)])
        assert np.array_equal(daily[si,0,0],daily[si,0,1]) and np.array_equal(daily[si,0,0],daily[si,0,2])
        assert np.array_equal(material_data[si,0,0],material_data[si,0,1]) and np.array_equal(material_data[si,0,0],material_data[si,0,2])
        assert np.array_equal(daily[si,4,:,:60,:],daily[si,0,:,:60,:])
        assert np.array_equal(material_data[si,4,:,:,:60,:],material_data[si,0,:,:,:60,:])
        print(f'world {seed}: OK',flush=True)
    header=['seed','split','n','onset','arm','amplitude','food_full','care_full','joint_full','active_joint','strict','reserve_end','harvest','unmet_food','care_requested','care_delivered','care_time','overhead','forgone_harvest','care_fraction']
    with open(ROOT/'seed_metrics.csv','w') as f:
        wr=csv.writer(f); wr.writerow(header); wr.writerows(rows)
    for ci,(n,onset) in enumerate(CASES):
        np.savez_compressed(ROOT/f'raw_n{n}_onset{onset}.npz',seeds=SEEDS,amplitudes=AMPS,arms=ARMS,case=CASES[ci],daily_fields=DAILY_FIELDS,material_fields=MATERIAL_FIELDS,person_fields=('care_time','overhead_time','harvest_time','received_care'),daily=daily[:,ci],material=material_data[:,ci],people=people[:,ci],recipient_care=recs[:,ci],dependent=status[:,ci],traits=np.array(traits),trait_fields=('capacity','willing','trained'))
    print(f'PASS: {len(rows)} trajectories, {len(rows)*T} trajectory-periods; material, time, service, consent, no-dependency and delayed-prefix checks',flush=True)
if __name__=='__main__': run()
