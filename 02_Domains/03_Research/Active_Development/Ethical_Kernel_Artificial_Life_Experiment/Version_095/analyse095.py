import numpy as np,csv
from model095 import *
d=stacked();ALL={}
MET=['survival','poor_survival','min_region_survival','region_survival_sd','private_stock','fund_balance','wealth','gross','capital','travel','conversion_cost','net_production','upkeep','regular_local','regular_visit','aid_visit','dedicated_visit','converted_visit','ideal_visit','extra_local','independent','private','severe_living_rounds','severe_regular_visit','severe_aid','severe_independent','starts','returns','denials','unavailable_slot_rounds','unused_aid_places','all_extra_used','extra_util_pct','failed_visits','home0_survival','home1_survival','home2_survival','home3_survival']
def writer(path,head):
    f=open(path,'w',newline='');w=csv.writer(f);w.writerow(head);return f,w
def analyse():
    f,o=writer('seeds095.csv',['D','P','mode','L','C','F','seed','split']+MET)
    g,c=writer('curves095.csv',['D','P','mode','L','C','F','round','split','survival','stock','fund','regular_visit','aid_visit','extra_local','independent','unavailable_slots','conversion_start'])
    poor=np.argsort(d['initial'],axis=1,kind='stable')[:,:16];draw=d['group_draw'].transpose(1,0,2)
    for D,P in ENVS:
        p=risk(d,D,P).transpose(1,0,2);sev=p[:,:,HOME]==.85
        with np.load(filename(D,P)) as z:aa=z['actions'];ww=z['stocks'].astype(np.int32);rr=z['readiness'].astype(np.int32)
        for j,cell in enumerate(CELLS):
            m,L,C,F=cell;perm,ded,flex,ind,ideal=components(cell);B=flex-F;A=sum(components(cell))
            a=aa[:,j];w=ww[:,j];r=rr[:,j];state=r[:,:,:,0];live=w[:-1]>0;last=w[-1]>0
            rv=(a>=4)&(a<=7);av=(a>=8)&(a<=11);visit=rv|av;group=(a>=3)&(a<=12);extra=a==12;safe=a==13
            gp=np.take_along_axis(p,np.where(visit,(a.astype(int)-4)%4,HOME),axis=2)
            gross=5*(group&(draw>=gp))+3*(safe&(d['safe_draw'].transpose(1,0,2)>=.1))+(a==1)*d['private_draw'].transpose(1,0,2)
            pre=w[:-1]+gross-visit;upkeep=np.minimum(pre,2*live)
            def cum(x):return x.sum(axis=(0,2))
            def pct(x):return 100*x.mean(axis=1)
            cap=(d['initial']-w[0]).sum(axis=1)-64;fund=r[-1,:,:,2].sum(axis=1);cost=cum(r[:,:,:,6])
            stock=w[-1].sum(axis=1);wealth=stock+fund;net=cum(gross)-cap-cum(visit)-cost
            assert np.array_equal(64-fund,cost) and np.array_equal(d['initial'].sum(axis=1)+net-cum(upkeep),wealth)
            reg=np.array([pct(last[:,HOME==h]) for h in range(4)]).T
            arrivals=np.stack([(a==8+h).sum(axis=2) for h in range(4)],axis=2)
            deduse=cum(np.minimum(arrivals,ded));converted=cum(arrivals)-deduse if flex else np.zeros(len(SEEDS));idealuse=cum(av) if ideal else np.zeros(len(SEEDS))
            assert np.array_equal(deduse+converted+idealuse,cum(av))
            unavail=B*((state==1)|(state==3));unused=(ded+ideal+B*(state==2))-arrivals
            used=cum(av|extra|safe);util=100*used/(T*4*A) if A else np.zeros(len(SEEDS))
            v=np.column_stack([pct(last),pct(np.take_along_axis(last,poor,axis=1)),reg.min(axis=1),reg.std(axis=1),stock,fund,wealth,cum(gross),cap,cum(visit),cost,net,cum(upkeep),cum(a==3),cum(rv),cum(av),deduse,converted,idealuse,cum(extra),cum(safe),cum(a==1),cum(live&sev),cum(rv&sev),cum(av&sev),cum(safe&sev),cum(r[:,:,:,3]),cum(r[:,:,:,4]),cum(r[:,:,:,5]),cum(unavail),cum(unused),used,util,cum(visit&(gross==0)),*reg.T])
            assert v.shape==(len(SEEDS),len(MET))
            key=(D,P,*cell);ALL[key]=v
            for k,seed in enumerate(SEEDS):o.writerow([*key,seed,'discovery' if k<32 else 'holdout',*v[k]])
            for t in range(T):
                for sp,sl in [('discovery',slice(0,32)),('holdout',slice(32,48))]:
                    c.writerow([*key,t+1,sp,100*(w[t+1,sl]>0).mean(),w[t+1,sl].sum(axis=1).mean(),r[t,sl,:,2].sum(axis=1).mean(),*(b[t,sl].sum(axis=1).mean() for b in (rv,av,extra,safe)),unavail[t,sl].sum(axis=1).mean(),r[t,sl,:,3].sum(axis=1).mean()])
    f.close();g.close()
    f,o=writer('summary095.csv',['D','P','mode','L','C','F','split','n']+MET)
    for key,v in ALL.items():
        for sp,sl in [('discovery',slice(0,32)),('holdout',slice(32,48)),('all',slice(None))]:
            x=v[sl];o.writerow([*key,sp,len(x),*x.mean(axis=0)])
    f.close()
def compare():
    f,o=writer('paired095.csv',['contrast','lhs','rhs','split','metric','delta','low95','high95','n'])
    pairs=[]
    for D,P in ENVS:
        key=lambda m,L=0,C=0,F=0:(D,P,m,L,C,F)
        b=key('baseline');ded=key('dedicated4');ideal=key('ideal4');local=key('local4')
        for m in CONTROLS[1:]:pairs.append((m+' vs baseline',key(m),b))
        for m in ('switch4','hybrid2','independent2_switch2'):
            center=key(m,2,1,0)
            for co in (b,ded,ideal,local):pairs.append((m+' primary vs '+co[2],center,co))
            for L in (0,6):pairs.append(('latency '+str(L)+' vs2',key(m,L,1,0),center))
            for C in (0,3):pairs.append(('cost '+str(C)+' vs1',key(m,2,C,0),center))
            if m!='independent2_switch2':pairs.append(('protected floor vs none',key(m,2,1,2 if m=='switch4' else 1),center))
        for m in ('hybrid2','independent2_switch2'):pairs.append((m+' vs switch4',key(m,2,1),key('switch4',2,1)))
        pairs.append(('hybrid vs independent mix',key('hybrid2',2,1),key('independent2_switch2',2,1)))
    for D,P in ENVS:
        if (D,P)==(16,.5):continue
        for m in CONTROLS+('switch4','hybrid2','independent2_switch2'):
            l,c=(0,0) if m in CONTROLS else (2,1)
            pairs.append(('environment vs primary',(D,P,m,l,c,0),(16,.5,m,l,c,0)))
    rng=np.random.default_rng(950001);count=0
    for name,x,y in pairs:
        delta=ALL[x]-ALL[y]
        for sp,sl in [('discovery',slice(0,32)),('holdout',slice(32,48))]:
            v=delta[sl];ix=rng.integers(0,len(v),(2000,len(v)));sample=v[ix].mean(axis=1);lo,hi=np.percentile(sample,[2.5,97.5],axis=0)
            for k,metric in enumerate(MET):o.writerow([name,'/'.join(map(str,x)),'/'.join(map(str,y)),sp,metric,v[:,k].mean(),lo[k],hi[k],len(v)]);count+=1
    f.close();print('paired bootstrap intervals',count,flush=True)
if __name__=='__main__':
    analyse();compare();print('seed-worlds',sum(map(len,ALL.values())),'contexts',len(ALL),flush=True)
