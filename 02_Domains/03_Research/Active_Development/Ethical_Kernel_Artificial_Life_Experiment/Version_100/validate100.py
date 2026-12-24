import numpy as np
from model100 import *
import parent099
def verify(dur,b):
    d=stacked();p,actual=conditions(d,dur,b);ns=len(SEEDS);coeff=read();d["forecast_slots"]=np.array([2,4,6] if b=="scarce" else [4,6,8])[d["forecast_slotcat"]]
    p=p.transpose(1,0,2);actual=actual.transpose(1,0,2);priority=d['priority'].transpose(1,0,2)
    consent=d['receive'].transpose(1,0,2);donate=d['donate'].transpose(1,0,2);accept=d['accept'].transpose(1,0,2)
    ti,si,ni=np.indices((T,ns,N));check=0
    with np.load(f'raw_d{dur}_{b}.npz') as z:
        assert np.array_equal(z['cells'],np.array(CELLS)) and np.array_equal(z['seeds'],SEEDS)
        wa=z['stocks'].astype(np.int32);aa=z['actions'];fa=z['effects'];ga=z['transfers'];ca=z['counts'];ma=z['metrics'];ss=z['service'];predlog=z['prediction']
    for j,c in enumerate(CELLS):
        name,mode,R,K,M,A,Q,S,F,B0,L,W,Rsv,Z,acc,tau,C,H,G,P=c;w=wa[:,j];a=aa[:,j];f=fa[:,j];g=ga[:,j];co=ca[:,j]
        assert np.array_equal(w[0],d['initial']);live=w[:-1]>0;assert np.array_equal(a>0,live)
        paid=(g&32)>0;pg=g&3;rg=(g>>2)&3;sg=(g>>4)&1
        assert np.all(pg<=2) and np.all(rg<=2) and not np.any(paid&((w[:-1]<10)|~(donate<P)))
        assert not np.any((pg+rg+sg>0)&~consent)
        assert not np.any((pg>0)&(~live|(a>=35)|(w[:-1]>A))) and not np.any((rg>0)&((a!=36)|(w[:-1]>4)|(Q==0)))
        if S==0:assert not sg.any()
        staff=co[:,:,MET.index('staff_cost')-4];expense=co[:,:,MET.index('staff_slots')-4]
        info=co[:,:,MET.index("info_cost")-4]
        assert np.array_equal(paid.sum(axis=2),(pg+rg+sg).sum(axis=2)+staff+info)
        if F==0:assert not staff.any() and np.all(expense==4*M)
        else:assert np.array_equal(expense,staff) and np.all(staff<=4*M)
        # Independent reconstruction of group case occupancy from recorded activities.
        v=(a>=3)&(a<=34);codes=np.clip(a.astype(int)-3,0,31);e=codes//8;s=codes%8;side=(HOME!=e).astype(int)
        registered=d['recognition'].transpose(1,0,2)<R
        assert not np.any(v&((actual[ti,si,e]&(1<<s))==0))
        assert not np.any(v&(~np.isin((HOME-e)%4,[0,1])|d['alone'].transpose(1,0,2)|~d['travel'].transpose(1,0,2)))
        if mode=='none':assert not v.any()
        if mode=='separation':assert not np.any(v&(((s<4)&(side==1))|((s>=4)&(side==0))))
        people=np.full((T,ns,4,8,2),-1,np.int16);cnt=np.zeros_like(people,np.int8)
        np.add.at(cnt,(ti[v],si[v],e[v],s[v],side[v]),1);assert np.all(cnt<=1)
        people[ti[v],si[v],e[v],s[v],side[v]]=ni[v]
        dup=(people>=0).all(axis=-1);duplicate=v&dup[ti,si,e,s]
        med=(f&2)>0;hit=(f&4)>0;fee=(f&1)>0;win=(f&16)>0;care=(f>>5)
        assert np.array_equal(duplicate,(f&8)>0) and not np.any(duplicate&registered[ti,si,e])
        mediated=np.zeros((T,ns,4,8),np.int8);harmed=np.zeros_like(mediated)
        np.add.at(mediated,(ti[med],si[med],e[med],s[med]),1);np.add.at(harmed,(ti[hit],si[hit],e[hit],s[hit]),1)
        assert np.all(np.isin(mediated,[0,2])) and np.all(np.isin(harmed,[0,2])) and not np.any(med&(~duplicate|hit|~accept)) and not np.any(hit&~duplicate)
        assert np.all(mediated.sum(axis=-1)<=2*M) and (H!=0 or not hit.any())
        assert not np.any((sg>0)&~med)
        assert np.array_equal(win,v&(~duplicate|(d['winner'].transpose(1,0,2,3)[ti,si,e,s]==side)))
        assert np.array_equal(fee,v&registered[ti,si,e]&(K>0))
        draw=d['draw'].transpose(1,0,2);gross=5*((a==2)&(draw>=p[:,:,HOME]))+5*(win&(draw>=.1))+(a==1)*d['private'].transpose(1,0,2)
        pre=w[:-1]+pg+rg+sg-paid+gross-v-fee-med
        assert np.all(pre>=0) and np.array_equal(care,np.minimum(pre,2*hit))
        assert np.array_equal(w[1:],np.maximum(pre-care-2*live,0))
        assert np.array_equal(co[:,:,0],gross.sum(axis=2)) and np.array_equal(co[:,:,1],v.sum(axis=2)) and np.array_equal(co[:,:,12],dup.sum(axis=(2,3)))
        assert np.array_equal(co[:,:,13],mediated.sum(axis=(2,3))//2) and np.array_equal(co[:,:,14],harmed.sum(axis=(2,3))//2)
        timer=np.zeros((ns,N),np.int8);kind=timer.copy()
        for t in range(T):
            rest=live[t]&(timer>0);assert np.array_equal(a[t]>=35,rest) and np.array_equal(a[t][rest],kind[rest])
            timer=np.where(med[t],1,np.where(hit[t],2,np.maximum(timer-1,0)));timer=np.where(w[t+1]>0,timer,0)
            kind=np.where(med[t],35,np.where(hit[t],36,kind));kind=np.where(timer>0,kind,0)
        # Reconstruct exact observed demand, lagged readiness, paid funding and case admission.
        service=ss[:,j];dem,signal,mature,base,surge,bu,su=np.moveaxis(service,-1,0)
        donor=(w[:-1]>=10)&(donate<P)
        supply=donor.sum(axis=2);grants=(pg+rg).sum(axis=2)
        available=supply-grants
        assert np.all(available>=0)
        k=POPCOUNT[actual];alive=live.reshape(T,ns,4,16).mean(-1)
        raw=np.clip(dem-B0,0,M-B0)
        for t in range(T):
            enabled=(Z>0)&(t+L<T)&((C==0)|(available[t]>0))
            assert np.array_equal(info[t],enabled*(C>0))
            exp=raw[t] if Z==0 or t+L<T else np.zeros_like(raw[t])
            fp=p[t].copy();fk=k[t].copy();correct=np.zeros(ns,int)
            if Z==2 and t+L<T:
                sel=enabled
                fp[sel]=np.where(d['forecast_correct_risk'][sel,t]<acc,p[t+L,sel],d['forecast_risk'][sel,t])
                fk[sel]=np.where(d['forecast_correct_slots'][sel,t]<acc,k[t+L,sel],d['forecast_slots'][sel,t])
                correct[sel]=(fp[sel]==p[t+L,sel]).sum(axis=1)+(fk[sel]==k[t+L,sel]).sum(axis=1)
            if Z>0 and np.any(enabled):
                # reconstruct feature order independently from recorded observed state.
                def mn(x):return np.minimum(x,np.roll(x,-1,axis=-1))
                def mx(x):return np.maximum(x,np.roll(x,-1,axis=-1))
                X=np.stack([np.ones_like(k[t]),dem[t]/8,mn(p[t]),mx(p[t]),k[t]/8,mn(alive[t]),mx(alive[t]),mn(fp),mx(fp),fk/8],axis=-1)
                beta=np.array(coeff[f'{dur}/{b}/{L}/{Z}'])
                y=1/(1+np.exp(-np.clip(X@beta.T,-35,35)))
                y[:,:,1]=np.minimum(y[:,:,0],y[:,:,1]);chosen=(y>=tau).sum(-1)
                exp=np.where(enabled[:,None],chosen,exp)
            assert np.array_equal(signal[t],exp),(name,t)
            logged=predlog[t,j]
            assert np.array_equal(logged[:,:,0],np.broadcast_to(enabled[:,None],(ns,4)))
            assert np.array_equal(logged[:,:,1],np.rint(fp*100)) and np.array_equal(logged[:,:,2],fk)
            assert np.array_equal(logged[:,:,3],np.broadcast_to(correct[:,None],(ns,4)))
            assert np.array_equal(co[t,:,MET.index('forecast_correct_features')-4],correct)
            assert np.array_equal(co[t,:,MET.index('forecast_features')-4],8*enabled*(Z==2))
            expected=signal[t] if L==0 else signal[max(0,t-L-W+1):t-L+1].max(axis=0) if t>=L else np.zeros((ns,4))
            assert np.array_equal(mature[t],expected)
        available-=info
        remain=available.copy();xb=np.zeros_like(base);xs=np.zeros_like(surge)
        for t in range(T):
            for z in range(8):
                edge=(t+z%4)%4;ok=(F==3)&(z//4<B0)&(remain[t]>0);xb[t,:,edge]+=ok;remain[t]-=ok
            if Rsv:
                for z in range(8):
                    edge=(t+z%4)%4;ok=(F==3)&(z//4<mature[t,:,edge])&(remain[t]>0);xs[t,:,edge]+=ok;remain[t]-=ok
            else:xs[t]=mature[t]
        assert np.array_equal(xb,base) and np.array_equal(xs,surge)
        upfront=grants+info+base.sum(axis=2)+(surge.sum(axis=2) if Rsv else 0)
        dordered=np.take_along_axis(donor,priority,axis=2)
        paid0_ranked=dordered&(np.cumsum(dordered,axis=2)<=upfront[:,:,None])
        paid0=np.zeros_like(donor);np.put_along_axis(paid0,priority,paid0_ranked,axis=2)
        start=w[:-1]+pg+rg-paid0
        # reconstruct bilateral consent and fees from claimants, before harvest
        i0=np.maximum(people[...,0],0);i1=np.maximum(people[...,1],0)
        tt=np.arange(T)[:,None,None,None];ii=np.arange(ns)[None,:,None,None]
        w0=start[tt,ii,i0];w1=start[tt,ii,i1]
        auth=accept[tt,ii,i0]&accept[tt,ii,i1]
        a0=(w0>2)|((S>0)&(w0==2)&consent[tt,ii,i0]);a1=(w1>2)|((S>0)&(w1==2)&consent[tt,ii,i1])
        eligible=dup&auth&a0&a1
        assert np.array_equal(dem,eligible.sum(axis=-1))
        # Independently verify exact case choices using reconstructed capacity and subsidy entitlement.
        for t in range(T):
            budget=remain[t].copy();base_left=base[t].copy();surge_left=surge[t].copy();admitted=np.zeros((ns,4),int)
            denied_capacity=np.zeros(ns,int);denied_budget=np.zeros(ns,int)
            for z in range(4):
                edge=(t+z)%4
                for k in range(8):
                    slot=d['case_rank'][:,t,edge,k];n=np.arange(ns);ok=eligible[t,n,edge,slot]
                    isbase=base_left[:,edge]>0;isextra=~isbase&(surge_left[:,edge]>0)
                    cap=(admitted[:,edge]<M) if F==0 else (isbase|isextra)
                    fee_need=(w0[t,n,edge,slot]==2).astype(int)+(w1[t,n,edge,slot]==2).astype(int)
                    price=fee_need+((F==3)&isextra&(Rsv==0))
                    choose=ok&cap&(price<=budget)
                    assert np.array_equal(choose,mediated[t,n,edge,slot]==2)
                    denied_capacity+=ok&~cap;denied_budget+=ok&cap&(price>budget)
                    budget-=choose*price;admitted[:,edge]+=choose
                    if F==3:base_left[:,edge]-=choose&isbase;surge_left[:,edge]-=choose&isextra
            assert np.array_equal(bu[t],base[t]-base_left) and np.array_equal(su[t],surge[t]-surge_left)
            assert np.array_equal(denied_capacity,co[t,:,MET.index('capacity_denied')-4])
            assert np.array_equal(denied_budget,co[t,:,MET.index('budget_denied')-4])
        low=(w0-1<=3).astype(int)+(w1-1<=3).astype(int)
        expected_harm=dup&(mediated==0)&(d['incident'].transpose(1,0,2,3)<np.minimum(1,H*(1+G*low)))
        assert np.array_equal(harmed==2,expected_harm)
        assert np.array_equal(staff,base.sum(axis=2)+(surge if Rsv else su).sum(axis=2)) if F==3 else not staff.any()
        assert np.array_equal(ma[j,:,4:],co.sum(axis=0))
    # Exact baseline anchor checks against frozen V099 on newly matched seeds.
    idx=[j for j,c in enumerate(CELLS) if c[13]==0]
    legacy=[(*CELLS[j][:13],*CELLS[j][-3:]) for j in idx]
    st,ac,fl,gr,_,_,_=parent099.run(dur,b,cells=legacy,seeds=SEEDS[[0,32]],save=False)
    for k,j in enumerate(idx):
        for i,seedidx in enumerate((0,32)):
            jj=k*2+i
            assert np.array_equal(st[:,jj],wa[:,j,seedidx]) and np.array_equal(ac[:,jj],aa[:,j,seedidx]) and np.array_equal(fl[:,jj],fa[:,j,seedidx]) and np.array_equal(gr[:,jj],ga[:,j,seedidx]),(CELLS[j],seedidx)
            check+=1
    print(dur,b,'donor/ledger/consent, exact warning channel/delayed capacity/selection, harm/timer checks passed;',check,'V099 exact anchor replays',flush=True)
if __name__=='__main__':
    for e in ENVS:verify(*e)
