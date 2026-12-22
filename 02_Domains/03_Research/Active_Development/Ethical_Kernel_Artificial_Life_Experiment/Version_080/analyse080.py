"""Independent decision and outcome checks, fixed paired dial comparisons."""
import csv,json,math
from model080 import *
B=2000
rng=np.random.default_rng(1080)
draw=rng.integers(0,len(SEEDS),size=(B,len(SEEDS)))
def write(name,rows):
    with open(ROOT/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def wilson(k,n):
    if not n:return (float('nan'),float('nan'))
    p=k/n;z=1.95996398454;d=1+z*z/n
    c=(p+z*z/(2*n))/d;h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return (max(0,c-h),min(1,c+h))
def first_event(mask):
    exists=mask.any(1)
    return np.where(exists,mask.argmax(1),-1)
def condmean(v):return float(v[v>=0].mean()) if np.any(v>=0) else float('nan')
out=[];individual=[];contrasts=[];curves=[];segments=[];thresholds=[];replays=0;mask_count=0
envs=[environment(s) for s in SEEDS]
high=np.stack([e[3] for e in envs]).astype(bool)
risk=np.stack([e[10] for e in envs])<.5
pu=np.stack([e[12] for e in envs])
initial=np.array([e[0].sum() for e in envs])
pair_orig=np.stack([e[2][:,:,1] for e in envs])
for regime in REGIMES080:
    change,end=WINDOWS[regime]
    for paid in (0,1):
        with np.load(ROOT/f'raw_{regime}_{paid}.npz',allow_pickle=False) as z:
            md=json.loads(str(z['metadata']));assert md['policies']==list(POLICIES080) and md['seed_ids']==list(SEEDS)
            arrays=[z[n] for n in NAMES]
        metrics={};summary=[]
        for j,policy in enumerate(POLICIES080):
            r,x,justice,h,coord,assign,g,mask,status,rec,control=[a[j].astype(np.int64) for a in arrays]
            pre=run(SEEDS[0],regime,paid,policy)
            for name,a,idx in zip(NAMES,arrays,KEEP):np.testing.assert_array_equal(a[j,0],pre[idx])
            replays+=1
            def f(name):return r[:,:,FIELDS.index(name)]
            def hfield(name):return h[:,:,HFIELDS.index(name)]
            def c(name):return coord[:,:,CFIELDS.index(name)]
            def gf(name):return g[:,:,GFIELDS.index(name)]
            def rf(name):return rec[:,:,RFIELDS.index(name)]
            def xf(name):return x[:,:,XFIELDS.index(name)]
            def jf(name):return justice[:,:,JFIELDS.index(name)]
            S=lambda a:a.sum(1)
            alive=f('alive');total=f('personal')+f('fund')+f('estate')+jf('escrow')
            net=f('harvest')-f('travel')-hfield('safety_cost')-c('coord_cost')
            overhead=f('audit_cost')+jf('security_cost')+jf('case_cost')+jf('aid_admin')+jf('facility')
            np.testing.assert_array_equal(total,np.column_stack((initial,total[:,:-1]))+net-f('maintenance')-overhead)
            np.testing.assert_array_equal(f('fund'),np.column_stack((np.full(len(SEEDS),4*N),f('fund')[:,:-1]))-jf('aid_admin')-xf('pool_paid')+f('fund_contribution')-c('coord_cost'))
            np.testing.assert_array_equal(alive,np.column_stack((np.full(len(SEEDS),N),alive[:,:-1]))-f('trip_deaths')-f('maintenance_deaths'))
            assert np.all(f('fund')>=0) and not hfield('overridden').any()
            assert not np.any((status>0)&(mask==0))
            np.testing.assert_array_equal((status>0).sum(2),f('accepted'))
            np.testing.assert_array_equal((status==2).sum(2),f('productive'))
            np.testing.assert_array_equal(((assign!=pair_orig)&(status>0)).sum(2),c('moved_executed'))
            np.testing.assert_array_equal(c('coord_cost'),paid*(c('groups_funded')+2*gf('planned_moved')))
            np.testing.assert_array_equal(np.sort(assign,axis=2),np.sort(pair_orig,axis=2))
            # Independent reconstruction of sampling mask using ONLY prior executed status.
            n=np.zeros((len(SEEDS),ROUNDS),dtype=np.int64);s=n.copy();age=n.copy()
            for k in range(len(SEEDS)):
                history=[];last=-1
                for t in range(ROUNDS):
                    n[k,t]=len(history);s[k,t]=sum(history);age[k,t]=t-last
                    observed=status[k,t];vals=observed[observed>0]
                    if len(vals):history=(history+(vals==2).astype(int).tolist())[-40:];last=t
            np.testing.assert_array_equal(n,gf('history_n'));np.testing.assert_array_equal(s,gf('history_success'));np.testing.assert_array_equal(age,gf('history_age'))
            den=n+4;lo=48*(s+2)-(32+3*paid)*den;hi=lo-den
            margin=np.where(risk,hi[:,:,None],lo[:,:,None])
            # Independently reconstruct phase, streak, observed trigger timing from realized statuses.
            actual=high&(n[:,:,None]>=8)&(margin<=0)&(status>0)
            adaptive=policy.startswith('adaptive')
            if adaptive:base,burst,threshold=map(int,policy.split('_')[1:])
            else:base=float(policy[5:]);burst=base;threshold=0
            verify=np.zeros_like(control)
            for k in range(len(SEEDS)):
                phase=0;remaining=0;hits=0;last=-1
                for t in range(ROUNDS):
                    if hits and t-last>8:hits=0;last=-1
                    q=burst if phase==1 else base
                    verify[k,t,:7]=[phase,round(q*100),hits,t-last,remaining if phase==1 else 0,remaining if phase==2 else 0,int(phase==1 and remaining==4)]
                    fired=False
                    if adaptive and phase==0:
                        for value in status[k,t][actual[k,t]]:
                            if value==1:hits=0;last=-1
                            else:
                                hits+=1;last=t
                                if hits>=threshold:
                                    fired=True;hits=0;last=-1;break
                    verify[k,t,7:]=[int(fired),hits]
                    if fired:phase=1;remaining=4
                    elif phase:
                        remaining-=1
                        if remaining==0:
                            if phase==1:phase=2;remaining=4
                            else:phase=0
            np.testing.assert_array_equal(verify,control)
            allowed=high&((n[:,:,None]<8)|(margin>0)|(pu<verify[:,:,1,None]/10000))
            np.testing.assert_array_equal(mask,allowed)
            np.testing.assert_array_equal(np.rint(100*lo/den),gf('low_margin100'))
            np.testing.assert_array_equal(np.rint(100*hi/den),gf('guarded_margin100'))
            np.testing.assert_array_equal((n<8)|(lo>0),gf('open_low').astype(bool))
            exploratory=high&(n[:,:,None]>=8)&(margin<=0)&(status>0)
            np.testing.assert_array_equal(exploratory.sum(2),rf('trips'))
            np.testing.assert_array_equal((exploratory&(status==2)).sum(2),rf('productive'))
            np.testing.assert_array_equal(48*rf('productive'),rf('harvest'))
            np.testing.assert_array_equal((exploratory&risk).sum(2),rf('safety'))
            assert np.all(rf('travel')>=16*rf('trips')+16*rf('productive')) and np.all(rf('travel')<=32*rf('trips'))
            for a,b in [('travel','travel'),('harvest','harvest'),('trip_deaths','trip_deaths')]:assert np.all(rf(a)<=f(b))
            assert np.all(rf('harm')<=hfield('harm'))
            assert np.all(rf('trip_deaths')<=rf('trips')-rf('productive'))
            mask_count+=status.size
            rcost=rf('travel')+rf('safety');rnet=rf('harvest')-rcost
            met=dict(survival=100*alive[:,-1]/N,wealth=total[:,-1]/N,harvest=S(f('harvest')),net=S(net),travel=S(f('travel')),coord_cost=S(c('coord_cost')),harm=S(hfield('harm')),trip_deaths=S(f('trip_deaths')),aid=S(xf('pool_paid')),recon_trips=S(rf('trips')),recon_productive=S(rf('productive')),recon_cost=S(rcost),recon_net=S(rnet),recon_harm=S(rf('harm')),recon_trip_deaths=S(rf('trip_deaths')),age_final=age[:,-1],observations=S(f('accepted')),survival_pre=100*alive[:,change-1]/N,wealth_pre=total[:,change-1]/N,recon_pre_cost=rcost[:,:change].sum(1),recon_pre_net=rnet[:,:change].sum(1),recon_pre_trips=rf('trips')[:,:change].sum(1))
            phase=control[:,:,0];trig=control[:,:,7];starts=control[:,:,6]
            low_period=np.array([t<change or t>=end for t in range(ROUNDS)])
            informative=np.zeros(len(SEEDS));successful=np.zeros(len(SEEDS))
            for k in range(len(SEEDS)):
                for t in np.flatnonzero(starts[k]):
                    informative[k]+=int(rf('trips')[k,t:t+4].sum()>0)
                    successful[k]+=int(rf('productive')[k,t:t+4].sum()>0)
            met.update(triggers=S(trig),burst_starts=S(starts),burst_info=informative,burst_success=successful,burst_rounds=(phase==1).sum(1),cool_rounds=(phase==2).sum(1),low_phase_triggers=trig[:,low_period].sum(1),restore_phase_triggers=trig[:,~low_period].sum(1),burst_cost=(rcost*(phase==1)).sum(1),burst_net=(rnet*(phase==1)).sum(1),burst_trips=(rf('trips')*(phase==1)).sum(1),burst_productive=(rf('productive')*(phase==1)).sum(1),avg_rate=control[:,:,1].mean(1)/100)
            prior_screen=((n[:,:change]>=8)&(lo[:,:change]<=0)).any(1)
            met['previously_screened']=prior_screen
            # -1 is explicitly censored; latency 0 = first round of new environment.
            detected=opened=np.full(len(SEEDS),-1)
            if change<ROUNDS:
                detected=first_event(f('productive')[:,change:end]>0)
                opened=first_event((n[:,change:end]>=8)&(lo[:,change:end]>0))
                closed_at_change=(n[:,change]>=8)&(lo[:,change]<=0)
                met.update(detected=(detected>=0)*100,detected8=((detected>=0)&(detected<8))*100,positive_forecast=(opened>=0)*100,positive8=((opened>=0)&(opened<8))*100,closed_at_change=closed_at_change,recon_post_cost=rcost[:,change:].sum(1),recon_post_net=rnet[:,change:].sum(1))
            if regime=='pulse':
                assert end==24 and np.all(detected<8) and np.all(opened<8)
                met.update(survival_at_pulse_end=100*alive[:,end-1]/N,wealth_at_pulse_end=total[:,end-1]/N,post_pulse_positive_rounds=((n[:,end:]>=8)&(lo[:,end:]>0)).sum(1),post_pulse_net=net[:,end:].sum(1),pulse_net=net[:,change:end].sum(1))
            d=dict(regime=regime,paid=paid,policy=policy,background=base,burst=burst,trigger=threshold)
            m={**d,**{k:float(a.mean()) for k,a in met.items()}}
            if change<ROUNDS:
                for label,vals,denom in [('detection',detected,np.ones(len(SEEDS),bool)),('trigger_prior',opened,prior_screen),('trigger_closed',opened,closed_at_change)]:
                    a=vals[denom];nbase=len(a);count=int((a>=0).sum());within=int(((a>=0)&(a<8)).sum());low,high_ci=wilson(count,nbase)
                    m.update({label+'_n':nbase,label+'_count':count,label+'_pct':100*count/nbase if nbase else float('nan'),label+'_8pct':100*within/nbase if nbase else float('nan'),label+'_ci_lo':100*low,label+'_ci_hi':100*high_ci,label+'_latency':condmean(a)})
            # Fill missing recovery columns when writing persistent records.
            out.append(m);summary.append(m);metrics[policy]=met
            for k,seed in enumerate(SEEDS):
                individual.append(dict(**d,seed=seed,**{name:float(v[k]) for name,v in met.items()},detect_latency=int(detected[k]),trigger_latency=int(opened[k])))
            for t in range(ROUNDS):
                curves.append(dict(**d,round=t+1,survival=100*alive[:,t].mean()/N,wealth=total[:,t].mean()/N,net=net[:,t].mean(),recon_cost=rcost[:,t].mean(),recon_net=rnet[:,t].mean(),recon_trips=rf('trips')[:,t].mean(),productive=f('productive')[:,t].mean(),age=age[:,t].mean(),margin=(100*lo[:,t]/den[:,t]).mean()/100,positive_forecast=100*((n[:,t]>=8)&(lo[:,t]>0)).mean(),burst_pct=100*(phase[:,t]==1).mean(),triggers=trig[:,t].mean(),avg_rate=control[:,t,1].mean()/100))
            for start,stop in ((0,16),(16,32),(32,48)):
                segments.append(dict(**d,start=start+1,end=stop,survival=100*alive[:,stop-1].mean()/N,wealth=total[:,stop-1].mean()/N,harvest=f('harvest')[:,start:stop].sum(1).mean(),net=net[:,start:stop].sum(1).mean(),recon_trips=rf('trips')[:,start:stop].sum(1).mean(),recon_cost=rcost[:,start:stop].sum(1).mean(),recon_net=rnet[:,start:stop].sum(1).mean(),harm=hfield('harm')[:,start:stop].sum(1).mean()))
        comparisons=set(zip([f'probe{r}' for r in FIXED[1:]],[f'probe{r}' for r in FIXED[:-1]]))
        for policy in ADAPT:
            a,b,h=map(int,policy.split('_')[1:])
            for ref in set((f'probe{a}',f'probe{b}','probe5','probe7.5','probe10','probe15','probe30','probe100','probe0')):comparisons.add((policy,ref))
            for ref in ADAPT:
                other=tuple(map(int,ref.split('_')[1:]))
                if sum(x!=y for x,y in zip((a,b,h),other))==1 and policy>ref:comparisons.add((policy,ref))
        for policy,ref in sorted(comparisons):
            for name in ('survival','wealth','net','recon_cost','recon_net','recon_trips','harm','trip_deaths','detected','detected8','positive_forecast','positive8','triggers','burst_cost','post_pulse_positive_rounds'):
                if name not in metrics[policy]:continue
                delta=metrics[policy][name].astype(float)-metrics[ref][name].astype(float);ci=np.quantile(delta[draw].mean(1),[.025,.975])
                contrasts.append(dict(regime=regime,paid=paid,policy=policy,reference=ref,metric=name,difference=delta.mean(),lo=ci[0],hi=ci[1]))
        # Descriptive survival/cost Pareto front: no claim of significance.
        for r in summary:
            r['pareto_survival_cost']=not any(o['survival']>=r['survival'] and o['recon_cost']<=r['recon_cost'] and (o['survival']>r['survival'] or o['recon_cost']<r['recon_cost']) for o in summary)
        thresholds.append(dict(regime=regime,paid=paid,max_survival=max(summary,key=lambda v:v['survival'])['policy'],max_wealth=max(summary,key=lambda v:v['wealth'])['policy'],max_net=max(summary,key=lambda v:v['net'])['policy'],pareto=';'.join(r['policy'] for r in summary if r['pareto_survival_cost'])))
        print(regime,paid,'checked and analysed',flush=True)
def write_union(name,rows):
    keys=list(dict.fromkeys(k for r in rows for k in r))
    with open(ROOT/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)
for name,rows in [('outcomes080.csv',out),('seeds080.csv',individual),('paired080.csv',contrasts),('curves080.csv',curves),('segments080.csv',segments),('frontiers080.csv',thresholds)]:write_union(name,rows)
print(f'{replays} exact fresh replays; {mask_count} potential slot masks independently verified; {len(individual)} trajectories; {len(contrasts)} matched contrasts',flush=True)
