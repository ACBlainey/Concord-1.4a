import csv,numpy as np
from model094 import *
d=stacked()
MET=['survival','poor_survival','min_region_survival','region_survival_sd','wealth','regional_wealth_sd','gross','prepaid_cost','travel_cost','net_production','upkeep','regular_resident','regular_visit','reserve_visit','extra_resident','private','extra_used','extra_idle','extra_util_pct','visitor_share_of_extra_pct','severe_person_rounds','severe_regular_visit','severe_reserve_visit','activated_severe_person_rounds','failed_visit','severe_region_rounds','all_severe_rounds','home0_survival','home1_survival','home2_survival','home3_survival']
ALL={}
def writer(path,head):
    f=open(path,'w',newline='');w=csv.writer(f);w.writerow(head);return f,w
def analyse():
    f,out=writer('seeds094.csv',['D','P','policy','A','K','L','seed','split']+MET)
    g,curves=writer('curves094.csv',['D','P','policy','A','K','L','round','split','survival','holdings','regular_local','regular_visit','reserve_visit','extra_resident','private','severe_regions','extra_idle'])
    poor=np.argsort(d['initial'],axis=1,kind='stable')[:,:16]
    draws=d['group_draw'].transpose(1,0,2);private=d['private_draw'].transpose(1,0,2)
    for D in DURS:
        for P in CORRS:
            p,age=risk(d,D,P);p=p.transpose(1,0,2);age=age.transpose(1,0,2)
            severe=p==.85
            with np.load(filename(D,P)) as z:aa=z['actions'];ww=z['stocks'].astype(np.int32)
            for j,(m,A,K,L) in enumerate(CELLS):
                a=aa[:,j];w=ww[:,j];live=w[:-1]>0;last=w[-1]>0
                rv=(a>=4)&(a<=7);av=(a>=8)&(a<=11);visit=rv|av;local=a==3;extra=a==12
                target=np.where(visit,(a.astype(int)-4)%4,HOME);gp=np.take_along_axis(p,target,axis=2)
                group=a>=3;gross=5*(group&(draws>=gp))+(a==1)*private
                pre=w[:-1]+gross-visit;upkeep=np.minimum(2*live,pre)
                def cum(b):return b.sum(axis=(0,2))
                def pct(b):return 100*b.mean(axis=1)
                cost=(d['initial']-w[0]).sum(axis=1);wealth=w[-1].sum(axis=1);net=cum(gross)-cum(visit)-cost
                assert np.array_equal(d['initial'].sum(axis=1)+net-cum(upkeep),wealth)
                regsurv=np.array([pct(last[:,HOME==h]) for h in range(R)]).T
                regwealth=np.array([w[-1,:,HOME==h].sum(axis=0) for h in range(R)]).T
                assert np.array_equal(regwealth.sum(axis=1),wealth)
                sev=severe[:,:,HOME];activated=(age[:,:,HOME]>L)&sev
                if m not in ('dedicated','dual'):activated=np.zeros_like(sev)
                used=cum(av|extra);idle=T*4*A-used;util=100*used/(T*4*A) if A else np.zeros(len(SEEDS))
                share=np.divide(cum(av)*100,used,out=np.zeros(len(SEEDS)),where=used>0)
                data=np.column_stack([pct(last),pct(np.take_along_axis(last,poor,axis=1)),regsurv.min(axis=1),regsurv.std(axis=1),wealth,regwealth.std(axis=1),cum(gross),cost,cum(visit),net,cum(upkeep),cum(local),cum(rv),cum(av),cum(extra),cum(a==1),used,idle,util,share,cum(live&sev),cum(rv&sev),cum(av&sev),cum(live&activated),cum(visit&(gross==0)),severe.sum(axis=(0,2)),severe.all(axis=2).sum(axis=0),*regsurv.T])
                assert data.shape==(len(SEEDS),len(MET))
                key=(D,P,m,A,K,L);ALL[key]=data
                for k,seed in enumerate(SEEDS):out.writerow([*key,seed,'discovery' if k<32 else 'holdout',*data[k]])
                for t in range(T):
                    for sp,sl in [('discovery',slice(0,32)),('holdout',slice(32,48))]:
                        curves.writerow([*key,t+1,sp,100*(w[t+1,sl]>0).mean(),w[t+1,sl].sum(axis=1).mean(),*(b[t,sl].sum(axis=1).mean() for b in (local,rv,av,extra,a==1)),severe[t,sl].sum(axis=1).mean(),4*A-(av|extra)[t,sl].sum(axis=1).mean()])
    f.close();g.close()
    f,out=writer('summary094.csv',['D','P','policy','A','K','L','split','n']+MET)
    for key,v in ALL.items():
        for sp,sl in [('discovery',slice(0,32)),('holdout',slice(32,48)),('all',slice(None))]:
            x=v[sl];out.writerow([*key,sp,len(x),*x.mean(axis=0)])
    f.close()
def compare():
    f,out=writer('paired094.csv',['contrast','lhs','rhs','split','metric','delta','low95','high95','n'])
    pairs=[]
    for D in DURS:
        for P in CORRS:
            b=(D,P,'baseline',0,0,0);loc=(D,P,'local',4,3,0);ded=(D,P,'dedicated',4,3,0);dual=(D,P,'dual',4,3,0)
            for name,x,y in [('local vs baseline',loc,b),('dedicated vs baseline',ded,b),('dual vs baseline',dual,b),('dedicated vs local',ded,loc),('dual vs local',dual,loc),('dual vs dedicated',dual,ded)]:
                pairs.append((name,x,y))
            for m in POLICIES:
                for L in (2,6):pairs.append((f'lag {L} vs0',(D,P,m,4,3,L),(D,P,m,4,3,0)))
                for A in (2,8):pairs.append((f'capacity {A} vs4',(D,P,m,A,3,0),(D,P,m,4,3,0)))
                pairs.append(('cost9 vs3',(D,P,m,4,9,0),(D,P,m,4,3,0)))
            pairs.append(('cost9 vs3 local',(D,P,'local',4,9,0),loc))
    for P in CORRS:
        for m,A,K,L in [('baseline',0,0,0),('local',4,3,0),('dedicated',4,3,0),('dual',4,3,0)]:
            pairs.append(('duration16 vs4',(16,P,m,A,K,L),(4,P,m,A,K,L)))
    for D in DURS:
        for P in (0.,1.):
            for m,A,K,L in [('baseline',0,0,0),('local',4,3,0),('dedicated',4,3,0),('dual',4,3,0)]:
                pairs.append(('correlation vs partial',(D,P,m,A,K,L),(D,.5,m,A,K,L)))
    rng=np.random.default_rng(940001);count=0
    for name,x,y in pairs:
        delta=ALL[x]-ALL[y]
        for split,sl in [('discovery',slice(0,32)),('holdout',slice(32,48))]:
            v=delta[sl];ix=rng.integers(0,len(v),(2000,len(v)))
            sample=v[ix].mean(axis=1);lo,hi=np.percentile(sample,[2.5,97.5],axis=0)
            for j,metric in enumerate(MET):
                out.writerow([name,'/'.join(map(str,x)),'/'.join(map(str,y)),split,metric,v[:,j].mean(),lo[j],hi[j],len(v)]);count+=1
    f.close();print('paired bootstrap intervals',count,flush=True)
if __name__=='__main__':
    analyse();compare();print('seed-worlds',sum(len(v) for v in ALL.values()),'contexts',len(ALL),flush=True)
