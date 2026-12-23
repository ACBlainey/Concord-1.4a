from model095 import *
def scalar(seed,D,P,cell):
    m,L,C,F=cell;perm,ded,flex,ind,ideal=components(cell);B=flex-F;A=sum(components(cell));d=tape(seed)
    stock=[int(v)-1 for v in d['initial']];fund=[16]*4;state=[0]*4;timer=[0]*4
    for h in range(4):
        ids=[int(x) for x in d['priority'][0] if x//16==h]
        for j,i in enumerate(ids):stock[i]-=3*A//16+int(j<3*A%16)
    log_s=[stock.copy()];log_a=[];log_r=[]
    for t in range(T):
        b=t//D;ps=[float(RISK[d['common'][b] if d['flag'][b]<P else d['regional'][b,h]]) for h in range(4)]
        lc=[];ac=[];events=[]
        for h in range(4):
            if timer[h]==0:
                if state[h]==1:state[h]=2
                elif state[h]==3:state[h]=0
            signal=ps[h]!=.85 and any(ps[g]==.85 for g in ((h-1)%4,(h+1)%4))
            begin=ret=denied=cost=0
            if B and state[h]==0 and signal:
                if fund[h]>=B*C:
                    cost=B*C;fund[h]-=cost;begin=1;state[h]=1 if L else 2;timer[h]=L
                else:denied=1
            elif B and state[h]==2 and not signal:
                ret=1;state[h]=3 if L else 0;timer[h]=L
            events.append([state[h],timer[h],fund[h],begin,ret,denied,cost])
            lc.append(perm+F+(B if state[h]==0 else 0))
            ac.append(ded+(B if state[h]==2 else 0)+ideal)
        order=list(map(int,d['priority'][t+1]));a=[0]*N;local=[0]*4;rv=[0]*4;av=[0]*4;lr=[0]*4;safe=[0]*4
        def eligible(i):return stock[i]>0 and not d['alone'][t,i] and ps[i//16]<=TOL[d['tol'][t,i]] and 5*(1-ps[i//16])>=1
        for i in order:
            h=i//16
            if eligible(i) and local[h]<10:a[i]=3;local[h]+=1
        for i in order:
            if not stock[i] or a[i]:continue
            h=i//16;opts=[(1.,1)]
            if not d['alone'][t,i] and d['travel'][t,i] and stock[i]>1:
                for g in ((h-1)%4,(h+1)%4):
                    if ps[g]>TOL[d['tol'][t,i]]:continue
                    val=5*(1-ps[g])-1
                    if local[g]+rv[g]<10 and rv[g]<4:opts.append((val,4+g))
                    if ps[h]==.85 and av[g]<ac[g]:opts.append((val,8+g))
            a[i]=max(opts,key=lambda v:(v[0],-v[1]))[1]
            if 4<=a[i]<=7:rv[a[i]-4]+=1
            elif 8<=a[i]<=11:av[a[i]-8]+=1
        for i in order:
            h=i//16
            if a[i]==1 and eligible(i) and lr[h]<lc[h]+(ideal-av[h] if ideal else 0):a[i]=12;lr[h]+=1
        for i in order:
            h=i//16
            if a[i]==1 and safe[h]<ind:a[i]=13;safe[h]+=1
        new=[]
        for i,code in enumerate(a):
            if not code:new.append(0);continue
            visitor=4<=code<=11;target=(code-4)%4 if visitor else i//16
            gain=int(d['private_draw'][t,i]) if code==1 else (3*int(d['safe_draw'][t,i]>=.1) if code==13 else 5*int(d['group_draw'][t,i]>=ps[target]))
            new.append(max(stock[i]+gain-int(visitor)-2,0))
        stock=new;log_s.append(stock.copy());log_a.append(a);log_r.append(events)
        timer=[max(timer[h]-1,0) if state[h] in (1,3) else 0 for h in range(4)]
    return np.array(log_a),np.array(log_s),np.array(log_r)
def verify(D,P):
    d=stacked();p=risk(d,D,P).transpose(1,0,2);pr=d['priority'][:,1:].transpose(1,0,2)
    tol=TOL[d['tol'].transpose(1,0,2)];alone=d['alone'].transpose(1,0,2);willing=d['travel'].transpose(1,0,2)
    with np.load(filename(D,P)) as z:
        acts=z['actions'];stocks=z['stocks'].astype(np.int32);ready=z['readiness']
        assert np.array_equal(z['seeds'],SEEDS) and np.array_equal(z['cells'],np.array(CELLS))
    n=0
    for j,cell in enumerate(CELLS):
        m,L,C,F=cell;perm,ded,flex,ind,ideal=components(cell);B=flex-F;A=sum(components(cell))
        a=acts[:,j];s=stocks[:,j];r=ready[:,j];live=s[:-1]>0
        assert np.array_equal(a>0,live) and np.all(np.isin(a,[0,1,3,4,5,6,7,8,9,10,11,12,13]))
        expected=d['initial'].copy()-1
        for k in range(len(SEEDS)):
            for h in range(4):
                ids=[i for i in d['priority'][k,0] if i//16==h]
                expected[k,ids]-=np.array([3*A//16+int(i<3*A%16) for i in range(16)])
        assert np.array_equal(expected,s[0]) and np.all(s[0]>0)
        # independently replay per-host transition law for every seed and round, including no money creation
        st=np.zeros((len(SEEDS),4),int);tm=st.copy();fund=np.full_like(st,16)
        for t in range(T):
            st[(st==1)&(tm==0)]=2;st[(st==3)&(tm==0)]=0
            sev=p[t]==.85;sig=~sev&((np.roll(sev,1,axis=1))|(np.roll(sev,-1,axis=1)))
            cost=B*C
            request=(st==0)&sig&(B>0);start=request&(fund>=cost);deny=request&~start;ret=(st==2)&~sig&(B>0)
            fund[start]-=cost;st[start]=1 if L else 2;st[ret]=3 if L else 0;tm[start|ret]=L
            expected_r=np.stack([st,tm,fund,start,ret,deny,start*cost],axis=-1)
            assert np.array_equal(expected_r,r[t]),(D,P,cell,t,'readiness')
            tm=np.where((st==1)|(st==3),np.maximum(tm-1,0),0)
        assert np.all(fund>=0)
        lc=perm+F+B*(r[:,:,:,0]==0);ac=ded+ideal+B*(r[:,:,:,0]==2)
        rv=(a>=4)&(a<=7);av=(a>=8)&(a<=11);visitor=rv|av;group=(a>=3)&(a<=12)
        target=np.where(visitor,(a.astype(int)-4)%4,HOME);gp=np.take_along_axis(p,target,axis=2)
        assert not np.any(group&alone) and not np.any(group&(gp>tol)) and not np.any(group&~visitor&(5*(1-gp)<1))
        assert not np.any(visitor&(~willing|(s[:-1]<=1)|~np.isin((HOME-target)%4,[1,3])|(5*(1-gp)-1<=1)))
        assert not np.any(av&(p[:,:,HOME]!=.85))
        if P==1:assert not av.any()
        for h in range(4):
            resident=(a==3)&(HOME==h);rn=(a==4+h).sum(axis=2);an=(a==8+h).sum(axis=2);extra=(a==12)&(HOME==h);safe=(a==13)&(HOME==h)
            assert np.all(resident.sum(axis=2)+rn<=10) and np.all(rn<=4) and np.all(an<=ac[:,:,h])
            eligible=live&~alone&(p[:,:,HOME]<=tol)&(5*(1-p[:,:,HOME])>=1)&(HOME==h)
            ranked=np.take_along_axis(eligible,pr,axis=2);wins=ranked&(np.cumsum(ranked,axis=2)<=10)
            assert np.array_equal(wins,np.take_along_axis(resident,pr,axis=2))
            eligible_extra=eligible&((a==1)|(a==12)|(a==13))
            ranked=np.take_along_axis(eligible_extra,pr,axis=2)
            limit=lc[:,:,h]+(ideal-an if ideal else 0)
            assert np.array_equal(ranked&(np.cumsum(ranked,axis=2)<=limit[:,:,None]),np.take_along_axis(extra,pr,axis=2))
            eligible_safe=live&((a==1)|(a==13))&(HOME==h)
            ranked=np.take_along_axis(eligible_safe,pr,axis=2)
            assert np.array_equal(ranked&(np.cumsum(ranked,axis=2)<=ind),np.take_along_axis(safe,pr,axis=2))
        gross=5*(group&(d['group_draw'].transpose(1,0,2)>=gp))+3*((a==13)&(d['safe_draw'].transpose(1,0,2)>=.1))+(a==1)*d['private_draw'].transpose(1,0,2)
        pre=s[:-1]+gross-visitor
        assert np.all(pre>=0) and np.array_equal(np.maximum(pre-2*live,0),s[1:])
        for k in (0,32):
            aa,ss,rr=scalar(SEEDS[k],D,P,cell)
            assert np.array_equal(aa,a[:,k]) and np.array_equal(ss,s[:,k]) and np.array_equal(rr,r[:,k]),(D,P,cell,k,'scalar')
            n+=1
    return n
if __name__=='__main__':
    n=0
    for D,P in ENVS:
        n+=verify(D,P);print(filename(D,P),'passed',flush=True)
    print('9792 complete ledgers; independent scalar exact',n,flush=True)
