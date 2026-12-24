import numpy as np
import ecology097 as old
from ecology097 import T,N,HOME,TOL,POPCOUNT,ENVS,conditions
from forecast100 import features,sigmoid,channels,read
SEEDS=np.arange(8101,8149)
# name, mode, rec, fee, M,A,Q,S,F,B0,L,hold,R,Z,acc,tau,C
D=[('overlap','overlap',0,0,0,4,1,1,0,0,0,1,0,0,0,.5,0),('separation','separation',0,0,0,4,1,1,0,0,0,1,0,0,0,.5,0),('reg100','overlap',1,1,0,4,1,1,0,0,0,1,0,0,0,.5,0),('fixed','overlap',0,0,2,4,1,1,3,2,0,1,0,0,0,.5,0),('immediate','overlap',0,0,2,4,1,1,3,0,0,1,0,0,0,.5,0)]
def arm(n,l,w=1,r=1,z=0,q=0,tau=.5,c=0):return (n,'overlap',0,0,2,4,1,1,3,0,l,w,r,z,q,tau,c)
for l in (2,4):
    D += [arm(f'raw_l{l}_w1',l),arm(f'raw_l{l}_w3',l,w=3),arm(f'raw_l{l}_call',l,r=0),arm(f'history_l{l}',l,z=1)]
    D += [arm(f'forecast_l{l}_q{int(q*100)}',l,z=2,q=q) for q in (0,.5,.75,1.)]
    D += [arm(f'forecast_l{l}_q75_tau{int(tau*100)}',l,z=2,q=.75,tau=tau) for tau in (.3,.7)]
    D += [arm(f'forecast_l{l}_q75_cost',l,z=2,q=.75,c=1),arm(f'forecast_l{l}_q75_call',l,r=0,z=2,q=.75)]
CELLS=[(*c,h,1,p) for c in D for h,p in ((.3,.9),(.6,.9),(.3,.35))]
MET=['survival','poor_survival','worst_region','wealth','gross','travel','registry','med_fees','care','upkeep','prevent_grants','recover_grants','subsidy','staff_cost','staff_slots','donor_units','conflicts','mediated','harm_cases','harm_rest','med_rest','refusal','unaffordable','capacity_or_budget','low_stock','living_rounds','requested_aid','unfunded_aid','subsidized_cases','used_staff_slots','base_cost','surge_cost','base_used','surge_used','unused_paid','capacity_denied','budget_denied','donor_supply','eligible_cases','info_cost','forecast_issued','forecast_correct_features','forecast_features','nominal_surplus','nominal_shortfall']
def tape(seed):
    d=old.tape(seed);r=np.random.default_rng(int(seed)+980000);d.update(donate=r.random((T,N)),receive=r.random((T,N))<.9);rng=np.random.default_rng(int(seed)+1000000);d.update(forecast_risk=rng.choice(old.RISK,(T,4),p=[.5,.15,.35]),forecast_slotcat=rng.choice(3,(T,4),p=[.35,.4,.25]),forecast_correct_risk=rng.random((T,4)),forecast_correct_slots=rng.random((T,4)));return d
def stacked():
    ts=[tape(s) for s in SEEDS];return {k:np.stack([v[k] for v in ts]) for k in ts[0]}
def run(duration,B,cells=CELLS,seeds=SEEDS,save=True):
    ts=[tape(s) for s in seeds];d={k:np.stack([v[k] for v in ts]) for k in ts[0]}
    ns=len(seeds);nc=len(cells);W=ns*nc;wi=np.arange(W);idx=np.tile(np.arange(ns),nc);p0,actual0=conditions(d,duration,B)
    name,mode,rec,K,M,A,Q,S,F,B0,L,hold,R,Z,acc,tau,C,H,G,P=[np.repeat([c[j] for c in cells],ns) for j in range(20)]
    coeff=read();k0=POPCOUNT[actual0];d["forecast_slots"]=np.array([2,4,6] if B=="scarce" else [4,6,8])[d["forecast_slotcat"]]
    weights=np.zeros((W,2,10))
    for l in (2,4):
        for z in (1,2):weights[(L==l)&(Z==z)]=np.array(coeff[f"{duration}/{B}/{l}/{z}"])
    wealth=d['initial'][idx].copy().astype(np.int32);initial=wealth.copy();poor=np.argsort(initial,axis=1,kind='stable')[:,:16]
    timer=np.zeros((W,N),np.int8);kind=np.zeros_like(timer)
    # round raw arrays exact per-founder, per-world counters
    stocks=np.empty((T+1,W,N),np.uint16);stocks[0]=wealth
    actions=np.empty((T,W,N),np.uint8);flags=np.empty_like(actions);grants=np.empty_like(actions) # bits 0-1 prevent, 2-3 recovery, bit4 subsidy, bit5 donation
    counts=np.zeros((T,W,len(MET)-4),np.int32)
    signals=np.zeros((T,W,4),np.int8);service=np.zeros((T,W,4,7),np.int8);predlog=np.zeros((T,W,4,4),np.uint8) # eligible, signal, matured, base funded, surge reserved/available, base used, surge used
    for t in range(T):
        p=p0[idx,t];actual=actual0[idx,t];registered=d['recognition'][idx,t]<rec[:,None];pr=d['priority'][idx,t];hp=HOME[pr]
        live=wealth>0;rest=live&(timer>0);able=live&~rest
        donor=(wealth>=10)&(d['donate'][idx,t]<P[:,None]);rd=donor[wi[:,None],pr];drank=np.cumsum(rd,axis=1);supply=rd.sum(axis=1)
        wantp=able&(wealth<=A[:,None])&d['receive'][idx,t]
        wantq=rest&(kind==36)&(wealth<=4)&(Q[:,None]>0)&d['receive'][idx,t]
        request=2*(wantp|wantq)
        rq=request[wi[:,None],pr];cum=np.cumsum(rq,axis=1)
        ranked=np.minimum(rq,np.maximum(0,supply[:,None]-(cum-rq)))
        grant=np.zeros_like(wealth);grant[wi[:,None],pr]=ranked;used=grant.sum(axis=1)
        preg=grant*wantp;regq=grant*wantq
        enabled=(Z>0)&(t+L<T)&((C==0)|(used<supply))
        info=(enabled&(C>0)).astype(int);used+=info
        # Permanent readiness is funded before activity. Prior demand controls matured capacity.
        matured=np.zeros((W,4),np.int8)
        for lag in (1,2,4):
            for w in (1,3):
                if t>=lag:
                    v=signals[max(0,t-lag-w+1):t-lag+1].max(axis=0)
                    matured=np.where(((L==lag)&(hold==w))[:,None],v,matured)
        base=np.zeros((W,4),np.int16);reserve=np.zeros_like(base)
        for j in range(8):
            edge=(t+j%4)%4;ok=(F==3)&(j//4<B0)&(used<supply);base[:,edge]+=ok;used+=ok
        for j in range(8):
            edge=(t+j%4)%4;ok=(F==3)&(R==1)&(j//4<matured[:,edge])&(used<supply);reserve[:,edge]+=ok;used+=ok
        base_exp=base.sum(axis=1);res_exp=reserve.sum(axis=1);fixed=base_exp+res_exp
        paid0=np.zeros_like(donor);paid0[wi[:,None],pr]=rd&(drank<=used[:,None])
        wealth=wealth+grant-paid0
        assert np.all(wealth>=0) and np.array_equal(paid0.sum(axis=1),used)
        act=np.where(rest,kind,0).astype(np.uint8);gp=p[:,HOME]
        compat=able&~d['alone'][idx,t]&(gp<=TOL[d['tol'][idx,t]])&(5*(1-gp)>=1)
        rank=compat[wi[:,None],pr]
        for h in range(4):
            good=rank&(hp==h);win=good&(np.cumsum(good,axis=1)<=10)
            act[wi[:,None],pr]=np.where(win,2,act[wi[:,None],pr])
        claims=np.zeros((W,4,2),np.uint16);people=np.full((W,4,8,2),-1,np.int16)
        for i in range(N):
            a=pr[:,i];h=HOME[a];left=(h-1)%4;right=h
            eligible=able[wi,a]&(act[wi,a]==0)&~d['alone'][idx,t,a]&d['travel'][idx,t,a]&(mode!='none')
            if not eligible.any():continue
            masks=[]
            for e,side in ((left,1),(right,0)):
                occupied=np.where(registered[wi,e],claims[wi,e,0]|claims[wi,e,1],claims[wi,e,side])
                allowed=np.where(mode=='separation',15 if side==0 else 240,255)
                afford=wealth[wi,a]>1+K*registered[wi,e]
                masks.append(np.where(afford,actual[wi,e]&(255^occupied)&allowed,0).astype(np.uint16))
            ml,mr=masks;cl,cr=POPCOUNT[ml],POPCOUNT[mr];sel=(cl>cr)|((cl==cr)&(left<right))
            edge=np.where(sel,left,right);side=sel.astype(np.int8);mask=np.where(sel,ml,mr);send=eligible&(mask!=0)
            ranks=d['slotrank'][idx,t,edge,side];hit=(mask[:,None]&(1<<ranks))!=0;s=ranks[wi,np.argmax(hit,axis=1)]
            act[wi,a]=np.where(send,3+8*edge+s,act[wi,a]);claims[wi,edge,side]|=np.where(send,1<<s,0).astype(np.uint16)
            people[wi,edge,s,side]=np.where(send,a,people[wi,edge,s,side])
        act=np.where(able&(act==0),1,act).astype(np.uint8)
        dup=(people>=0).all(axis=-1);i0=np.maximum(people[:,:,:,0],0);i1=np.maximum(people[:,:,:,1],0)
        w0=wealth[wi[:,None,None],i0];w1=wealth[wi[:,None,None],i1]
        auth=d['accept'][idx[:,None,None],t,i0]&d['accept'][idx[:,None,None],t,i1]
        a0=(w0>2)|((S[:,None,None]>0)&(w0==2)&d['receive'][idx[:,None,None],t,i0])
        a1=(w1>2)|((S[:,None,None]>0)&(w1==2)&d['receive'][idx[:,None,None],t,i1])
        eligible=dup&auth&a0&a1
        demand=eligible.sum(axis=-1)
        raw=np.clip(demand-B0[:,None],0,M[:,None]-B0[:,None])
        signals[t]=np.where(((Z==0)|(t+L<T))[:,None],raw,0)
        fp=p.copy();fk=k0[idx,t].copy();correct=np.zeros(W,np.int32)
        for l in (2,4):
            if t+l<T:
                sel=enabled&(Z==2)&(L==l)
                if sel.any():
                    a,b,h=channels(d,idx[sel],t,l,acc[sel],p0,k0);fp[sel]=a;fk[sel]=b;correct[sel]=h
        x=features(demand,p,k0[idx,t],live.reshape(W,4,16).mean(-1),fp,fk)
        prob=sigmoid(np.einsum('wef,wkf->wek',x,weights));prob[:,:,1]=np.minimum(prob[:,:,0],prob[:,:,1])
        pred=(prob>=tau[:,None,None]).sum(-1)
        signals[t]=np.where(enabled[:,None],pred,signals[t])
        # W=1, exactly L future rounds. L0 is direct reactive only.
        matured=np.where((L==0)[:,None],signals[t],matured)
        predlog[t]=np.stack([np.broadcast_to(enabled[:,None],(W,4)),np.rint(fp*100),fk,np.broadcast_to(correct[:,None],(W,4))],axis=-1).astype(np.uint8)
        surge=np.where((R==1)[:,None],reserve,matured)
        med=np.zeros_like(dup);subs=np.zeros_like(wealth);medcount=np.zeros((W,4),np.int16);base_used=np.zeros_like(base);surge_used=np.zeros_like(base)
        adaptive=np.zeros(W,np.int32);subcases=np.zeros(W,np.int32);capacity_denied=np.zeros(W,np.int32);budget_denied=np.zeros(W,np.int32)
        for j in range(4):
            e=(t+j)%4
            for k in range(8):
                s=d['case_rank'][idx,t,e,k];i=i0[wi,e,s];l=i1[wi,e,s]
                needs0=w0[wi,e,s]==2;needs1=w1[wi,e,s]==2
                needed=needs0.astype(int)+needs1.astype(int)
                isbase=base_used[:,e]<base[:,e]
                issurge=~isbase&(surge_used[:,e]<surge[:,e])
                cap=np.where(F==0,medcount[:,e]<M,isbase|issurge)
                extra_cost=(F==3)&issurge&(R==0)
                charge=needed+extra_cost
                choose=eligible[wi,e,s]&cap&(used+charge<=supply)
                capacity_denied+=eligible[wi,e,s]&~cap
                budget_denied+=eligible[wi,e,s]&cap&(used+charge>supply)
                med[wi,e,s]=choose;medcount[:,e]+=choose
                base_used[:,e]+=choose&(F==3)&isbase;surge_used[:,e]+=choose&(F==3)&issurge
                subs[wi,i]+=choose&needs0;subs[wi,l]+=choose&needs1
                used+=charge*choose;adaptive+=choose&extra_cost;subcases+=choose&(needed>0)
        service[t]=np.stack((demand,signals[t],matured,base,surge,base_used,surge_used),axis=-1)
        assert np.all(base_used<=base) and np.all(surge_used<=surge)
        assert np.all(medcount<=M[:,None])
        paid=np.zeros_like(donor);paid[wi[:,None],pr]=rd&(drank<=used[:,None]);extra=paid&~paid0
        assert np.array_equal(paid.sum(axis=1),grant.sum(axis=1)+subs.sum(axis=1)+fixed+adaptive+info)
        assert not np.any(paid&~donor) and not np.any((grant+subs>0)&~d['receive'][idx,t])
        low=(w0-1<=3).astype(int)+(w1-1<=3).astype(int)
        harm=dup&~med&(d['incident'][idx,t]<np.minimum(1,H[:,None,None]*(1+G[:,None,None]*low)))
        visitor=(act>=3)&(act<=34);code=np.clip(act.astype(int)-3,0,31);edge=code//8;s=code%8;side=(HOME!=edge).astype(np.int8)
        duplicate=visitor&dup[wi[:,None],edge,s];mediated=visitor&med[wi[:,None],edge,s];hit=visitor&harm[wi[:,None],edge,s]
        assert not np.any(duplicate&registered[wi[:,None],edge]) and not np.any(mediated&hit)
        wins=visitor&(~duplicate|(d['winner'][idx[:,None],t,edge,s]==side));fee=visitor&registered[wi[:,None],edge]&(K[:,None]>0)
        gross=5*((act==2)&(d['draw'][idx,t]>=gp))+5*(wins&(d['draw'][idx,t]>=.1))+(act==1)*d['private'][idx,t]
        pre=wealth+subs-extra+gross-visitor-fee-mediated
        assert np.all(pre>=0)
        care=np.minimum(pre,2*hit);pre-=care;upkeep=np.minimum(pre,2*live)
        wealth=pre-upkeep
        assert np.array_equal(wealth.sum(axis=1),stocks[t].sum(axis=1)+gross.sum(axis=1)-visitor.sum(axis=1)-fee.sum(axis=1)-mediated.sum(axis=1)-care.sum(axis=1)-upkeep.sum(axis=1)-fixed-adaptive-info)
        timer=np.maximum(timer-1,0);timer=np.where(mediated,1,np.where(hit,2,timer));timer=np.where(wealth>0,timer,0).astype(np.int8)
        kind=np.where(mediated,35,np.where(hit,36,kind));kind=np.where(timer>0,kind,0).astype(np.int8)
        actions[t]=act;stocks[t+1]=wealth;flags[t]=(fee+2*mediated+4*hit+8*duplicate+16*wins+32*care).astype(np.uint8)
        grants[t]=(preg+4*regq+16*subs+32*paid).astype(np.uint8)
        def n(x):return x.reshape(W,-1).sum(axis=1)
        counts[t]=np.column_stack([n(gross),n(visitor),n(fee),n(mediated),n(care),n(upkeep),n(preg),n(regq),n(subs),fixed+adaptive,
            np.where(F==0,4*M,fixed+adaptive),n(paid),n(dup),n(med),n(harm),n(act==36),n(act==35),n(dup&~auth),n(dup&auth&~(a0&a1)),n(eligible&~med),n(live&(stocks[t]<=3)),n(live),n(request),n(request-grant),subcases,n(med),base_exp,res_exp+adaptive,n(base_used),n(surge_used),fixed+adaptive-n(base_used)-n(surge_used),capacity_denied,budget_denied,supply,n(eligible),info,enabled&(Z==2),correct,8*(enabled&(Z==2)),n(np.maximum(matured-raw,0)),n(np.maximum(raw-matured,0))])
        assert np.array_equal(act>0,live)
    last=wealth>0;metrics=np.column_stack([100*last.mean(axis=1),100*np.take_along_axis(last,poor,axis=1).mean(axis=1),100*last.reshape(W,4,16).mean(axis=2).min(axis=1),wealth.sum(axis=1),counts.sum(axis=0)])
    if save:
        np.savez_compressed(f'raw_d{duration}_{B}.npz',stocks=stocks.reshape(T+1,nc,ns,N),actions=actions.reshape(T,nc,ns,N),effects=flags.reshape(T,nc,ns,N),transfers=grants.reshape(T,nc,ns,N),counts=counts.reshape(T,nc,ns,-1),service=service.reshape(T,nc,ns,4,7),prediction=predlog.reshape(T,nc,ns,4,4),metrics=metrics.reshape(nc,ns,-1),cells=np.array(cells),seeds=seeds,metrics_names=MET)
        print(duration,B,W,'trajectories',flush=True)
    return stocks,actions,flags,grants,counts,metrics,service,predlog
if __name__=='__main__':
    for e in ENVS:run(*e)
