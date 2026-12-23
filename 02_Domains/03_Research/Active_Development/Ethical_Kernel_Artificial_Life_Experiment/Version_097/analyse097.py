import csv,numpy as np
from model097 import *
from validate097 import reconstruct
D0=stacked();ALL={}
MET=['survival','poor_survival','min_region_survival','region_survival_sd','wealth','gross','travel','registry','mediation_cost','care','net_production','upkeep','local','private','visits','registered_visits','registered_edge_rounds','conflicts','mediated','unresolved','harm_cases','harmed_person_incidents','unique_harmed','med_rest','harm_rest','med_refusal','med_unaffordable','med_capacity_denial','boundary_success','duplicate_losers','low_stock_person_rounds','living_person_rounds','low_pressure_conflicts','home0_survival','home1_survival','home2_survival','home3_survival']
def writer(path,head):
    f=open(path,'w',newline='');w=csv.writer(f);w.writerow(head);return f,w
def analyse():
    f,o=writer('seeds097.csv',['D','B','mode','R','K','M','H','G','seed','split']+MET)
    g,c=writer('curves097.csv',['D','B','mode','R','K','M','H','G','round','split','survival','wealth','visits','conflicts','mediated','harm_cases','rest','low_stock'])
    poor=np.argsort(D0['initial'],axis=1,kind='stable')[:,:16];draw=D0['draw'].transpose(1,0,2)
    for D,B in ENVS:
        p,actual=conditions(D0,D,B);p=p.transpose(1,0,2);actual=actual.transpose(1,0,2)
        with np.load(filename(D,B)) as z:aa=z['actions'];ww=z['stocks'].astype(np.int32);ff=z['effects']
        for j,cell in enumerate(CELLS):
            m,R,K,M,H,G=cell;a=aa[:,j];w=ww[:,j];live=w[:-1]>0;last=w[-1]>0;rec=reconstruct(a,w,D0,p,actual,cell)
            v,e,registered,dup,med,hit,wins,fee,gross,care,pre=[rec[k] for k in ('v','e','registered','dup','med','hit','wins','fee','gross','care','pre')]
            assert np.array_equal(rec['flags'],ff[:,j])
            ti,si,_=np.indices(a.shape);regvis=v&registered[ti,si,e]
            def cum(x):return x.sum(axis=tuple([0]+list(range(2,x.ndim))))
            def pct(x):return 100*x.mean(axis=1)
            upkeep=np.minimum(pre,2*live);stock=w[-1].sum(axis=1);net=cum(gross)-cum(v)-cum(fee)-cum(med)-cum(care)
            assert np.array_equal(D0['initial'].sum(axis=1)+net-cum(upkeep),stock)
            region=np.array([pct(last[:,HOME==h]) for h in range(4)]).T
            duplicate=rec['duplicate'];mediated=rec['mediated'];unresolved=duplicate&~mediated;harm=rec['harm']
            refusal=duplicate&~rec['auth'];unaff=duplicate&rec['auth']&~rec['afford'];no_cap=rec['eligible']&~mediated
            assert np.array_equal(unresolved,refusal|unaff|no_cap)
            success=wins&(draw>=.1);loser=dup&~wins;low=live&(w[:-1]<=3)
            data=np.column_stack([pct(last),pct(np.take_along_axis(last,poor,axis=1)),region.min(axis=1),region.std(axis=1),stock,cum(gross),cum(v),cum(fee),cum(med),cum(care),net,cum(upkeep),cum(a==2),cum(a==1),cum(v),cum(regvis),cum(registered),cum(duplicate),cum(mediated),cum(unresolved),cum(harm),cum(hit),hit.any(axis=0).sum(axis=1),cum(a==35),cum(a==36),cum(refusal),cum(unaff),cum(no_cap),cum(success),cum(loser),cum(low),cum(live),cum(duplicate&(rec['low']>0)),*region.T])
            assert data.shape==(len(SEEDS),len(MET))
            key=(D,B,*cell);ALL[key]=data
            for k,seed in enumerate(SEEDS):o.writerow([*key,seed,'discovery' if k<32 else 'holdout',*data[k]])
            for t in range(T):
                for sp,ss in [('discovery',slice(0,32)),('holdout',slice(32,48))]:
                    c.writerow([*key,t+1,sp,100*(w[t+1,ss]>0).mean(),w[t+1,ss].sum(axis=1).mean(),*(b[t,ss].reshape(len(range(*ss.indices(len(SEEDS)))), -1).sum(axis=1).mean() for b in (v,duplicate,mediated,harm,a>=35,low))])
    f.close();g.close()
    f,o=writer('summary097.csv',['D','B','mode','R','K','M','H','G','split','n']+MET)
    for key,v in ALL.items():
        for sp,ss in [('discovery',slice(0,32)),('holdout',slice(32,48)),('all',slice(None))]:
            x=v[ss];o.writerow([*key,sp,len(x),*x.mean(axis=0)])
    f.close()
def compare():
    f,o=writer('paired097.csv',['contrast','lhs','rhs','split','metric','delta','low95','high95','n'])
    pairs=[]
    for D,B in ENVS:
        key=lambda m,R=0.,K=0,M=0,H=.3,G=0:(D,B,m,R,K,M,H,G)
        base=key('none',H=0.);over=key('overlap')
        for design in DESIGNS:
            x=key(*design)
            if x!=over:pairs.append(('design vs overlap',x,over))
            pairs.append(('design vs none',x,base))
            for h,g in SCEN:
                if (h,g)!=(.3,0):pairs.append(('harm or pressure vs primary',key(*design,H=h,G=g),x))
        for m,R in [('reg25',.25),('reg50',.5),('reg75',.75),('reg100',1.)]:
            pairs.append(('priced vs free registration',key(m,R,1),key(m,R,0)))
        for M in (1,2,8):
            for H,G in SCEN:
                pairs.append(('reactive mediation vs overlap',key(f'med{M}',M=M,H=H,G=G),key('overlap',H=H,G=G)))
        for H,G in SCEN:
            pairs.append(('mixed vs register50 priced',key('mixed50',.5,1,2,H=H,G=G),key('reg50',.5,1,H=H,G=G)))
            pairs.append(('priced full vs overlap',key('reg100',1.,1,H=H,G=G),key('overlap',H=H,G=G)))
            pairs.append(('priced full vs med8',key('reg100',1.,1,H=H,G=G),key('med8',M=8,H=H,G=G)))
    rng=np.random.default_rng(97001);n=0
    for label,x,y in pairs:
        delta=ALL[x]-ALL[y]
        for sp,ss in [('discovery',slice(0,32)),('holdout',slice(32,48))]:
            v=delta[ss];ix=rng.integers(0,len(v),(2000,len(v)));sample=v[ix].mean(axis=1);lo,hi=np.percentile(sample,[2.5,97.5],axis=0)
            for i,metric in enumerate(MET):o.writerow([label,'/'.join(map(str,x)),'/'.join(map(str,y)),sp,metric,v[:,i].mean(),lo[i],hi[i],len(v)]);n+=1
    f.close();print('paired bootstrap intervals',n,flush=True)
if __name__=='__main__':
    analyse();compare();print('seed-worlds',sum(map(len,ALL.values())),'contexts',len(ALL),flush=True)
