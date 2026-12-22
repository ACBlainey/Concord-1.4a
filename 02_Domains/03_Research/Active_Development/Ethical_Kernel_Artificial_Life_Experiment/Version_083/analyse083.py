"""Independent verification and paired outcome analysis, V083."""
from model083 import *
import csv
rng=np.random.default_rng(1083)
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
        md=json.loads(str(z['metadata']));assert md['policies']==list(POLICIES083) and md['seed_ids']==list(SEEDS)
        arr=[z[name] for name in NAMES]
    env=[environment(s) for s in SEEDS];sen=[sensor_environment(s) for s in SEEDS]
    real_high=np.stack([e[3] for e in env]).astype(bool);risk=np.stack([e[10] for e in env])<.5
    pu=np.stack([e[12] for e in env]);du=np.stack([e[4] for e in env])
    initial=np.array([e[0].sum() for e in env]);original=np.stack([e[2][:,:,1] for e in env])
    su,tu,eu=[np.stack([e[i] for e in sen]) for i in range(3)]
    drift=np.array([[v for _,v in schedule083(regime,s)] for s in SEEDS])
    windows=np.array(md['windows']);starts,ends=windows.T
    assert all(list(x)==list((32,48) if regime=='relapse' else window082(regime,s)) for s,x in zip(SEEDS,windows))
    tgrid=np.arange(ROUNDS)[None,:];ix=np.arange(len(SEEDS))
    recwindow=(tgrid>=starts[:,None])&(tgrid<ends[:,None]);poor=drift>.0;clear=~poor
    assert np.all(clear|poor)
    results=[];perseed=[];curves=[];segments=[];pairs=[];cohorts=[];allmet={}
    for j,name in enumerate(POLICIES083):
        sensor,memory=name.split(':');cap=int(memory[5:]) if memory.startswith('count') else 80
        half=0 if memory.startswith('count') else int(memory[5:].split('_')[0])
        factors=np.rint(1000*2.**(-np.arange(49)/half)).astype(int) if half else np.full(49,1000)
        reserve=96 if sensor in ('low10','pace48') else 0
        pprobe=15 if sensor=='trip15' else 0
        r,x,jus,h,c,assign,g,mask,status,recon,ctrl,sc,ss,bl,hs,m=[a[j].astype(np.int64) for a in arr]
        fresh=run(SEEDS[0],regime,paid,name)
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
        S=lambda a:a.sum(1)
        alive=f('alive');prealive=np.column_stack((np.full(len(SEEDS),N),alive[:,:-1]))
        total=f('personal')+f('fund')+f('estate')+jf('escrow')+sf('budget_after')
        net=f('harvest')-f('travel')-hf('safety_cost')-cf('coord_cost')-sf('cost')
        overhead=f('audit_cost')+jf('security_cost')+jf('case_cost')+jf('aid_admin')+jf('facility')
        eq(total,np.column_stack((initial,total[:,:-1]))+net-f('maintenance')-overhead)
        eq(f('fund'),np.column_stack((np.full(len(SEEDS),4*N-reserve),f('fund')[:,:-1]))-jf('aid_admin')-xf('pool_paid')+f('fund_contribution')-cf('coord_cost'))
        eq(alive,prealive-f('trip_deaths')-f('maintenance_deaths'));assert not hf('overridden').any()
        eq((status>0).sum(2),f('accepted'));eq((status==2).sum(2),f('productive'))
        assert not np.any((status>0)&(mask==0))
        eq((status==2), (status>0)&(du>=drift[:,:,None]))
        eq(((assign!=original)&(status>0)).sum(2),cf('moved_executed'));eq(np.sort(assign,axis=2),np.sort(original,axis=2))
        eq(cf('coord_cost'),paid*(cf('groups_funded')+2*gf('planned_moved')))
        # Verify sensor from the known selectors and previous-round alive count, without calling sensor implementation.
        rate=100 if sensor=='pace48' else 10 if sensor=='low10' else 0
        request=(su<rate/100)&(prealive[:,:,None]>0);expected=np.zeros_like(ss)
        bcheck=np.zeros_like(bl);scheck=np.zeros_like(sc)
        cumulative=np.zeros(len(SEEDS),int)
        true=(tu>=drift[:,:,None]).astype(int);reported=true^(eu<.2)
        for t in range(ROUNDS):
            before=reserve-cumulative
            available=np.minimum(before, 2*(t+1)-cumulative) if sensor=='pace48' else before
            funded=request[:,t]&(np.cumsum(request[:,t],axis=1)<=available[:,None])
            nf=funded.sum(1);nr=request[:,t].sum(1)
            expected[:,t]=np.where(funded,2+2*true[:,t]+reported[:,t],request[:,t])
            cumulative+=nf;after=reserve-cumulative
            scheck[:,t,0]=before;scheck[:,t,1]=after
            scheck[:,t,2]=nr;scheck[:,t,3]=nf;scheck[:,t,4]=nf
            scheck[:,t,5]=(funded*true[:,t]).sum(1);scheck[:,t,6]=(funded*reported[:,t]).sum(1)
            scheck[:,t,7]=(funded*(true[:,t]==0)*(reported[:,t]==1)).sum(1);scheck[:,t,8]=(funded*(true[:,t]==1)*(reported[:,t]==0)).sum(1)
            scheck[:,t,9]=nf;scheck[:,t,12]=rate*100;scheck[:,t,13]=20;scheck[:,t,14]=1;scheck[:,t,21]=reserve
            if sensor=='pace48':
                bcheck[:,t,0]=before;bcheck[:,t,2]=2*(t+1);bcheck[:,t,4]=after;bcheck[:,t,6]=nr;bcheck[:,t,7]=nf
                bcheck[:,t,10]=(nr-nf)*(after>0);bcheck[:,t,11]=(nr-nf)*(after==0)
                bcheck[:,t,14]=4;bcheck[:,t,16]=-1;bcheck[:,t,18]=-1;bcheck[:,t,19]=gf('history_age')[:,t];bcheck[:,t,20]=100
        eq(expected,ss);eq(bcheck,bl);assert not hs.any()
        assert np.all(sf('budget_after')>=0) and np.all(f('fund')>=0)
        # Independent timestamped evidence reconstruction: use arrays of reports, calibration and times, not Memory.
        mcheck=np.zeros_like(m);agecheck=np.zeros_like(gf('history_age'))
        for k in range(len(SEEDS)):
            ys=[];es=[];ts=[];prev=(1,1);ever=False;last=-1
            for t in range(ROUNDS):
                # Ordered chronological append; compute integer-scaled weights using the protocol.
                yy=np.asarray(ys[-cap:],dtype=np.int64);ee=np.asarray(es[-cap:],dtype=np.int64);ages=t-np.asarray(ts[-cap:],dtype=np.int64)
                q=factors[ages];select=q>0
                yy,ee,ages,q=yy[select],ee[select],ages[select],q[select]
                w=int(np.rint((q*(100-2*ee)).sum()/1000));a=int(np.rint((q*(100*yy-ee)).sum()/1000));mass=q.sum()
                den=w+400;score=np.clip(200+a,0,den);ever=ever or w>=800
                cold=(w<800) and not (memory.endswith('_lock') and ever)
                thresholds=tuple(-2*int(pr) if memory.endswith('_open') else 2*(1-pr) if memory.endswith('_close') else 0 for pr in prev)
                margin=48*score-(32+3*paid)*den
                gates=tuple(int(cold or v>tt*den) for v,tt in zip((margin,margin-den),thresholds))
                mcheck[k,t]=[len(yy),yy.sum(),w,a,score,den,cold,ever,*prev,*thresholds,*gates,mass,int(np.rint(1000*(q*ages).sum()/mass)) if mass else 0,len(ys),w<800 and ever]
                prev=gates;agecheck[k,t]=t-last
                real=status[k,t][status[k,t]>0];samples=ss[k,t][ss[k,t]>=2]
                y=np.r_[real==2,(samples-2)%2].astype(int);e=np.r_[np.zeros(len(real),int),np.full(len(samples),20,int)]
                ys.extend(y.tolist());es.extend(e.tolist());ts.extend([t]*len(y))
                if len(y):last=t
        eq(mcheck,m);eq(agecheck,gf('history_age'));eq(mf('n'),gf('history_n'));eq(mf('reported'),gf('history_success'))
        scheck[:,:,17]=mf('weight');scheck[:,:,18]=mf('score');scheck[:,:,19]=mf('den');eq(scheck,sc)
        low=48*mf('score')-(32+3*paid)*mf('den')
        eq(np.rint(100*low/mf('den')),gf('low_margin100'));eq(np.rint(100*(low-mf('den'))/mf('den')),gf('guarded_margin100'))
        eq(mf('open_low'),gf('open_low'));eq(mf('open_guarded'),gf('open_guarded'))
        openrisk=np.where(risk,mf('open_guarded')[:,:,None],mf('open_low')[:,:,None]).astype(bool)
        expectedmask=real_high&(openrisk|(pu<pprobe/100));eq(expectedmask,mask)
        expectedctrl=np.zeros_like(ctrl);expectedctrl[:,:,1]=pprobe*100;expectedctrl[:,:,3]=np.arange(1,49)
        eq(expectedctrl,ctrl)
        exploratory=(status>0)&~openrisk
        eq(exploratory.sum(2),rf('trips'));eq((exploratory&(status==2)).sum(2),rf('productive'));eq(rf('harvest'),48*rf('productive'))
        eq((exploratory&risk).sum(2),rf('safety'))
        assert np.all(rf('travel')>=16*rf('trips')+16*rf('productive')) and np.all(rf('travel')<=32*rf('trips'))
        # Measures separate estimated probability, gates, information and execution.
        gate=mf('open_low').astype(bool);cold=mf('cold').astype(bool);recold=mf('recold').astype(bool)
        score=mf('score')/mf('den');cost=sf('cost');rcost=rf('travel')+rf('safety')
        met=dict(survival=100*alive[:,-1]/N,wealth=total[:,-1]/N,net=S(net),harvest=S(f('harvest')),travel=S(f('travel')),harm=S(hf('harm')),trip_deaths=S(f('trip_deaths')),aid=S(xf('pool_paid')),sensor_cost=S(cost),sensor_funded=S(sf('funded')),recon_cost=S(rcost),observation_cost=S(rcost+cost),mae=np.abs(score-(1-drift)).mean(1),wrong_open=S(gate&poor),wrong_closed=S(~gate&clear),cold_open_poor=S(cold&poor),recold=S(recold),recold_bypass=S(recold&cold),cold_rounds=S(cold),gate_flips=(gate[:,1:]!=gate[:,:-1]).sum(1),weighted_age=(mf('weighted_age1000')/1000).sum(1)/np.maximum(1,(mf('sample_mass1000')>0).sum(1)),effective_weight=mf('weight').mean(1),sample_mass=mf('sample_mass1000').mean(1)/1000,archive_count=mf('archive_count')[:,-1])
        transitions=[]
        if regime!='persistent':
            detected=first_event(f('productive')>0,recwindow,starts);opened=first_event(gate,recwindow,starts);sensed=first_event(sf('reported_positive')>0,recwindow,starts)
            closed_before=~gate[ix,starts-1]
            met.update(recovery_trip=100*(detected>=0),recovery_open=100*(opened>=0),recovery_report=100*(sensed>=0),recovery_net=S(net*recwindow),recovery_wrong_closed=S(~gate&recwindow),survival_pre=100*alive[ix,starts-1]/N)
            transitions.append(('recovery',opened,closed_before,detected,starts,ends))
        else:detected=opened=sensed=np.full(len(SEEDS),-1)
        if regime in ('pulse','relapse'):
            ds,de=(24,48) if regime=='pulse' else (16,32)
            down=(tgrid>=ds)&(tgrid<de)
            closure=first_event(~gate,down,ds);trip=first_event(f('productive')>0,down,ds)
            met.update(decline_closed=100*(closure>=0),decline_wrong_open=S(gate&down),decline_harm=S(hf('harm')*down),decline_net=S(net*down))
            transitions.append(('decline',closure,gate[:,ds-1],trip,np.full(len(SEEDS),ds),np.full(len(SEEDS),de)))
        tag=dict(regime=regime,paid=paid,policy=name,sensor=sensor,memory=memory)
        summary={**tag,**{key:float(v.mean()) for key,v in met.items()}}
        for label,event,at_risk,trip,start,end in transitions:
            assert np.all(event<end-start) and np.all(trip<end-start)
            for suffix,eligible in [('all',np.ones(len(SEEDS),bool)),('prior_opposite',at_risk)]:
                v=event[eligible];tr=trip[eligible]
                summary.update({f'{label}_{suffix}_n':len(v),f'{label}_{suffix}_event_pct':100*(v>=0).mean() if len(v) else float('nan'),f'{label}_{suffix}_latency':observed_mean(v),f'{label}_{suffix}_trip_pct':100*(tr>=0).mean() if len(tr) else float('nan'),f'{label}_{suffix}_trip_latency':observed_mean(tr)})
            for k in range(len(SEEDS)):segments.append(dict(**tag,seed=SEEDS[k],transition=label,start0=int(start[k]),stop0=int(end[k]),prior_opposite=int(at_risk[k]),gate_latency=int(event[k]),trip_latency=int(trip[k])))
        results.append(summary);allmet[name]=met
        for k,s in enumerate(SEEDS):perseed.append(dict(**tag,seed=s,recovery_start0=int(starts[k]),**{key:float(v[k]) for key,v in met.items()},trip_latency=int(detected[k]),open_latency=int(opened[k]),sensor_latency=int(sensed[k])))
        for t in range(ROUNDS):curves.append(dict(**tag,round=t+1,survival=100*alive[:,t].mean()/N,net=net[:,t].mean(),open_pct=100*gate[:,t].mean(),cold_pct=100*cold[:,t].mean(),recold_pct=100*recold[:,t].mean(),forecast=score[:,t].mean(),truth=(1-drift[:,t]).mean(),sensor_funded=sf('funded')[:,t].mean(),effective_weight=mf('weight')[:,t].mean(),weighted_age=mf('weighted_age1000')[:,t].mean()/1000))
        if regime=='random':
            for label,lo,hi in (('early',8,16),('mid',17,31),('late',32,40)):
                ok=(starts>=lo)&(starts<=hi)
                cohorts.append(dict(**tag,cohort=label,n=int(ok.sum()),**{key:float(v[ok].mean()) for key,v in met.items()}))
    refpairs=set()
    for s in ('low10','pace48'):
        refpairs|={(s+':'+m,s+':count40') for m in MEMORIES if m!='count40'}
        refpairs|={(s+':'+m,s+':'+ref) for m,ref in [('count24','count16'),('count40','count24'),('count80','count40'),('decay4','decay2'),('decay8','decay4'),('decay16','decay8'),('decay4_lock','decay4'),('decay8_lock','decay8'),('decay8_open','decay8'),('decay8_close','decay8')]}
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
        for items in ex.map(analyse,product(REGIMES083,(0,1))):
            for a,b in zip(accum,items):a.extend(b)
    for n,a in zip(('outcomes083.csv','seeds083.csv','curves083.csv','transitions083.csv','paired083.csv','cohorts083.csv'),accum):write(n,a)
    print(f'{len(accum[0])} exact fresh replays; {len(accum[1])} trajectories; {len(accum[4])} paired contrasts; {len(accum[1])*ROUNDS*PAIRS} candidate slots per channel verified',flush=True)
