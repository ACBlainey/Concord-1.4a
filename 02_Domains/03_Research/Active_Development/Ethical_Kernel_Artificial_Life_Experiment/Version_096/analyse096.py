import csv,numpy as np
from model096 import *
from validate096 import reconstruct
d=stacked();ALL={}
MET=['survival','poor_survival','min_region_survival','region_survival_sd','wealth','gross','travel_cost','net_production','upkeep','local','private','visits','eligible_boundary','denied_pretrip','duplicate_claimants','conflicting_places','duplicate_losers','inactive_attempts','inactive_winners','active_failed','success','active_winners','actual_available','reported_available','false_positive','false_negative','actual_unused','reported_unused','actual_use_pct','borrowed_consent_visits','owner_label_visits','borrowed_success','worst_region_wealth','home0_survival','home1_survival','home2_survival','home3_survival']
def writer(path,head):
    f=open(path,'w',newline='');w=csv.writer(f);w.writerow(head);return f,w
def analyse():
    f,o=writer('seeds096.csv',['D','B','mode','L','E','J','seed','split']+MET)
    g,c=writer('curves096.csv',['D','B','mode','L','E','J','round','split','survival','wealth','local','visits','duplicate_losers','inactive_winners','success','actual_available','false_positive','false_negative','denied'])
    poor=np.argsort(d['initial'],axis=1,kind='stable')[:,:16];draw=d['draw'].transpose(1,0,2)
    alone=d['alone'].transpose(1,0,2);willing=d['travel'].transpose(1,0,2)
    for D,B in ENVS:
        p,actual=conditions(d,D,B);p=p.transpose(1,0,2);actual=actual.transpose(1,0,2)
        activebits=(actual[:,:,:,None]&BITS)!=0
        with np.load(filename(D,B)) as z:aa=z['actions'];ww=z['stocks'].astype(np.int32)
        for j,(mode,L,E,J) in enumerate(CELLS):
            a=aa[:,j];w=ww[:,j];live=w[:-1]>0;last=w[-1]>0;rec=reconstruct(a,d,p,actual,L,E,J)
            v,e,sl,side,counts,dup,wins,active,report,shown,gain=[rec[k] for k in ('visitor','edge','slot','side','counts','dup','wins','active','report','shown','gain')]
            cost=J*v;pre=w[:-1]+gain-cost;upkeep=np.minimum(pre,2*live)
            def cum(x):return x.sum(axis=tuple([0]+list(range(2,x.ndim))))
            def pct(x):return 100*x.mean(axis=1)
            stock=w[-1].sum(axis=1);gross=cum(gain);travel=cum(cost);net=gross-travel
            assert np.array_equal(d['initial'].sum(axis=1)+net-cum(upkeep),stock)
            region=np.array([pct(last[:,HOME==h]) for h in range(4)]).T
            regionalwealth=np.array([w[-1][:,HOME==h].sum(axis=1) for h in range(4)]).T
            eligible=live&(a!=2)&~alone&willing&(w[:-1]>J)
            if mode=='none':eligible=np.zeros_like(eligible)
            denied=eligible&~v;loser=dup&~wins;inactive=v&~active;inactivewinner=wins&~active;failed=wins&active&(draw<.1);success=wins&active&(draw>=.1);activewins=wins&active
            assert np.array_equal(v,loser|inactivewinner|failed|success) and not np.any((loser.astype(int)+inactivewinner+failed+success)>1)
            slotclaims=counts.sum(axis=-1)>0;conflicts=counts.sum(axis=-1)>1;reportbits=(report[:,:,:,None]&BITS)!=0
            fp=reportbits&~activebits;fn=activebits&~reportbits;unused=activebits&~slotclaims;report_unused=reportbits&~slotclaims
            avail=cum(activebits);assert np.array_equal(avail-cum(unused),cum(activewins))
            owned=((sl<4)&(side==0))|((sl>=4)&(side==1))
            borrowed=v&~owned if mode.startswith('consent') else np.zeros_like(v)
            ownlabel=v&owned
            data=np.column_stack([pct(last),pct(np.take_along_axis(last,poor,axis=1)),region.min(axis=1),region.std(axis=1),stock,gross,travel,net,cum(upkeep),cum(a==2),cum(a==1),cum(v),cum(eligible),cum(denied),cum(dup),cum(conflicts),cum(loser),cum(inactive),cum(inactivewinner),cum(failed),cum(success),cum(activewins),avail,cum(reportbits),cum(fp),cum(fn),cum(unused),cum(report_unused),100*cum(activewins)/avail,cum(borrowed),cum(ownlabel),cum(borrowed&success),regionalwealth.min(axis=1),*region.T])
            assert data.shape==(len(SEEDS),len(MET))
            key=(D,B,mode,L,E,J);ALL[key]=data
            for k,seed in enumerate(SEEDS):o.writerow([*key,seed,'discovery' if k<32 else 'holdout',*data[k]])
            for t in range(T):
                for sp,ss in [('discovery',slice(0,32)),('holdout',slice(32,48))]:
                    c.writerow([*key,t+1,sp,100*(w[t+1,ss]>0).mean(),w[t+1,ss].sum(axis=1).mean(),*(b[t,ss].reshape(len(range(*ss.indices(len(SEEDS)))), -1).sum(axis=1).mean() for b in (a==2,v,loser,inactivewinner,success,activebits,fp,fn,denied))])
    f.close();g.close()
    f,o=writer('summary096.csv',['D','B','mode','L','E','J','split','n']+MET)
    for key,v in ALL.items():
        for sp,ss in [('discovery',slice(0,32)),('holdout',slice(32,48)),('all',slice(None))]:
            x=v[ss];o.writerow([*key,sp,len(x),*x.mean(axis=0)])
    f.close()
def compare():
    f,o=writer('paired096.csv',['contrast','lhs','rhs','split','metric','delta','low95','high95','n'])
    pairs=[]
    for D,B in ENVS:
        key=lambda mode,L=0,E=0.,J=1:(D,B,mode,L,E,J)
        base=key('none',0,0.,0)
        for m in MODES:pairs.append((m+' vs none',key(m),base))
        for m in ('separation','consent25','consent50','consent100','pooled'):
            pairs.append((m+' vs overlap',key(m),key('overlap')))
        for m in ('consent25','consent50','consent100','pooled'):
            pairs.append((m+' vs separation',key(m),key('separation')))
        pairs.append(('consent100 vs pooled',key('consent100'),key('pooled')))
        for m in MODES:
            for L,E in PROFILES[1:]:pairs.append(('info degradation',key(m,L,E),key(m)))
            pairs.append(('travel cost2 vs1',key(m,0,0.,2),key(m)))
        for m in ('separation','consent100','pooled'):
            pairs.append(('cost2 vs overlap cost1',key(m,0,0.,2),key('overlap')))
    for D,B in ENVS:
        if (D,B)==(16,'scarce'):continue
        for m in ('none',)+MODES:
            J=0 if m=='none' else 1
            pairs.append(('environment vs primary',(D,B,m,0,0.,J),(16,'scarce',m,0,0.,J)))
    rng=np.random.default_rng(960001);n=0
    for name,x,y in pairs:
        delta=ALL[x]-ALL[y]
        for sp,ss in [('discovery',slice(0,32)),('holdout',slice(32,48))]:
            v=delta[ss];ix=rng.integers(0,len(v),(2000,len(v)));sample=v[ix].mean(axis=1);lo,hi=np.percentile(sample,[2.5,97.5],axis=0)
            for i,metric in enumerate(MET):o.writerow([name,'/'.join(map(str,x)),'/'.join(map(str,y)),sp,metric,v[:,i].mean(),lo[i],hi[i],len(v)]);n+=1
    f.close();print('paired bootstrap intervals',n,flush=True)
if __name__=='__main__':
    analyse();compare();print('seed-worlds',sum(map(len,ALL.values())),'contexts',len(ALL),flush=True)
