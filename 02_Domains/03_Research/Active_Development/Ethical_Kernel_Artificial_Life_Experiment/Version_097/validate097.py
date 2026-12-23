from model097 import *
def scalar(seed,D,B,cell):
    m,R,K,M,H,G=cell;d=tape(seed);p,actual=conditions({k:v[None] for k,v in d.items()},D,B);p=p[0];actual=actual[0]
    stock=list(map(int,d['initial']));timer=[0]*N;kind=[0]*N;all_s=[stock.copy()];all_a=[];all_f=[]
    for t in range(T):
        registered=[d['recognition'][t,e]<R for e in range(4)]
        a=[kind[i] if stock[i] and timer[i]>0 else 0 for i in range(N)];reg=[0]*4;order=list(map(int,d['priority'][t]))
        for i in order:
            h=i//16
            if stock[i]>0 and not a[i] and not d['alone'][t,i] and p[t,h]<=TOL[d['tol'][t,i]] and 5*(1-p[t,h])>=1 and reg[h]<10:
                a[i]=2;reg[h]+=1
        claims=[[{},{}] for e in range(4)]
        for i in order:
            if m=='none' or not stock[i] or a[i] or d['alone'][t,i] or not d['travel'][t,i]:continue
            h=i//16;opts=[]
            for e,side in (((h-1)%4,1),(h,0)):
                if stock[i]<=1+K*registered[e]:continue
                avail={s for s in range(8) if int(actual[t,e])&(1<<s)}
                avail-=set(claims[e][side])
                if registered[e]:avail-=set(claims[e][1-side])
                if m=='separation':avail&=set(range(4) if side==0 else range(4,8))
                if avail:opts.append((e,side,avail))
            if opts:
                e,side,avail=max(opts,key=lambda z:(len(z[2]),-z[0]))
                s=next(int(x) for x in d['slotrank'][t,e,side] if x in avail);claims[e][side][s]=i;a[i]=3+8*e+s
        mediated=set();harm=set();dup=set()
        for e in range(4):
            used=0
            for s in map(int,d['case_rank'][t,e]):
                if s not in claims[e][0] or s not in claims[e][1]:continue
                i,j=claims[e][0][s],claims[e][1][s];dup|={i,j}
                if used<M and d['accept'][t,i] and d['accept'][t,j] and stock[i]>2 and stock[j]>2:
                    used+=1;mediated|={i,j}
                else:
                    nlow=int(stock[i]-1<=3)+int(stock[j]-1<=3)
                    if d['incident'][t,e,s]<min(1,H*(1+G*nlow)):harm|={i,j}
        new=[];flags=[]
        for i in range(N):
            if not stock[i]:new.append(0);flags.append(0);timer[i]=kind[i]=0;continue
            if not a[i]:a[i]=1
            code=a[i];visitor=3<=code<=34;fee=win=0;gain=0
            if code==1:gain=int(d['private'][t,i])
            elif code==2:gain=5*int(d['draw'][t,i]>=p[t,i//16])
            elif visitor:
                e,s=divmod(code-3,8);side=int(i//16!=e);fee=int(K and registered[e]);win=int(i not in dup or d['winner'][t,e,s]==side);gain=5*win*int(d['draw'][t,i]>=.1)
            pre=stock[i]+gain-int(visitor)-fee-int(i in mediated);care=min(pre,2) if i in harm else 0
            amount=max(0,pre-care-2);new.append(amount)
            flags.append(fee+2*int(i in mediated)+4*int(i in harm)+8*int(i in dup)+16*win+32*care)
            timer[i]=1 if i in mediated else (2 if i in harm else max(0,timer[i]-1))
            if i in mediated:kind[i]=35
            if i in harm:kind[i]=36
            if not amount or not timer[i]:timer[i]=kind[i]=0
        stock=new;all_s.append(stock.copy());all_a.append(a);all_f.append(flags)
    return np.array(all_a),np.array(all_s),np.array(all_f)
def reconstruct(a,stocks,d,p,actual,cell):
    """Reconstruct arrival events from raw actions (independent of model claim bitmasks)."""
    m,R,K,M,H,G=cell;ti,si,ni=np.indices(a.shape);v=(a>=3)&(a<=34);code=np.clip(a.astype(int)-3,0,31);e=code//8;s=code%8;side=(HOME!=e).astype(int)
    registered=d['recognition'].transpose(1,0,2)<R
    people=np.full((*a.shape[:2],4,8,2),-1,np.int16);count=np.zeros_like(people,dtype=np.uint8)
    np.add.at(count,(ti[v],si[v],e[v],s[v],side[v]),1);assert np.all(count<=1)
    people[ti[v],si[v],e[v],s[v],side[v]]=ni[v]
    duplicate=(people>=0).all(axis=-1)
    i0=np.maximum(people[:,:,:,:,0],0);i1=np.maximum(people[:,:,:,:,1],0)
    t=np.arange(T)[:,None,None,None];q=np.arange(len(SEEDS))[None,:,None,None]
    accept=d['accept'].transpose(1,0,2);auth=accept[t,q,i0]&accept[t,q,i1]
    w0=stocks[:-1][t,q,i0];w1=stocks[:-1][t,q,i1];afford=(w0>2)&(w1>2)
    eligible=duplicate&auth&afford
    rank=d['case_rank'].transpose(1,0,2,3);ranked=np.take_along_axis(eligible,rank,axis=-1)
    chosen=ranked&(np.cumsum(ranked,axis=-1)<=M)
    mediated=np.zeros_like(duplicate);np.put_along_axis(mediated,rank,chosen,axis=-1)
    low=(w0-1<=3).astype(int)+(w1-1<=3).astype(int)
    harm=duplicate&~mediated&(d['incident'].transpose(1,0,2,3)<np.minimum(1,H*(1+G*low)))
    dup=v&duplicate[ti,si,e,s];med=v&mediated[ti,si,e,s];hit=v&harm[ti,si,e,s]
    wins=v&(~dup|(d['winner'].transpose(1,0,2,3)[ti,si,e,s]==side));fee=v&registered[ti,si,e]&(K>0)
    active=(actual[ti,si,e]&(1<<s))!=0
    draw=d['draw'].transpose(1,0,2)
    gross=5*((a==2)&(draw>=p[:,:,HOME]))+5*(wins&(draw>=.1))+(a==1)*d['private'].transpose(1,0,2)
    pre=stocks[:-1]+gross-v-fee-med;care=np.minimum(pre,2*hit);assert np.all(pre>=0)
    f=(fee+2*med+4*hit+8*dup+16*wins+32*care).astype(np.uint8)
    return dict(v=v,e=e,s=s,side=side,registered=registered,duplicate=duplicate,dup=dup,auth=auth,afford=afford,eligible=eligible,mediated=mediated,med=med,harm=harm,hit=hit,wins=wins,fee=fee,active=active,gross=gross,care=care,pre=pre-care,flags=f,low=low)
def verify(D,B):
    d=stacked();p,actual=conditions(d,D,B);p=p.transpose(1,0,2);actual=actual.transpose(1,0,2)
    pr=d['priority'].transpose(1,0,2);tol=TOL[d['tol'].transpose(1,0,2)];alone=d['alone'].transpose(1,0,2);willing=d['travel'].transpose(1,0,2)
    with np.load(filename(D,B)) as z:
        aa=z['actions'];ww=z['stocks'].astype(np.int32);ff=z['effects'];assert np.array_equal(z['cells'],np.array(CELLS)) and np.array_equal(z['seeds'],SEEDS)
    n=0
    for j,cell in enumerate(CELLS):
        m,R,K,M,H,G=cell;a=aa[:,j];stock=ww[:,j];flags=ff[:,j];live=stock[:-1]>0
        assert np.array_equal(a>0,live) and np.all(a<=36) and np.array_equal(stock[0],d['initial'])
        r=reconstruct(a,stock,d,p,actual,cell)
        v,e,sl,side,registered,dup,med,hit,wins,fee,active,gross,care,pre=[r[k] for k in ('v','e','s','side','registered','dup','med','hit','wins','fee','active','gross','care','pre')]
        ti,si,_=np.indices(a.shape)
        assert np.array_equal(flags,r['flags'])
        assert not np.any(v&(~np.isin((HOME-e)%4,[0,1])|alone|~willing|(stock[:-1]<=1+fee)|~active))
        assert not np.any(dup&registered[ti,si,e])
        if m=='separation':assert not np.any(v&(((sl<4)&(side==1))|((sl>=4)&(side==0))))
        if m=='none':assert not v.any()
        assert not np.any(med&hit) and not np.any((med|hit)&~dup) and np.all(r['mediated'].sum(axis=-1)<=M)
        if H==0:assert not hit.any()
        assert np.array_equal(np.maximum(pre-2*live,0),stock[1:])
        timer=np.zeros((len(SEEDS),N),np.int8);kind=timer.copy()
        for t in range(T):
            rest=live[t]&(timer>0)
            assert np.array_equal(a[t]>=35,rest) and np.array_equal(a[t][rest],kind[rest])
            timer=np.where(med[t],1,np.where(hit[t],2,np.maximum(timer-1,0)));timer=np.where(stock[t+1]>0,timer,0)
            kind=np.where(med[t],35,np.where(hit[t],36,kind));kind=np.where(timer>0,kind,0)
        able=live&(a<35)
        for h in range(4):
            eligible=able&~alone&(p[:,:,HOME]<=tol)&(5*(1-p[:,:,HOME])>=1)&(HOME==h)
            ranked=np.take_along_axis(eligible,pr,axis=2)
            assert np.array_equal(ranked&(np.cumsum(ranked,axis=2)<=10),np.take_along_axis((a==2)&(HOME==h),pr,axis=2))
        # Each unique attempted place has one winner and no duplicated harvest.
        assert int(wins.sum())==int(v.sum()-r['duplicate'].sum())
        for k in (0,32):
            ra,rs,rf=scalar(SEEDS[k],D,B,cell)
            assert np.array_equal(ra,a[:,k]) and np.array_equal(rs,stock[:,k]) and np.array_equal(rf,flags[:,k]),(D,B,cell,k,'scalar')
            n+=1
    return n
if __name__=='__main__':
    n=0
    for D,B in ENVS:
        n+=verify(D,B);print(filename(D,B),'passed',flush=True)
    print('10224 complete ledgers; independent scalar exact',n,flush=True)
