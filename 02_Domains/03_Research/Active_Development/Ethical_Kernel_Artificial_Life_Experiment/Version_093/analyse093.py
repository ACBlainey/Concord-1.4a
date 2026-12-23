import numpy as np,csv,gzip
from model093 import *
from validate093 import stacked
D=stacked()
metrics=['survival','poorest_survival','min_region_survival','wealth','gross','capital','travel','net_production','upkeep','local','visit','safe','private','severe_person_rounds','severe_visit','severe_safe','severe_private','safe_fill_pct','visitor_quota_fill_pct','unserved_local_eligible','visit_positive_net','visit_zero_output','home0_survival','home1_survival','home2_survival','home3_survival','severe_all_regions_rounds','severe_home_region_rounds','severe_outside_available_rounds']
ALL={}
def csvout(name,head):
    f=open(name,'w',newline='');w=csv.writer(f);w.writerow(head);return f,w
def stats():
    f,out=csvout('seeds093.csv',['env','C','S','Q','seed','split']+metrics)
    h,curves=csvout('curves093.csv',['env','C','S','Q','round','split','survival','holdings','local','visitor','protected','private','severe_regions','unmatched_eligible'])
    for env in ENVS:
        ps=risk(D,env).transpose(1,0,2);sp=ps if ENVS[env][1] else np.full_like(ps,.1)
        severe=(ps==.85)
        for C in (1,2):
            with np.load(f'raw_{env}_c{C}.npz') as r:
                acts=r['actions']; stocks=r['stocks'].astype(np.int32)
            for j,(S,Q) in enumerate(CELLS):
                a=acts[:,j]; w=stocks[:,j];live=w[:-1]>0;last=w[-1]>0;group=a>=3;vis=a>=4
                target=np.where(vis,a.astype(int)-4,HOME);gp=np.take_along_axis(ps,target,axis=2)
                gross=5*(group&(D['draw_group'].transpose(1,0,2)>=gp))+3*((a==2)&(D['draw_safe'].transpose(1,0,2)>=sp[:,:,HOME]))+(a==1)*D['draw_private'].transpose(1,0,2)
                travel=C*vis;cap=(D['initial']-w[0]).sum(axis=1);pre=w[:-1]+gross-travel; upkeep=np.minimum(2*live,pre)
                elig=live&~D['alone'].transpose(1,0,2)&(ps[:,:,HOME]<=TOL[D['tol'].transpose(1,0,2)])&(5*(1-ps[:,:,HOME])>=1.5)
                unserved=elig&(a!=3)
                def cum(x): return x.sum(axis=(0,2))
                def pct(x):return 100*x.mean(axis=1)
                region=np.array([pct(last[:,HOME==h]) for h in range(4)]).T
                poor=np.argsort(D['initial'],axis=1,kind='stable')[:,:16]
                issev=severe[:,:,HOME]
                allsev=severe.all(axis=2).sum(axis=0)
                sevhome=severe.sum(axis=(0,2))
                outside_ok=sum((severe[:,:,h]&((ps[:,:,(h-1)%4]<.85)|(ps[:,:,(h+1)%4]<.85))).sum(axis=0) for h in range(R))
                wealth=w[-1].sum(axis=1); production=cum(gross)-cum(travel)-cap
                assert np.array_equal(D['initial'].sum(axis=1)+production-cum(upkeep),wealth)
                data=np.column_stack([pct(last),pct(np.take_along_axis(last,poor,axis=1)),region.min(axis=1),wealth,cum(gross),cap,cum(travel),production,cum(upkeep),cum(a==3),cum(vis),cum(a==2),cum(a==1),cum(live&issev),cum(vis&issev),cum((a==2)&issev),cum((a==1)&issev),100*cum(a==2)/(S*4*T) if S else np.zeros(72),100*cum(vis)/(Q*4*T) if Q else np.zeros(72),cum(unserved),cum(vis&(gross>travel)),cum(vis&(gross==0)),*region.T,allsev,sevhome,outside_ok])
                assert data.shape==(72,len(metrics))
                ALL[env,C,S,Q]=data
                for k,seed in enumerate(SEEDS):out.writerow([env,C,S,Q,seed,'discovery' if k<48 else 'holdout',*data[k]])
                for t in range(T):
                    for split,sl in [('discovery',slice(0,48)),('holdout',slice(48,72))]:
                        curves.writerow([env,C,S,Q,t+1,split,100*(w[t+1,sl]>0).mean(),w[t+1,sl].sum(axis=1).mean(),*(np.sum(b[t,sl],axis=1).mean() for b in (a==3,vis,a==2,a==1)),severe[t,sl].sum(axis=1).mean(),unserved[t,sl].sum(axis=1).mean()])
    f.close();h.close()
    f,out=csvout('summary093.csv',['env','C','S','Q','split','n']+metrics)
    for key,vals in ALL.items():
        for label,sl in [('discovery',slice(0,48)),('holdout',slice(48,72)),('all',slice(None))]:
            v=vals[sl];out.writerow([*key,label,len(v),*v.mean(axis=0)])
    f.close()
def contrasts():
    f,out=csvout('paired093.csv',['contrast','lhs','rhs','split','metric','delta','low95','high95','n'])
    primary=lambda s,q:('partial',1,s,q)
    pairs=[]
    for env in ENVS:
        for C in (1,2):
            base=(env,C,0,0);safe=(env,C,4,0);visit=(env,C,0,4);both=(env,C,4,4)
            for label,lhs,rhs in [('safe vs baseline',safe,base),('visit vs baseline',visit,base),('combined vs baseline',both,base),('combined vs safe',both,safe),('combined vs visit',both,visit)]:
                pairs.append((label,lhs,rhs,ALL[lhs]-ALL[rhs]))
            pairs.append(('interaction',both,base,ALL[both]-ALL[safe]-ALL[visit]+ALL[base]))
    for env in ('async','sync','shared_fallback'):
        for s,q in ((0,0),(4,0),(0,4),(4,4)):
            lhs=(env,1,s,q);rhs=primary(s,q);pairs.append(('environment vs partial',lhs,rhs,ALL[lhs]-ALL[rhs]))
    for env in ENVS:
        for s,q in ((0,0),(4,0),(0,4),(4,4)):
            lhs=(env,2,s,q);rhs=(env,1,s,q);pairs.append(('travel cost2 vs1',lhs,rhs,ALL[lhs]-ALL[rhs]))
    rng=np.random.default_rng(93123);n=0
    for label,lhs,rhs,v in pairs:
        for split,sl in [('discovery',slice(0,48)),('holdout',slice(48,72))]:
            vals=v[sl];ix=rng.integers(0,len(vals),(2000,len(vals)))
            means=vals[ix].mean(axis=1);lo,hi=np.percentile(means,[2.5,97.5],axis=0)
            for k,m in enumerate(metrics):
                out.writerow([label,'/'.join(map(str,lhs)),'/'.join(map(str,rhs)),split,m,vals[:,k].mean(),lo[k],hi[k],len(vals)]);n+=1
    f.close(); print('paired bootstrap intervals',n)
if __name__=='__main__':
    stats();contrasts()
    print('seed-worlds',sum(len(v) for v in ALL.values()),'contexts',len(ALL))
