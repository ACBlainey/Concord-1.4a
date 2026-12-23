"""All trajectory constraints and independent scalar action/stock replay."""
from model094 import *
def scalar(seed,D,P,cell):
    m,A,K,L=cell;d=tape(seed);stock=list(map(int,d['initial']))
    for h in range(4):
        people=[int(i) for i in d['priority'][0] if i//16==h]
        for j,i in enumerate(people):stock[i]-=A*K//16+int(j<A*K%16)
    log_s=[stock.copy()];log_a=[];age=[0]*4
    for t in range(T):
        b=t//D;ps=[float(RISK[d['common'][b] if d['flag'][b]<P else d['regional'][b,h]]) for h in range(4)]
        age=[age[h]+1 if ps[h]==.85 else 0 for h in range(4)]
        order=list(map(int,d['priority'][t+1]));a=[0]*N;regular=[0]*4;vis=[0]*4;reserved=[0]*4
        def resident_ok(i):
            return stock[i]>0 and not d['alone'][t,i] and ps[i//16]<=TOL[d['tol'][t,i]] and 5*(1-ps[i//16])>=1
        for i in order:
            h=i//16
            if resident_ok(i) and regular[h]<10:a[i]=3;regular[h]+=1
        for i in order:
            if stock[i]==0 or a[i]:continue
            h=i//16;options=[(1.,1)]
            if not d['alone'][t,i] and d['travel'][t,i] and stock[i]>1:
                for g in range(4):
                    if (h-g)%4 not in (1,3) or ps[g]>TOL[d['tol'][t,i]]:continue
                    value=5*(1-ps[g])-1
                    if vis[g]<4 and regular[g]+vis[g]<10:options.append((value,4+g))
                    if m in ('dual','dedicated') and age[h]>L and age[h]>0 and reserved[g]<A:options.append((value,8+g))
            a[i]=max(options,key=lambda z:(z[0],-z[1]))[1]
            if 4<=a[i]<=7:vis[a[i]-4]+=1
            if 8<=a[i]<=11:reserved[a[i]-8]+=1
        if m in ('local','dual'):
            for i in order:
                h=i//16
                if a[i]==1 and resident_ok(i) and reserved[h]<A:a[i]=12;reserved[h]+=1
        result=[]
        for i,code in enumerate(a):
            if code==0:result.append(0);continue
            visitor=4<=code<=11
            target=(code-4)%4 if visitor else i//16
            gain=int(d['private_draw'][t,i]) if code==1 else 5*int(d['group_draw'][t,i]>=ps[target])
            result.append(max(stock[i]+gain-int(visitor)-2,0))
        stock=result;log_s.append(stock.copy());log_a.append(a)
    return np.array(log_a),np.array(log_s)
def verify(D,P):
    d=stacked();p,age=risk(d,D,P);p=p.transpose(1,0,2);age=age.transpose(1,0,2)
    pr=d['priority'][:,1:].transpose(1,0,2)
    tol=TOL[d['tol'].transpose(1,0,2)];alone=d['alone'].transpose(1,0,2);willing=d['travel'].transpose(1,0,2)
    with np.load(filename(D,P)) as z:
        a=z['actions'];s=z['stocks'].astype(np.int32)
        assert np.array_equal(z['seeds'],SEEDS) and np.array_equal(z['cells'],np.array(CELLS))
    assert a.shape==(T,len(CELLS),len(SEEDS),N)
    count=0
    for j,cell in enumerate(CELLS):
        m,A,K,L=cell;act=a[:,j];stock=s[:,j];live=stock[:-1]>0
        assert np.array_equal(act>0,live) and np.all(np.isin(act,[0,1,3,4,5,6,7,8,9,10,11,12]))
        expected=d['initial'].copy()
        for q in range(len(SEEDS)):
            for h in range(4):
                ids=[i for i in d['priority'][q,0] if i//16==h]
                expected[q,ids]-=np.array([A*K//16+int(i<A*K%16) for i in range(16)])
        assert np.array_equal(expected,stock[0]) and np.all(stock[0]>0)
        regular=(act>=4)&(act<=7);reserve=(act>=8)&(act<=11);visitor=regular|reserve;resident_extra=(act==12)
        target=np.where(visitor,(act.astype(int)-4)%4,HOME);gp=np.take_along_axis(p,target,axis=2)
        group=act>=3
        assert not np.any(group&alone) and not np.any(group&(gp>tol))
        assert not np.any(group&~visitor&(5*(1-gp)<1))
        assert not np.any(visitor&(~willing|(stock[:-1]<=1)|~np.isin((HOME-target)%4,[1,3])|(5*(1-gp)-1<=1)))
        if m not in ('dedicated','dual'):assert not reserve.any()
        if m not in ('local','dual'):assert not resident_extra.any()
        assert not np.any(reserve&((age[:,:,HOME]<=L)|(age[:,:,HOME]==0)))
        if P==1:assert not reserve.any()
        for h in range(4):
            locals_mask=(act==3)&(HOME==h);regular_n=(act==4+h).sum(axis=2);reserve_n=(act==8+h).sum(axis=2)
            extra_mask=resident_extra&(HOME==h)
            assert np.all(locals_mask.sum(axis=2)+regular_n<=10) and np.all(regular_n<=4) and np.all(reserve_n+extra_mask.sum(axis=2)<=A)
            okay=live&~alone&(p[:,:,HOME]<=tol)&(5*(1-p[:,:,HOME])>=1)&(HOME==h)
            sorted_ok=np.take_along_axis(okay,pr,axis=2); winners=sorted_ok&(np.cumsum(sorted_ok,axis=2)<=10)
            assert np.array_equal(winners,np.take_along_axis(locals_mask,pr,axis=2))
            if m in ('local','dual'):
                eligible=okay&((act==1)|extra_mask)
                ranked=np.take_along_axis(eligible,pr,axis=2)
                winners=ranked&(np.cumsum(ranked,axis=2)<=(A-reserve_n)[:,:,None])
                assert np.array_equal(winners,np.take_along_axis(extra_mask,pr,axis=2))
        gross=5*(group&(d['group_draw'].transpose(1,0,2)>=gp))+(act==1)*d['private_draw'].transpose(1,0,2)
        pre=stock[:-1]+gross-visitor; assert np.all(pre>=0) and np.array_equal(np.maximum(pre-2*live,0),stock[1:])
        for k in (0,32):
            aa,ss=scalar(SEEDS[k],D,P,cell)
            assert np.array_equal(aa,act[:,k]),(D,P,cell,k,'actions')
            assert np.array_equal(ss,stock[:,k]),(D,P,cell,k,'stocks')
            count+=1
    return count
if __name__=='__main__':
    n=0
    for D in DURS:
        for P in CORRS:
            n+=verify(D,P);print(filename(D,P),'passed',flush=True)
    print('12384 complete ledgers; independent scalar exact',n,flush=True)
