"""Independent decision and outcome checks, fixed paired dial comparisons."""
import csv,json,math
from model079 import *
B=2000
rng=np.random.default_rng(1079)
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
for regime,change in CHANGES.items():
    for paid in (0,1):
        with np.load(ROOT/f'raw_{regime}_{paid}.npz',allow_pickle=False) as z:
            md=json.loads(str(z['metadata']));assert md['rates']==list(RATES) and md['seed_ids']==list(SEEDS)
            arrays=[z[n] for n in NAMES]
        metrics={};summary=[]
        for j,rate in enumerate(RATES):
            r,x,justice,h,coord,assign,g,mask,status,rec=[a[j].astype(np.int64) for a in arrays]
            pre=run(SEEDS[0],regime,paid,rate)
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
            allowed=high&((n[:,:,None]<8)|(margin>0)|(pu<rate/100))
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
            prior_screen=((n[:,:change]>=8)&(lo[:,:change]<=0)).any(1)
            met['previously_screened']=prior_screen
            # -1 is explicitly censored; latency 0 = first round of new environment.
            detected=opened=np.full(len(SEEDS),-1)
            if change<ROUNDS:
                detected=first_event(f('productive')[:,change:]>0)
                opened=first_event((n[:,change:]>=8)&(lo[:,change:]>0))
                closed_at_change=(n[:,change]>=8)&(lo[:,change]<=0)
                met.update(detected=(detected>=0)*100,detected8=((detected>=0)&(detected<8))*100,positive_forecast=(opened>=0)*100,positive8=((opened>=0)&(opened<8))*100,closed_at_change=closed_at_change,recon_post_cost=rcost[:,change:].sum(1),recon_post_net=rnet[:,change:].sum(1))
            d=dict(regime=regime,paid=paid,rate=rate)
            m={**d,**{k:float(a.mean()) for k,a in met.items()}}
            if change<ROUNDS:
                for label,vals,denom in [('detection',detected,np.ones(len(SEEDS),bool)),('trigger_prior',opened,prior_screen),('trigger_closed',opened,closed_at_change)]:
                    a=vals[denom];nbase=len(a);count=int((a>=0).sum());within=int(((a>=0)&(a<8)).sum());low,high_ci=wilson(count,nbase)
                    m.update({label+'_n':nbase,label+'_count':count,label+'_pct':100*count/nbase if nbase else float('nan'),label+'_8pct':100*within/nbase if nbase else float('nan'),label+'_ci_lo':100*low,label+'_ci_hi':100*high_ci,label+'_latency':condmean(a)})
            # Fill missing recovery columns when writing persistent records.
            out.append(m);summary.append(m);metrics[rate]=met
            for k,seed in enumerate(SEEDS):
                individual.append(dict(**d,seed=seed,**{name:float(v[k]) for name,v in met.items()},detect_latency=int(detected[k]),trigger_latency=int(opened[k])))
            for t in range(ROUNDS):
                curves.append(dict(**d,round=t+1,survival=100*alive[:,t].mean()/N,wealth=total[:,t].mean()/N,net=net[:,t].mean(),recon_cost=rcost[:,t].mean(),recon_net=rnet[:,t].mean(),recon_trips=rf('trips')[:,t].mean(),productive=f('productive')[:,t].mean(),age=age[:,t].mean(),margin=(100*lo[:,t]/den[:,t]).mean()/100,positive_forecast=100*((n[:,t]>=8)&(lo[:,t]>0)).mean()))
            for start,end in ((0,16),(16,32),(32,48)):
                segments.append(dict(**d,start=start+1,end=end,survival=100*alive[:,end-1].mean()/N,wealth=total[:,end-1].mean()/N,harvest=f('harvest')[:,start:end].sum(1).mean(),net=net[:,start:end].sum(1).mean(),recon_trips=rf('trips')[:,start:end].sum(1).mean(),recon_cost=rcost[:,start:end].sum(1).mean(),recon_net=rnet[:,start:end].sum(1).mean(),harm=hfield('harm')[:,start:end].sum(1).mean()))
        comparisons={(rate,ref) for rate in RATES for ref in (0,15,100) if rate!=ref}|set(zip(RATES[1:],RATES[:-1]))
        for rate,ref in sorted(comparisons):
            for name in ('survival','wealth','net','recon_cost','recon_net','harm','trip_deaths','detected','detected8','positive_forecast','positive8'):
                if name not in metrics[rate]:continue
                delta=metrics[rate][name]-metrics[ref][name];ci=np.quantile(delta[draw].mean(1),[.025,.975])
                contrasts.append(dict(regime=regime,paid=paid,rate=rate,reference=ref,metric=name,difference=delta.mean(),lo=ci[0],hi=ci[1]))
        fresh=[r for r in contrasts if r['regime']==regime and r['paid']==paid]
        t=dict(regime=regime,paid=paid,max_survival_rate=max(summary,key=lambda v:v['survival'])['rate'],max_wealth_rate=max(summary,key=lambda v:v['wealth'])['rate'])
        t['first_supported_survival_gain']=next((q for q in RATES if any(r['metric']=='survival' and r['reference']==0 and r['rate']==q and r['lo']>0 for r in fresh)),None)
        if change<ROUNDS:
            for name in ('detection','trigger_prior','trigger_closed'):
                for threshold in (90,95):
                    t[f'{name}_min{threshold}']=next((r['rate'] for r in summary if r[name+'_pct']>=threshold),None)
        thresholds.append(t)
        print(regime,paid,'checked and analysed',flush=True)
def write_union(name,rows):
    keys=list(dict.fromkeys(k for r in rows for k in r))
    with open(ROOT/name,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=keys);w.writeheader();w.writerows(rows)
for name,rows in [('outcomes079.csv',out),('seeds079.csv',individual),('paired079.csv',contrasts),('curves079.csv',curves),('segments079.csv',segments),('thresholds079.csv',thresholds)]:write_union(name,rows)
print(f'{replays} exact fresh replays; {mask_count} potential slot masks independently verified; {len(individual)} trajectories; {len(contrasts)} matched contrasts',flush=True)
