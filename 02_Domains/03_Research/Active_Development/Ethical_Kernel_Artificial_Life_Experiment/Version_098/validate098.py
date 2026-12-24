import numpy as np
from model098 import *
from scalar097 import scalar
def verify(dur,b):
    d=stacked();p,actual=conditions(d,dur,b);ns=len(SEEDS)
    p=p.transpose(1,0,2);actual=actual.transpose(1,0,2);priority=d['priority'].transpose(1,0,2)
    consent=d['receive'].transpose(1,0,2);donate=d['donate'].transpose(1,0,2);accept=d['accept'].transpose(1,0,2)
    ti,si,ni=np.indices((T,ns,N));check=0
    with np.load(f'raw_d{dur}_{b}.npz') as z:
        assert np.array_equal(z['cells'],np.array(CELLS)) and np.array_equal(z['seeds'],SEEDS)
        wa=z['stocks'].astype(np.int32);aa=z['actions'];fa=z['effects'];ga=z['transfers'];ca=z['counts'];ma=z['metrics']
    for j,c in enumerate(CELLS):
        name,mode,R,K,M,A,Q,S,F,H,G=c;w=wa[:,j];a=aa[:,j];f=fa[:,j];g=ga[:,j];co=ca[:,j]
        assert np.array_equal(w[0],d['initial']);live=w[:-1]>0;assert np.array_equal(a>0,live)
        paid=(g&32)>0;pg=g&3;rg=(g>>2)&3;sg=(g>>4)&1
        assert np.all(pg<=2) and np.all(rg<=2) and not np.any(paid&((w[:-1]<10)|~donate))
        assert not np.any((pg+rg+sg>0)&~consent)
        assert not np.any((pg>0)&(~live|(a>=35)|(w[:-1]>A))) and not np.any((rg>0)&((a!=36)|(w[:-1]>4)|(Q==0)))
        if S==0:assert not sg.any()
        staff=co[:,:,MET.index('staff_cost')-4];expense=co[:,:,MET.index('staff_slots')-4]
        assert np.array_equal(paid.sum(axis=2),(pg+rg+sg).sum(axis=2)+staff)
        if F==0:assert not staff.any() and np.all(expense==4*M)
        else:assert np.array_equal(expense,staff) and np.all(staff<=4*M)
        if F==2:assert np.array_equal(staff,co[:,:,MET.index('mediated')-4])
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
        # old independent scalar benchmark for every legacy/no-assistance cell.
        if A==Q==S==F==0:
            oldmode='separation' if mode=='separation' else 'none' if mode=='none' else 'overlap'
            for i in (0,32):
                sa,sw,sf=scalar(int(SEEDS[i]),dur,b,(oldmode,R,K,M,H,G))
                assert np.array_equal(sa,a[:,i]) and np.array_equal(sw,w[:,i]) and np.array_equal(sf,f[:,i]),(name,H,G,i)
                check+=1
        assert np.array_equal(ma[j,:,4:],co.sum(axis=0))
    print(dur,b,'full ledger, consent, allocation invariants passed;',check,'independent legacy scalar replays',flush=True)
if __name__=='__main__':
    for e in ENVS:verify(*e)
