"""Independent history, selection, funding, control/forecast checks and matched analysis."""
import csv,math,json
from model082 import *
rng=np.random.default_rng(1082)
draw=rng.integers(0,len(SEEDS),(2000,len(SEEDS)))
def write(name,rows):
    keys=list(dict.fromkeys(k for r in rows for k in r))
    with open(ROOT/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)
def first(mask):return np.where(mask.any(1),mask.argmax(1),-1)
def mean_event(v):return float(v[v>=0].mean()) if np.any(v>=0) else float('nan')
def wilson(k,n):
    if not n:return float('nan'),float('nan')
    p=k/n;z=1.95996398454;d=1+z*z/n;c=(p+z*z/(2*n))/d;h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return max(0,c-h)*100,min(1,c+h)*100
env=[environment(s) for s in SEEDS];sen=[sensor_environment(s) for s in SEEDS]
high=np.stack([e[3] for e in env]).astype(bool);risk=np.stack([e[10] for e in env])<.5;pu=np.stack([e[12] for e in env])
initial=np.array([e[0].sum() for e in env]);original=np.stack([e[2][:,:,1] for e in env])
su,tu,eu,huu=[np.stack([e[i] for e in sen]) for i in range(4)]
out=[];perseed=[];curves=[];segments=[];paired=[];replay=0;choices=0
for regime in REGIMES082:
    windows=np.array([window082(regime,s) for s in SEEDS]);start,stop=windows.T
    time=np.arange(ROUNDS)[None,:];interval=(time>=start[:,None])&(time<stop[:,None]);before=time<start[:,None];after=time>=stop[:,None];drift=np.where(interval,0.,.4)
    kidx=np.arange(len(SEEDS));has_window=regime!='persistent' 
    for paid in (0,1):
        with np.load(ROOT/f'raw_{regime}_{paid}.npz',allow_pickle=False) as z:
            md=json.loads(str(z['metadata']));assert md['policies']==list(POLICIES082) and md['seed_ids']==list(SEEDS)
            arr=[z[name] for name in NAMES]
        allmet={}
        for j,p in enumerate(POLICIES082):
            r,x,jus,h,c,assign,g,mask,status,recon,ctrl,scout,scstat,ledgers,high_status=[a[j].astype(np.int64) for a in arr]
            a=run(SEEDS[0],regime,paid,p)
            for raw,i in zip(arr,KEEP):np.testing.assert_array_equal(a[i],raw[j,0])
            replay+=1
            f=lambda name:r[:,:,FIELDS.index(name)]
            xf=lambda name:x[:,:,XFIELDS.index(name)]
            jf=lambda name:jus[:,:,JFIELDS.index(name)]
            hf=lambda name:h[:,:,HFIELDS.index(name)]
            cf=lambda name:c[:,:,CFIELDS.index(name)]
            gf=lambda name:g[:,:,GFIELDS.index(name)]
            rf=lambda name:recon[:,:,RFIELDS.index(name)]
            sf=lambda name:scout[:,:,SFIELDS.index(name)]
            S=lambda v:v.sum(1)
            legacy=p in LEGACY
            budget,bg,br,e0,e1,c0,c1,mixed,use,physical=CONFIG081[p] if legacy else (96,30,10,20,5,1,1 if p=='split50_cheap' else 4,True,True,'probe0')
            H=int(p[4:]) if p.startswith('pace') else 48
            C=int(p[5:7])*96//100 if not legacy and p.startswith('split') else 48 if p=='age_split50' else 0
            B=96-C
            if not legacy:bg=100 if p.startswith('pace') else 30;br=10 if C else 0
            alive=f('alive');prealive=np.column_stack((np.full(len(SEEDS),N),alive[:,:-1]))
            total=f('personal')+f('fund')+f('estate')+jf('escrow')+sf('budget_after')
            net=f('harvest')-f('travel')-hf('safety_cost')-cf('coord_cost')-sf('cost')
            overhead=f('audit_cost')+jf('security_cost')+jf('case_cost')+jf('aid_admin')+jf('facility')
            np.testing.assert_array_equal(total,np.column_stack((initial,total[:,:-1]))+net-f('maintenance')-overhead)
            np.testing.assert_array_equal(f('fund'),np.column_stack((np.full(len(SEEDS),4*N-budget),f('fund')[:,:-1]))-jf('aid_admin')-xf('pool_paid')+f('fund_contribution')-cf('coord_cost'))
            np.testing.assert_array_equal(sf('budget_before'),np.column_stack((np.full(len(SEEDS),budget),sf('budget_after')[:,:-1])))
            np.testing.assert_array_equal(sf('budget_after'),sf('budget_before')-sf('cost'))
            assert np.all(sf('budget_after')>=0) and np.all(f('fund')>=0)
            np.testing.assert_array_equal(alive,prealive-f('trip_deaths')-f('maintenance_deaths'))
            assert not hf('overridden').any()
            np.testing.assert_array_equal((status>0).sum(2),f('accepted'));np.testing.assert_array_equal((status==2).sum(2),f('productive'))
            assert not np.any((status>0)&(mask==0))
            np.testing.assert_array_equal(((assign!=original)&(status>0)).sum(2),cf('moved_executed'))
            np.testing.assert_array_equal(np.sort(assign,axis=2),np.sort(original,axis=2))
            np.testing.assert_array_equal(cf('coord_cost'),paid*(cf('groups_funded')+2*gf('planned_moved')))
            # Reconstruct history and independent state transitions, calibration and budget.
            n=np.zeros((len(SEEDS),ROUNDS),np.int64);s=n.copy();age=n.copy();weight=n.copy();score=n.copy();den=n.copy();lo=n.copy();hi=n.copy()
            sensor_verify=np.zeros_like(scout);status_verify=np.zeros_like(scstat);control_verify=np.zeros_like(ctrl);bverify=np.zeros_like(ledgers);hverify=np.zeros_like(high_status)
            for k in range(len(SEEDS)):
                history=[];last=-1;remaining_fund=budget;phase=0;remaining=0
                phyphase=0;phyleft=0;phystreak=0;phylast=-1; spent=[0,0];streak=0;direction=-1;last_conflict=-100
                adapt_trip=physical.startswith('adaptive')
                if adapt_trip:phybase,phyburst,phythreshold=map(int,physical.split('_')[1:])
                else:phybase=float(physical[5:]);phyburst=phybase;phythreshold=0
                for t in range(ROUNDS):
                    n[k,t]=len(history);s[k,t]=sum(y for y,e in history);age[k,t]=t-last
                    w=sum(100-2*e for y,e in history);d=w+400;v=max(0,min(d,200+sum(100*y-e for y,e in history)))
                    weight[k,t]=w;score[k,t]=v;den[k,t]=d;lo[k,t]=48*v-(32+3*paid)*d;hi[k,t]=lo[k,t]-d
                    open_low=w<800 or lo[k,t]>0
                    if phystreak and t-phylast>8:phystreak=0;phylast=-1
                    pq=phyburst if phyphase==1 else phybase
                    control_verify[k,t,:7]=[phyphase,round(pq*100),phystreak,t-phylast,phyleft if phyphase==1 else 0,phyleft if phyphase==2 else 0,int(phyphase==1 and phyleft==4)]
                    fired=False
                    if adapt_trip and phyphase==0 and w>=800:
                        for ix,val in enumerate(status[k,t]):
                            if not val or (hi[k,t] if risk[k,t,ix] else lo[k,t])>0:continue
                            if val==1:phystreak=0;phylast=-1
                            else:
                                phystreak+=1;phylast=t
                                if phystreak>=phythreshold:fired=True;phystreak=0;phylast=-1;break
                    control_verify[k,t,7:]=[int(fired),phystreak]
                    if fired:phyphase=1;phyleft=4
                    elif phyphase:
                        phyleft-=1
                        if phyleft==0:
                            if phyphase==1:phyphase=2;phyleft=4
                            else:phyphase=0
                    # Sensor channel is independent of current trip results.
                    if legacy:
                        q,e,cost=(br,e1,c1) if phase==1 else (bg,e0,c0)
                        row=sensor_verify[k,t]
                        row[0]=remaining_fund;row[11:17]=[phase,round(q*100),e,cost,int(phase==1 and remaining==4),0];row[17:20]=[w,v,d];row[21]=budget
                        samples=[];trip_samples=[(int(val==2),0) for val in status[k,t] if val]
                        if prealive[k,t]>0:
                            for ix in np.flatnonzero(su[k,t]<q/100):
                                row[2]+=1
                                if remaining_fund<cost:status_verify[k,t,ix]=1;continue
                                remaining_fund-=cost;row[3]+=1;row[4]+=cost
                                true=int(tu[k,t,ix]>=drift[k,t]);reported=int(true!=(eu[k,t,ix]<e/100))
                                row[5]+=true;row[6]+=reported;row[7]+=int(not true and reported);row[8]+=int(true and not reported);row[9 if e==20 else 10]+=1
                                status_verify[k,t,ix]=2+2*true+reported
                                if use:samples.append((reported,e))
                                else:row[20]+=1
                                if mixed and phase==0 and bool(reported)!=bool(open_low):row[16]=1
                        row[1]=remaining_fund
                        if row[16]:phase=1;remaining=4
                        elif phase:
                            remaining-=1
                            if remaining==0:
                                if phase==1:phase=2;remaining=4
                                else:phase=0
                    else:
                        samples=[];trip_samples=[(int(val==2),0) for val in status[k,t] if val]
                        age_rule=p.startswith('age')
                        q=(30 if t-last>=5 else 3 if t-last<=2 and w>=800 else 10) if age_rule else 30 if C else 100
                        caps=[B*min(t+1,H)//H,C if p.endswith('_up') else C*(t+1)//48];totals=[B,C]
                        balance=np.array(totals)-spent
                        if phase or t-last_conflict>4:streak=0;direction=-1
                        row=sensor_verify[k,t];bl=bverify[k,t];row[0]=balance.sum();row[11:17]=[phase,q*100,20,1,int(phase==1 and remaining==4),0];row[17:20]=[w,v,d];row[21]=96
                        bl[:4]=[*balance,*caps];bl[14:17]=[c1,streak,direction];bl[19:]=[t-last,q,phase]
                        for grade,sel,error,price,rate in ((0,su,20,1,q),(1,huu,5,c1,10)):
                            if not prealive[k,t] or grade and (not C or phase!=1):continue
                            outstatus=status_verify[k,t] if grade==0 else hverify[k,t]
                            eligible=sel[k,t]<rate/100
                            if grade:eligible &= status_verify[k,t]<2
                            indices=np.flatnonzero(eligible)
                            capacity=max(0,min((totals[grade]-spent[grade])//price,(caps[grade]-spent[grade])//price))
                            funded=indices[:capacity];denied=indices[capacity:]
                            outstatus[denied]=1
                            cost=price*len(funded);spent[grade]+=cost
                            bl[6+2*grade:8+2*grade]=[len(indices),len(funded)]
                            if len(denied):
                                bl[11+2*grade if totals[grade]-spent[grade]<price else 10+2*grade]=len(denied)
                            truth=(tu[k,t,funded]>=drift[k,t]).astype(int);reported=truth^(eu[k,t,funded]<error/100)
                            outstatus[funded]=2+2*truth+reported
                            row[2:9]+=[len(indices),len(funded),cost,truth.sum(),reported.sum(),((truth==0)&(reported==1)).sum(),((truth==1)&(reported==0)).sum()]
                            row[9+grade]+=len(funded)
                            samples.extend((int(y),error) for y in reported)
                            if C and grade==0 and phase==0:
                                for report in reported:
                                    if report==open_low:streak=0;direction=-1
                                    else:
                                        streak=streak+1 if direction==report else 1;direction=report;last_conflict=t
                                        if p!='split50_two' or streak==2:
                                            row[16]=1;streak=0;direction=-1;break
                        bl[4:6]=np.array(totals)-spent;bl[17:19]=[streak,direction];row[1]=96-sum(spent)
                        if row[16]:phase=1;remaining=4
                        elif phase:
                            remaining-=1
                            if remaining==0:
                                if phase==1:phase=2;remaining=4
                                else:phase=0
                    if samples or trip_samples:history=(history+trip_samples+samples)[-40:];last=t
            np.testing.assert_array_equal(sensor_verify,scout);np.testing.assert_array_equal(status_verify,scstat)
            np.testing.assert_array_equal(control_verify,ctrl);np.testing.assert_array_equal(bverify,ledgers);np.testing.assert_array_equal(hverify,high_status)
            np.testing.assert_array_equal(n,gf('history_n'));np.testing.assert_array_equal(s,gf('history_success'));np.testing.assert_array_equal(age,gf('history_age'))
            np.testing.assert_array_equal(np.rint(100*lo/den),gf('low_margin100'));np.testing.assert_array_equal(np.rint(100*hi/den),gf('guarded_margin100'))
            np.testing.assert_array_equal((weight<800)|(lo>0),gf('open_low').astype(bool))
            m=np.where(risk,hi[:,:,None],lo[:,:,None])
            allowed=high&((weight[:,:,None]<800)|(m>0)|(pu<ctrl[:,:,1,None]/10000))
            np.testing.assert_array_equal(allowed,mask)
            explorer=high&(weight[:,:,None]>=800)&(m<=0)&(status>0)
            np.testing.assert_array_equal(explorer.sum(2),rf('trips'));np.testing.assert_array_equal((explorer&(status==2)).sum(2),rf('productive'))
            np.testing.assert_array_equal(rf('harvest'),48*rf('productive'));np.testing.assert_array_equal((explorer&risk).sum(2),rf('safety'))
            assert np.all(rf('travel')>=16*rf('trips')+16*rf('productive')) and np.all(rf('travel')<=32*rf('trips'))
            choices+=status.size
            rcost=rf('travel')+rf('safety');info_cost=sf('cost');phase=sf('phase')
            alive_end=alive[:,-1];forecast=score/den;warm=weight>=800;poor=drift>.0
            met=dict(survival=100*alive_end/N,wealth=total[:,-1]/N,net=S(net),harvest=S(f('harvest')),travel=S(f('travel')),harm=S(hf('harm')),trip_deaths=S(f('trip_deaths')),aid=S(xf('pool_paid')),coord_cost=S(cf('coord_cost')),recon_cost=S(rcost),sensor_cost=S(info_cost),total_observation_cost=S(rcost+info_cost),sensor_funded=S(sf('funded')),sensor_requested=S(sf('requested')),sensor_unfunded=S(sf('requested')-sf('funded')),sensor_true=S(sf('true_positive')),sensor_reported=S(sf('reported_positive')),sensor_false_positive=S(sf('false_positive')),sensor_false_negative=S(sf('false_negative')),sensor_low=S(sf('low_count')),sensor_high=S(sf('high_count')),sensor_triggers=S(sf('triggered')),sensor_bursts=S(sf('burst_starts')),burst_cost=S(info_cost*(phase==1)),low_phase_triggers=S(sf('triggered')*poor),reserve_left=sf('budget_after')[:,-1],age_final=age[:,-1],mae=np.abs(forecast-(1-drift)).mean(1),wrong_open=((lo>0)&warm&poor).sum(1),wrong_closed=((lo<=0)&warm&(~poor)).sum(1),cold_rounds=(~warm).sum(1),survival_pre=100*alive[kidx,start-1]/N,sensor_pre_cost=S(info_cost*before),sensor_pre_funded=S(sf('funded')*before),recon_pre_cost=S(rcost*before))
            exhaustion=first(sf('budget_after')<c0) if bg else np.full(len(SEEDS),-1)
            met['exhausted']=100*(exhaustion>=0)
            # Per-seed windows, censor non-events; no later observations leak into pulse.
            if has_window:
                event=lambda m:np.where((m&interval).any(1),(m&interval).argmax(1)-start,-1)
                detected=event(f('productive')>0);opened=event(warm&(lo>0))
                sensor_detect=event(sf('reported_positive')>0);sensor_true=event(sf('true_positive')>0)
                closed=warm[kidx,start]&(lo[kidx,start]<=0)
                met.update(detected=100*(detected>=0),positive_forecast=100*(opened>=0),sensor_detect=100*(sensor_detect>=0),sensor_true_detect=100*(sensor_true>=0),closed_at_change=closed.astype(int),sensor_cost_window=S(info_cost*interval),sensor_funded_window=S(sf('funded')*interval),available_budget_at_change=sf('budget_before')[kidx,start],exhausted_before=100*((exhaustion>=0)&(exhaustion<start)))
                assert all(np.all(vals<stop-start) for vals in (detected,opened,sensor_detect,sensor_true))
            else:detected=opened=sensor_detect=sensor_true=np.full(len(SEEDS),-1)
            if regime=='pulse':met.update(post_pulse_wrong_open=S(warm&(lo>0)&after),pulse_net=S(net*interval),post_pulse_net=S(net*after))
            if not legacy:
                bf=lambda name:ledgers[:,:,BFIELDS.index(name)]
                met.update(background_spend=B-bf('background_after')[:,-1],confirmation_spend=C-bf('confirmation_after')[:,-1],pace_denials=S(bf('low_pace_denied')+bf('high_pace_denied')),fund_denials=S(bf('low_fund_denied')+bf('high_fund_denied')),background_pre=S(bf('low_funded')*before),confirmation_pre=c1*S(bf('high_funded')*before),background_post=S(bf('low_funded')*interval),confirmation_post=c1*S(bf('high_funded')*interval))
            dct=dict(regime=regime,paid=paid,policy=p,budget=budget,background=bg,burst=br,low_error=e0,high_error=e1,low_price=c0,high_price=c1)
            result={**dct,**{key:float(v.mean()) for key,v in met.items()},'exhaustion_round_when_exhausted':mean_event(exhaustion)+1 if np.any(exhaustion>=0) else float('nan')}
            # Report aggregate mistake fraction separately; no per-run division by zero.
            result['measurement_error_pct']=100*(met['sensor_false_positive'].sum()+met['sensor_false_negative'].sum())/met['sensor_funded'].sum() if met['sensor_funded'].sum() else float('nan')
            if has_window:
                for label,vals,eligible in [('trip_detection',detected,np.ones(len(SEEDS),bool)),('sensor_detection',sensor_detect,np.ones(len(SEEDS),bool)),('sensor_true_detection',sensor_true,np.ones(len(SEEDS),bool)),('trigger_closed',opened,closed)]:
                    values=vals[eligible];count=int((values>=0).sum());nb=len(values);low,hig=wilson(count,nb)
                    result.update({label+'_count':count,label+'_n':nb,label+'_pct':100*count/nb if nb else float('nan'),label+'_lo':low,label+'_hi':hig,label+'_latency':mean_event(values)})
            out.append(result);allmet[p]=met
            for k,seed in enumerate(SEEDS):perseed.append(dict(**dct,seed=seed,recovery_start0=int(start[k]),**{key:float(v[k]) for key,v in met.items()},exhaustion_round0=int(exhaustion[k]),trip_latency=int(detected[k]),sensor_latency=int(sensor_detect[k]),trigger_latency=int(opened[k])))
            for t in range(ROUNDS):curves.append(dict(**dct,round=t+1,survival=100*alive[:,t].mean()/N,wealth=total[:,t].mean()/N,net=net[:,t].mean(),cost=info_cost[:,t].mean(),funded=sf('funded')[:,t].mean(),reserve=sf('budget_after')[:,t].mean(),forecast=forecast[:,t].mean(),open_pct=100*(warm[:,t]&(lo[:,t]>0)).mean(),recon_cost=rcost[:,t].mean(),burst_pct=100*(phase[:,t]==1).mean()))
            for begin,end in ((0,16),(16,32),(32,48)):segments.append(dict(**dct,start=begin+1,end=end,survival=100*alive[:,end-1].mean()/N,wealth=total[:,end-1].mean()/N,net=net[:,begin:end].sum(1).mean(),sensor_cost=info_cost[:,begin:end].sum(1).mean(),sensor_funded=sf('funded')[:,begin:end].sum(1).mean(),recon_cost=rcost[:,begin:end].sum(1).mean(),harm=hf('harm')[:,begin:end].sum(1).mean()))
        pairs={(p,ref) for p in NEW for ref in ('hard','low5','low10','low100','mixed3','reserve96')}
        pairs|={(f'split{ratio}_pace',f'split{ratio}_up') for ratio in (25,50,75)}
        pairs|={(f'split{a}_{mode}',f'split{b}_{mode}') for a,b in ((50,25),(75,50),(75,25)) for mode in ('up','pace')}
        pairs|={(p,'pace48') for p in ('pace24','pace72','age48')}
        pairs|={(p,'split50_pace') for p in ('age_split50','split50_two','split50_cheap')}
        for p,ref in sorted(pairs):
            for key in ('survival','wealth','net','sensor_cost','sensor_funded','total_observation_cost','harm','trip_deaths','aid','mae','wrong_open','wrong_closed','detected','positive_forecast','sensor_detect','exhausted','post_pulse_wrong_open'):
                if key not in allmet[p]:continue
                delta=allmet[p][key].astype(float)-allmet[ref][key].astype(float);ci=np.quantile(delta[draw].mean(1),[.025,.975])
                paired.append(dict(regime=regime,paid=paid,policy=p,reference=ref,metric=key,difference=delta.mean(),lo=ci[0],hi=ci[1]))
        print(regime,paid,'validated',flush=True)
for name,rows in [('outcomes082.csv',out),('seeds082.csv',perseed),('paired082.csv',paired),('curves082.csv',curves),('segments082.csv',segments)]:write(name,rows)
cohorts=[]
for paid in (0,1):
    for p in POLICIES082:
        for label,lo,hi in (('early',8,16),('mid',17,31),('late',32,40)):
            subset=[r for r in perseed if r['regime']=='random' and r['paid']==paid and r['policy']==p and lo<=r['recovery_start0']<=hi]
            cohorts.append(dict(policy=p,paid=paid,cohort=label,n=len(subset),**{key:float(np.mean([r[key] for r in subset])) for key in ('survival','wealth','net','sensor_cost','available_budget_at_change','detected','sensor_detect','mae')}))
write('cohorts082.csv',cohorts)
print(f'{replay} exact fresh replays; {choices} actual trip and {choices} independent sensor candidate slots verified; {len(perseed)} trajectories; {len(paired)} paired contrasts',flush=True)
