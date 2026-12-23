"""Independent verification and paired outcome analysis, V088."""
from model088 import *
import csv
rng=np.random.default_rng(1088)
draw=rng.integers(0,len(SEEDS),(2000,len(SEEDS)))
def write(name,records):
    keys=list(dict.fromkeys(k for r in records for k in r))
    with open(ROOT/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(records)
def eq(a,b):np.testing.assert_array_equal(a,b)
def first_event(mask,window,start):
    e=mask&window
    return np.where(e.any(1),e.argmax(1)-start,-1)
def observed_mean(x):return float(x[x>=0].mean()) if np.any(x>=0) else float('nan')
def analyse(args):
    regime,paid=args
    with np.load(ROOT/f'raw_{regime}_{paid}.npz',allow_pickle=False) as z:
        md=json.loads(str(z['metadata']));assert md['policies']==list(POLICIES088) and md['seed_ids']==list(SEEDS)
        arr=[z[name] for name in NAMES]
    env=[environment(s) for s in SEEDS];sen=[sensor_environment(s) for s in SEEDS]
    real_high=np.stack([e[3] for e in env]).astype(bool);risk=np.stack([e[10] for e in env])<.5
    pu=np.stack([e[12] for e in env]);du=np.stack([e[4] for e in env])
    initial=np.array([e[0].sum() for e in env]);original=np.stack([e[2][:,:,1] for e in env])
    su,tu,eu,cu=[np.stack([e[i] for e in sen]) for i in range(4)]
    drift=np.array([[v for _,v in schedule083(regime,s)] for s in SEEDS])
    windows=np.array(md['windows']);starts,ends=windows.T
    assert all(list(x)==list((32,48) if regime=='relapse' else window082(regime,s)) for s,x in zip(SEEDS,windows))
    tgrid=np.arange(ROUNDS)[None,:];ix=np.arange(len(SEEDS))
    recwindow=(tgrid>=starts[:,None])&(tgrid<ends[:,None]);poor=drift>.0;clear=~poor
    assert np.all(clear|poor)
    results=[];perseed=[];curves=[];segments=[];pairs=[];cohorts=[];allmet={}
    for j,policy_label in enumerate(POLICIES088):
        name,u,mark=policy_label.split(':');kind=mark[0];units=int(u);root=mark.split('C')[0];floor_units=int(root[1:]) if len(root)>1 else 0;grant_cap=int(mark.split('C')[1]) if 'C' in mark else 0;added=units*N
        initial_runway=0 if kind=='P' else added//2 if kind=='S' else added
        # Independent parameter decoding (not calling model decode).
        isnew=name in STARTUPS
        tri=':' not in name;isconfirm=isnew or name.startswith('c') and tri
        strict=isnew or name.startswith('strict') or name.endswith('_strict')
        threshold=int(name[1:]) if isnew and name.startswith('T') else 800
        startup_h=int(name[-1]) if isnew and name.startswith('StartH') else 0
        hold_h=int(name[-1]) if isnew and name.startswith('HoldH') else 4
        advance=0
        if isnew and name.startswith('A'):advance=int(name[1:].split('C')[0].split('Recur')[0])
        recur=name=='A8Recur'
        precap=int(name[-1]) if name in ('A8C2','A8C8') else 4
        release_h=24 if name=='Fast24' else 48
        if not tri:sensor,memory=name.split(':');probe=0
        else:
            sensor=name if isconfirm else 'pace48';memory='decay'+str(hold_h) if isnew else 'decay2' if name.startswith('tri2') else 'decay4'
            probe=int(name.rsplit('_r',1)[1]) if '_r' in name else 0
        confirm_cap=4 if isnew else int(name[1]) if isconfirm else 0
        error=20 if '_low' in name else 5
        price=4 if '_hi4' in name else 1
        cap=int(memory[5:]) if memory.startswith('count') else 80
        half=0 if memory.startswith('count') else int(memory[5:].split('_')[0])
        factors=np.rint(1000*2.**(-np.arange(49)/half)).astype(int) if half else np.full(49,1000)
        starting_factors=np.rint(1000*2.**(-np.arange(49)/startup_h)).astype(int) if startup_h else factors
        reserve=96
        pprobe=0
        r,x,jus,h,c,assign,g,mask,status,recon,ctrl,sc,ss,bl,hs,m,state,boot,runway,premaintenance,support,allocation,grants,cap_ledger=[a[j].astype(np.int64) for a in arr]
        fresh=run(SEEDS[0],regime,paid,policy_label)
        for a,i in zip(arr,KEEP):eq(a[j,0],fresh[i])
        f=lambda n:r[:,:,FIELDS.index(n)]
        xf=lambda n:x[:,:,XFIELDS.index(n)]
        jf=lambda n:jus[:,:,JFIELDS.index(n)]
        hf=lambda n:h[:,:,HFIELDS.index(n)]
        cf=lambda n:c[:,:,CFIELDS.index(n)]
        gf=lambda n:g[:,:,GFIELDS.index(n)]
        rf=lambda n:recon[:,:,RFIELDS.index(n)]
        sf=lambda n:sc[:,:,SFIELDS.index(n)]
        mf=lambda n:m[:,:,MFIELDS.index(n)]
        qf=lambda n:state[:,:,QFIELDS.index(n)]
        tf=lambda n:boot[:,:,TFIELDS.index(n)]
        S=lambda a:a.sum(1)
        alive=f('alive');prealive=np.column_stack((np.full(len(SEEDS),N),alive[:,:-1]))
        remain=runway[:,:,1];before_r=runway[:,:,0];paid_r=runway[:,:,3]
        allocation_before=allocation[:,:,0];grant=allocation[:,:,7]
        eq(allocation_before,np.column_stack((np.full(len(SEEDS),initial_runway),remain[:,:-1])))
        eq(before_r,allocation_before-grant);eq(before_r,allocation[:,:,8])
        eq(remain,before_r-paid_r);assert np.all(remain>=0)
        eligible=premaintenance>0
        eq(eligible.sum(2),prealive-f('trip_deaths'));eq(runway[:,:,2],eligible.sum(2))
        eq(paid_r,np.minimum(before_r,eligible.sum(2)));eq(support.sum(2),paid_r)
        eq(runway[:,:,4],eligible.sum(2)-paid_r);eq(f('maintenance'),eligible.sum(2))
        order=np.argsort(np.where(eligible,premaintenance,np.iinfo(np.int64).max),axis=2,kind='stable')
        ranks=np.argsort(order,axis=2)
        eq(support,(ranks<paid_r[:,:,None])&eligible)
        post=premaintenance-eligible+support
        assert np.all(post>=0)
        eq(post.sum(2),f('personal'));eq((post>0).sum(2),alive)
        eq(f('maintenance_deaths'),(eligible&(post==0)).sum(2))
        assert not jf('escrow').any()
        total=f('personal')+f('fund')+f('estate')+jf('escrow')+sf('budget_after')+remain
        net=f('harvest')-f('travel')-hf('safety_cost')-cf('coord_cost')-sf('cost')
        overhead=f('audit_cost')+jf('security_cost')+jf('case_cost')+jf('aid_admin')+jf('facility')
        fully_costed=net-f('maintenance')-overhead
        prev_living=np.concatenate((np.ones((len(SEEDS),1,N),bool),(post[:,:-1]>0)),1)
        eq(prev_living.sum(2),prealive);eq(allocation[:,:,1],prealive)
        feedback=np.zeros_like(fully_costed);nproductive=np.zeros_like(feedback)
        for t in range(ROUNDS):
            feedback[:,t]=fully_costed[:,max(t-4,0):t].sum(1)
            nproductive[:,t]=(f('productive')[:,max(t-4,0):t]>0).sum(1)
        supported=(mf('weight')>=threshold)&(mf('open_low')>0)
        eq(allocation[:,:,2],supported);eq(allocation[:,:,3],feedback);eq(allocation[:,:,4],nproductive)
        feedback_ok=(feedback>0)&(nproductive>=2)
        trigger=supported if kind in ('G','H') else supported&feedback_ok if kind=='F' else np.zeros_like(supported)
        active_cap=np.where(feedback_ok,grant_cap,1) if kind=='H' else np.full_like(feedback,grant_cap)
        eq(cap_ledger[:,:,0],feedback_ok);eq(cap_ledger[:,:,1],active_cap)
        target=prealive*floor_units
        eq(allocation[:,:,5],trigger);eq(allocation[:,:,6],target)
        excess=np.where(trigger&(prealive>0),np.maximum(0,allocation_before-target),0)
        expected_grant=np.where(active_cap>0,np.minimum(excess,active_cap*prealive),excess)
        eq(cap_ledger[:,:,2],excess);eq(cap_ledger[:,:,3],excess-expected_grant)
        eq(grant,expected_grant);eq(grants.sum(2),grant)
        div=np.maximum(1,prealive);each=grant//div;remainder=grant%div
        eq(grants,prev_living*(each[:,:,None]+(np.cumsum(prev_living,axis=2)<=remainder[:,:,None])))
        eq(S(paid_r+grant)+remain[:,-1],np.full(len(SEEDS),initial_runway))
        eq(total,np.column_stack((initial+added,total[:,:-1]))+fully_costed)
        eq(f('fund'),np.column_stack((np.full(len(SEEDS),4*N-reserve),f('fund')[:,:-1]))-jf('aid_admin')-xf('pool_paid')+f('fund_contribution')-cf('coord_cost'))
        eq(alive,prealive-f('trip_deaths')-f('maintenance_deaths'));assert not hf('overridden').any()
        eq((status>0).sum(2),f('accepted'));eq((status==2).sum(2),f('productive'))
        assert not np.any((status>0)&(mask==0))
        eq((status==2), (status>0)&(du>=drift[:,:,None]))
        eq(((assign!=original)&(status>0)).sum(2),cf('moved_executed'));eq(np.sort(assign,axis=2),np.sort(original,axis=2))
        eq(cf('coord_cost'),paid*(cf('groups_funded')+2*gf('planned_moved')))
        # Verify sensor from the known selectors and previous-round alive count, without calling sensor implementation.
        rate=10 if sensor=='low10' else 100
        request=(su<rate/100)&(prealive[:,:,None]>0);expected=np.zeros_like(ss);hexpected=np.zeros_like(hs)
        bcheck=np.zeros_like(bl);scheck=np.zeros_like(sc)
        spent_b=np.zeros(len(SEEDS),int);spent_c=spent_b.copy();prev_release=spent_b.copy();capcheck=np.zeros_like(qf("confirm_cap"));releasecheck=capcheck.copy()
        truth=(tu>=drift[:,:,None]).astype(int);reported=truth^(eu<.2);creported=truth^(eu<error/100)
        for t in range(ROUNDS):
            B=48 if isconfirm else reserve;C=48 if isconfirm else 0
            bb=B-spent_b;cb=C-spent_c;before=bb+cb
            bcap=t+1 if isconfirm else 2*(t+1) if sensor=='pace48' else reserve
            if isconfirm:
                base=48 if '_up_' in name else min(48,48*(t+1)//release_h)
                extra=advance*((mf('ever_warm')[:,t]==0)|((qf('unresolved')[:,t]>0)&recur))
                ccap=np.maximum(prev_release,np.minimum(48,base+extra));prev_release=ccap
                activecap=np.where(isnew&(mf('ever_warm')[:,t]==0),precap,confirm_cap)
                capcheck[:,t]=activecap;releasecheck[:,t]=ccap
            else:ccap=np.zeros(len(SEEDS),int)
            available=np.minimum(bb,bcap-spent_b)
            funded=request[:,t]&(np.cumsum(request[:,t],axis=1)<=available[:,None])
            nf=funded.sum(1);nr=request[:,t].sum(1);spent_b+=nf
            expected[:,t]=np.where(funded,2+2*truth[:,t]+reported[:,t],request[:,t])
            cfunded=np.zeros_like(funded);crequest=np.zeros_like(funded)
            if isconfirm:
                for k in np.flatnonzero((qf('unresolved')[:,t]>0)&(prealive[:,t]>0)):
                    indices=np.argsort(cu[k,t],kind='stable')
                    indices=indices[~funded[k,indices]][:activecap[k]]
                    crequest[k,indices]=True
                    lim=min(cb[k]//price,(ccap[k]-spent_c[k])//price)
                    cfunded[k,indices[:lim]]=True
                hexpected[:,t]=np.where(cfunded,2+2*truth[:,t]+creported[:,t],crequest)
            nc=cfunded.sum(1);ncr=crequest.sum(1);spent_c+=price*nc if isconfirm else 0
            ba=B-spent_b;ca=C-spent_c;after=ba+ca
            scheck[:,t,0]=before;scheck[:,t,1]=after
            scheck[:,t,2]=nr+ncr;scheck[:,t,3]=nf+nc;scheck[:,t,4]=nf+price*nc
            scheck[:,t,5]=((funded|cfunded)*truth[:,t]).sum(1)
            scheck[:,t,6]=(funded*reported[:,t]+cfunded*creported[:,t]).sum(1)
            scheck[:,t,7]=(funded*(truth[:,t]==0)*(reported[:,t]==1)+cfunded*(truth[:,t]==0)*(creported[:,t]==1)).sum(1)
            scheck[:,t,8]=(funded*(truth[:,t]==1)*(reported[:,t]==0)+cfunded*(truth[:,t]==1)*(creported[:,t]==0)).sum(1)
            scheck[:,t,9]=nf+nc*(error==20);scheck[:,t,10]=nc*(error==5)
            scheck[:,t,12]=rate*100;scheck[:,t,13]=20;scheck[:,t,14]=1;scheck[:,t,21]=reserve
            if isconfirm:
                scheck[:,t,11]=qf('unresolved')[:,t];scheck[:,t,15]=qf('unresolved')[:,t]*(1-qf('unresolved')[:,t-1]) if t else qf('unresolved')[:,t]
            if sensor=='pace48' or isconfirm:
                bcheck[:,t,0]=bb;bcheck[:,t,1]=cb;bcheck[:,t,2]=bcap;bcheck[:,t,3]=ccap;bcheck[:,t,4]=ba;bcheck[:,t,5]=ca;bcheck[:,t,6]=nr;bcheck[:,t,7]=nf;bcheck[:,t,8]=ncr;bcheck[:,t,9]=nc
                bcheck[:,t,10]=(nr-nf)*(ba>0);bcheck[:,t,11]=(nr-nf)*(ba==0)
                bcheck[:,t,12]=(ncr-nc)*(ca>=price);bcheck[:,t,13]=(ncr-nc)*(ca<price)
                bcheck[:,t,14]=price if isconfirm else 4;bcheck[:,t,16]=-1;bcheck[:,t,18]=-1;bcheck[:,t,19]=gf('history_age')[:,t];bcheck[:,t,20]=100
                if isconfirm:bcheck[:,t,21]=qf('unresolved')[:,t]
        eq(expected,ss);eq(hexpected,hs);eq(bcheck,bl)
        assert np.all(sf('budget_after')>=0) and np.all(f('fund')>=0)
        # Independent timestamped evidence reconstruction: use arrays of reports, calibration and times, not Memory.
        mcheck=np.zeros_like(m);qcheck=np.zeros_like(state);tcheck=np.zeros_like(boot);agecheck=np.zeros_like(gf('history_age'))
        for k in range(len(SEEDS)):
            ys=[];es=[];ts=[];prev=(1,1);ever=False;last=-1
            for t in range(ROUNDS):
                # Ordered chronological append; compute integer-scaled weights using the protocol.
                yy=np.asarray(ys[-cap:],dtype=np.int64);ee=np.asarray(es[-cap:],dtype=np.int64);ages=t-np.asarray(ts[-cap:],dtype=np.int64)
                active_half=startup_h if startup_h and not ever else half
                q=(starting_factors if startup_h and not ever else factors)[ages];select=q>0
                yy,ee,ages,q=yy[select],ee[select],ages[select],q[select]
                w=int(np.rint((q*(100-2*ee)).sum()/1000));a=int(np.rint((q*(100*yy-ee)).sum()/1000));mass=q.sum()
                den=w+400;score=np.clip(200+a,0,den);prior_ever=ever;ever=ever or w>=threshold
                cold=(w<threshold) and not (memory.endswith('_lock') and ever)
                thresholds=tuple(-2*int(pr) if memory.endswith('_open') else 2*(1-pr) if memory.endswith('_close') else 0 for pr in prev)
                margin=48*score-(32+3*paid)*den
                gates=tuple(int(cold or v>tt*den) for v,tt in zip((margin,margin-den),thresholds))
                unresolved=tri and w<threshold and (ever or strict)
                if unresolved:cold=False;gates=(0,0)
                qcheck[k,t,:5]=[2 if unresolved else 3 if cold else gates[0],2 if unresolved else 3 if cold else gates[1],unresolved,cold,probe if unresolved else 0]
                qcheck[k,t,-1]=prior_ever
                if isconfirm:qcheck[k,t,5:10]=[capcheck[k,t],error,price,unresolved,unresolved and (t==0 or not qcheck[k,t-1,2])]
                tcheck[k,t]=[threshold,active_half,releasecheck[k,t],capcheck[k,t],ever and not prior_ever,prior_ever,max(0,threshold-w),advance,recur]
                mcheck[k,t]=[len(yy),yy.sum(),w,a,score,den,cold,ever,*prev,*thresholds,*gates,mass,int(np.rint(1000*(q*ages).sum()/mass)) if mass else 0,len(ys),w<threshold and ever]
                prev=gates;agecheck[k,t]=t-last
                real=status[k,t][status[k,t]>0];samples=ss[k,t][ss[k,t]>=2]
                conf_order=np.argsort(cu[k,t],kind='stable');confirm=hs[k,t,conf_order];confirm=confirm[confirm>=2]
                y=np.r_[real==2,(samples-2)%2,(confirm-2)%2].astype(int);e=np.r_[np.zeros(len(real),int),np.full(len(samples),20,int),np.full(len(confirm),error,int)]
                ys.extend(y.tolist());es.extend(e.tolist());ts.extend([t]*len(y))
                if len(y):last=t
        eq(mcheck,m);eq(qcheck,state);eq(tcheck,boot);eq(agecheck,gf('history_age'));eq(mf('n'),gf('history_n'));eq(mf('reported'),gf('history_success'))
        scheck[:,:,17]=mf('weight');scheck[:,:,18]=mf('score');scheck[:,:,19]=mf('den');eq(scheck,sc)
        low=48*mf('score')-(32+3*paid)*mf('den')
        eq(np.rint(100*low/mf('den')),gf('low_margin100'));eq(np.rint(100*(low-mf('den'))/mf('den')),gf('guarded_margin100'))
        eq(mf('open_low'),gf('open_low'));eq(mf('open_guarded'),gf('open_guarded'))
        openrisk=np.where(risk,mf('open_guarded')[:,:,None],mf('open_low')[:,:,None]).astype(bool)
        expectedmask=real_high&(openrisk|((qf("unresolved")[:,:,None]>0)&~risk&(pu<probe/100)));eq(expectedmask,mask)
        expectedctrl=np.zeros_like(ctrl);expectedctrl[:,:,1]=pprobe*100;expectedctrl[:,:,3]=np.arange(1,49)
        eq(expectedctrl,ctrl)
        exploratory=(status>0)&~openrisk
        eq(exploratory.sum(2),rf('trips'));eq((exploratory&(status==2)).sum(2),rf('productive'));eq(rf('harvest'),48*rf('productive'))
        eq((exploratory&risk).sum(2),rf('safety'))
        assert np.all(rf('travel')>=16*rf('trips')+16*rf('productive')) and np.all(rf('travel')<=32*rf('trips'))
        # Measures separate estimated probability, gates, information and execution.
        gate=mf('open_low').astype(bool);cold=mf('cold').astype(bool);recold=mf('recold').astype(bool)
        score=mf('score')/mf('den');cost=sf('cost');rcost=rf('travel')+rf('safety')
        unk=qf('unresolved').astype(bool)
        confirm_funded=(hs>=2).sum(2)
        met=dict(unresolved=S(unk),unknown_poor=S(unk&poor),unknown_clear=S(unk&clear),unresolved_resolved=(unk[:,:-1]&~unk[:,1:]).sum(1),startup_unknown=S(unk&(mf('ever_warm')==0)),recurrence_unknown=S(unk&(mf('ever_warm')>0)),probe_trips=S(rf('trips')),probe_productive=S(rf('productive')),probe_net=S(rf('harvest')-rcost),probe_harm=S(rf('harm')),probe_deaths=S(rf('trip_deaths')),confirm_funded=S(confirm_funded),confirm_spend=S(confirm_funded*price),confirm_denials=S((hs==1).sum(2)),background_funded=S((ss>=2).sum(2)),survival=100*alive[:,-1]/N,wealth=total[:,-1]/N,net=S(net),harvest=S(f('harvest')),travel=S(f('travel')),harm=S(hf('harm')),trip_deaths=S(f('trip_deaths')),aid=S(xf('pool_paid')),sensor_cost=S(cost),sensor_funded=S(sf('funded')),recon_cost=S(rcost),observation_cost=S(rcost+cost),mae=np.abs(score-(1-drift)).mean(1),wrong_open=S(gate&poor),wrong_closed=S(~gate&clear),cold_open_poor=S(cold&poor),recold=S(recold),recold_bypass=S(recold&cold),cold_rounds=S(cold),gate_flips=(gate[:,1:]!=gate[:,:-1]).sum(1),weighted_age=(mf('weighted_age1000')/1000).sum(1)/np.maximum(1,(mf('sample_mass1000')>0).sum(1)),effective_weight=mf('weight').mean(1),sample_mass=mf('sample_mass1000').mean(1)/1000,archive_count=mf('archive_count')[:,-1])
        warm=tf('first_warm').astype(bool);warmtime=np.where(warm.any(1),warm.argmax(1),-1);favorable=(gate&(mf('weight')>=threshold))
        favtime=np.where(favorable.any(1),favorable.argmax(1),-1)
        met.update(first_attained=100*(warmtime>=0),attained_by_10=100*((warmtime>=0)&(warmtime<=10)),attained_by_20=100*((warmtime>=0)&(warmtime<=20)),ever_favorable=100*(favtime>=0),max_weight=mf('weight').max(1),maintenance_deaths=S(f('maintenance_deaths')),ever_reentered=100*((unk&(mf('ever_warm')>0)).any(1)),recurrence_after_warm=S(unk&(mf('ever_warm')>0)))
        transitions=[]
        if regime!='persistent':
            detected=first_event(f('productive')>0,recwindow,starts);opened=first_event(gate,recwindow,starts);sensed=first_event(sf('reported_positive')>0,recwindow,starts)
            closed_before=~gate[ix,starts-1]
            met.update(recovery_trip=100*(detected>=0),recovery_open=100*(opened>=0),recovery_report=100*(sensed>=0),recovery_net=S(net*recwindow),recovery_unknown=S(unk&recwindow),budget_at_change=sf('budget_before')[ix,starts],recovery_wrong_closed=S(~gate&recwindow),survival_pre=100*alive[ix,starts-1]/N)
            transitions.append(('recovery',opened,closed_before,detected,starts,ends))
        else:detected=opened=sensed=np.full(len(SEEDS),-1)
        if regime in ('pulse','relapse'):
            ds,de=(24,48) if regime=='pulse' else (16,32)
            down=(tgrid>=ds)&(tgrid<de)
            closure=first_event(~gate,down,ds);trip=first_event(f('productive')>0,down,ds)
            met.update(decline_closed=100*(closure>=0),decline_wrong_open=S(gate&down),decline_harm=S(hf('harm')*down),decline_net=S(net*down))
            transitions.append(('decline',closure,gate[:,ds-1],trip,np.full(len(SEEDS),ds),np.full(len(SEEDS),de)))
        exhaust=(remain==0)&(initial_runway>0)
        ex_time=np.where(exhaust.any(1),exhaust.argmax(1),-1)
        fully_costed=net-f('maintenance')-overhead
        last8=fully_costed[:,-8:].sum(1)
        post8_no_subsidy=(paid_r[:,-8:]+grant[:,-8:]).sum(1)==0
        grant_event=grant>0;grant_time=np.where(grant_event.any(1),grant_event.argmax(1),-1);last_grant=np.where(grant_event.any(1),ROUNDS-1-grant_event[:,::-1].argmax(1),-1)
        following_poor=np.zeros_like(poor)
        for t in range(ROUNDS):following_poor[:,t]=poor[:,t+1:min(t+5,ROUNDS)].any(1)
        met.update(grant_total=S(grant),grant_any=100*grant_event.any(1),grant_rounds=S(grant_event),grant_poor=S(grant*poor),
                   grant_following_poor=S(grant*following_poor),grant_poor_rounds=S(grant_event&poor),
                   grant_following_poor_rounds=S(grant_event&following_poor),trigger_rounds=S(trigger),
                   grant_last8=S(grant[:,-8:]),multi_grant=100*(S(grant_event)>1),withheld_by_cap=S(cap_ledger[:,:,3]),cap_constrained_rounds=S(cap_ledger[:,:,3]>0),
                   released_leading=S(grant*~feedback_ok),released_feedback=S(grant*feedback_ok),feedback_trigger_fraction=100*(supported&(feedback>0)&(nproductive>=2)).mean(1))

        met.update(initial_added=np.full(len(SEEDS),added),reserve_spend=S(paid_r),reserve_remaining=remain[:,-1],
            exhausted=100*(ex_time>=0),last8_net=last8,last8_harvest=f('harvest')[:,-8:].sum(1),
            last8_productive=100*(f('productive')[:,-8:].sum(1)>0),
            last8_no_subsidy=100*post8_no_subsidy,
            last8_viability=100*((alive[:,-1]>0)&post8_no_subsidy&(last8>0)&(f('productive')[:,-8:].sum(1)>0)),
            total_stock=total[:,-1],stock_change=total[:,-1]-initial-added,maintenance=S(f('maintenance')),overhead=S(overhead),
            survival_16=100*alive[:,15]/N,survival_32=100*alive[:,31]/N)
        if name=='c4_pace_hi1_strict':
            assert not warm.any() and not status.any() and mf('weight').max()<800 and not grant.any()
        tag=dict(regime=regime,paid=paid,policy=policy_label,route=name,mode=kind,allocation=mark,grant_cap=grant_cap,protected_floor=floor_units,runway_units=units,sensor=sensor,memory=memory)
        summary={**tag,**{key:float(v.mean()) for key,v in met.items()},'first_attain_latency':observed_mean(warmtime),'first_favorable_latency':observed_mean(favtime),'survival_at_attainment':float(100*prealive[ix[warmtime>=0],warmtime[warmtime>=0]].mean()/N) if (warmtime>=0).any() else float('nan'),'budget_at_attainment':float(sf('budget_before')[ix[warmtime>=0],warmtime[warmtime>=0]].mean()) if (warmtime>=0).any() else float('nan')}
        for label,event,at_risk,trip,start,end in transitions:
            assert np.all(event<end-start) and np.all(trip<end-start)
            for suffix,eligible in [('all',np.ones(len(SEEDS),bool)),('prior_opposite',at_risk)]:
                v=event[eligible];tr=trip[eligible]
                summary.update({f'{label}_{suffix}_n':len(v),f'{label}_{suffix}_event_pct':100*(v>=0).mean() if len(v) else float('nan'),f'{label}_{suffix}_latency':observed_mean(v),f'{label}_{suffix}_trip_pct':100*(tr>=0).mean() if len(tr) else float('nan'),f'{label}_{suffix}_trip_latency':observed_mean(tr)})
            for k in range(len(SEEDS)):segments.append(dict(**tag,seed=SEEDS[k],transition=label,start0=int(start[k]),stop0=int(end[k]),prior_opposite=int(at_risk[k]),gate_latency=int(event[k]),trip_latency=int(trip[k])))
        ok=ex_time>=0
        summary.update(grant_n=int((grant_time>=0).sum()),first_grant_round0=observed_mean(grant_time),last_grant_round0=observed_mean(last_grant),mean_reserve_at_release=float(allocation[:,:,8][grant_event].mean()) if grant_event.any() else float('nan'),exhaustion_n=int(ok.sum()),exhaustion_round0=observed_mean(ex_time),
            survival_at_exhaustion=float(100*alive[ix[ok],ex_time[ok]].mean()/N) if ok.any() else float('nan'),
            survival_end_exhausted=float(100*alive[ok,-1].mean()/N) if ok.any() else float('nan'),
            productive_after_exhaustion=100*float(((f('productive')>0)&(tgrid>ex_time[:,None])).any(1)[ok].mean()) if ok.any() else float('nan'))
        results.append(summary);allmet[policy_label]=met
        for k,s in enumerate(SEEDS):perseed.append(dict(**tag,seed=s,recovery_start0=int(starts[k]),exhaustion_round0=int(ex_time[k]),first_grant_round0=int(grant_time[k]),last_grant_round0=int(last_grant[k]),first_attain_round0=int(warmtime[k]),first_favorable_round0=int(favtime[k]),**{key:float(v[k]) for key,v in met.items()},trip_latency=int(detected[k]),open_latency=int(opened[k]),sensor_latency=int(sensed[k])))
        for t in range(ROUNDS):curves.append(dict(**tag,round=t+1,survival=100*alive[:,t].mean()/N,net=net[:,t].mean(),open_pct=100*gate[:,t].mean(),unknown_pct=100*unk[:,t].mean(),confirm_funded=confirm_funded[:,t].mean(),cold_pct=100*cold[:,t].mean(),recold_pct=100*recold[:,t].mean(),forecast=score[:,t].mean(),truth=(1-drift[:,t]).mean(),sensor_funded=sf('funded')[:,t].mean(),threshold=threshold,effective_weight=mf('weight')[:,t].mean(),attained_pct=100*mf('ever_warm')[:,t].mean(),confirmation_release=tf('confirmation_release')[:,t].mean(),weighted_age=mf('weighted_age1000')[:,t].mean()/1000,reserve_remaining=remain[:,t].mean(),reserve_spend=paid_r[:,t].mean(),grant=grant[:,t].mean(),trigger_pct=100*trigger[:,t].mean(),cap_constrained=cap_ledger[:,t,3].mean(),fully_costed=fully_costed[:,t].mean()))
        if regime=='random':
            for label,lo,hi in (('early',8,16),('mid',17,31),('late',32,40)):
                ok=(starts>=lo)&(starts<=hi)
                cohorts.append(dict(**tag,cohort=label,n=int(ok.sum()),**{key:float(v[ok].mean()) for key,v in met.items()}))
    refpairs=set()
    for u in STOCKS:
        for mark in ALLOCATION:
            for ref in ('R','P','S'):
                if mark!=ref:refpairs.add((f'A8Recur:{u}:{mark}',f'A8Recur:{u}:{ref}'))
        for mark in ('G4C1','G4C2','G4C4','G4C8'):refpairs.add((f'A8Recur:{u}:{mark}',f'A8Recur:{u}:G4'))
        for mark in ('F4C2','F4C4'):refpairs.add((f'A8Recur:{u}:{mark}',f'A8Recur:{u}:F4'))
        for a,b in zip((1,2,4),(2,4,8)):refpairs.add((f'A8Recur:{u}:G4C{b}',f'A8Recur:{u}:G4C{a}'))
        refpairs.add((f'A8Recur:{u}:F4C4',f'A8Recur:{u}:F4C2'))
        for mark in ('H4C4','H4C8'):
            for ref in ('G4C1','F4','G4'):refpairs.add((f'A8Recur:{u}:{mark}',f'A8Recur:{u}:{ref}'))
        refpairs.add((f'A8Recur:{u}:R','A8Recur:0:R'))
    refpairs|={(f'A8Recur:24:{mark}',f'A8Recur:16:{mark}') for mark in ALLOCATION}
    refpairs.add(('c4_pace_hi1_strict:16:G4C1','c4_pace_hi1_strict:16:G4'))
    for p,ref in sorted(refpairs):
        for metric,vals in allmet[p].items():
            delta=vals.astype(float)-allmet[ref][metric].astype(float)
            ci=np.quantile(delta[draw].mean(1),[.025,.975])
            pairs.append(dict(regime=regime,paid=paid,policy=p,reference=ref,metric=metric,difference=delta.mean(),lo=ci[0],hi=ci[1]))
    print(regime,paid,'validated',flush=True)
    return results,perseed,curves,segments,pairs,cohorts
if __name__=='__main__':
    accum=[[] for _ in range(6)]
    with ProcessPoolExecutor(max_workers=8) as ex:
        for items in ex.map(analyse,product(REGIMES088,(0,1))):
            for a,b in zip(accum,items):a.extend(b)
    for n,a in zip(('outcomes088.csv','seeds088.csv','curves088.csv','transitions088.csv','paired088.csv','cohorts088.csv'),accum):write(n,a)
    print(f'{len(accum[0])} exact fresh replays; {len(accum[1])} trajectories; {len(accum[4])} paired contrasts; {len(accum[1])*ROUNDS*PAIRS} candidate slots per channel verified',flush=True)
