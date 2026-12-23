from model096 import *
def scalar(seed,D,B,cell):
    m,L,E,J=cell;d=tape(seed);stock=list(map(int,d['initial']));logs=[stock.copy()];loga=[]
    q={'consent25':.25,'consent50':.5,'consent100':1.}.get(m,0)
    p,actual=conditions({k:v[None] for k,v in d.items()},D,B);p=p[0];actual=actual[0]
    for t in range(T):
        # Build per-edge sets separately from masks
        reports=[{s for s in range(8) if bool(int(actual[max(0,t-L),e])&(1<<s)) != bool(d['flips'][t,e,s]<E)} for e in range(4)]
        release=[{s for s in range(8) if d['consent'][t,e,s]<q} for e in range(4)]
        a=[0]*N;regular=[0]*4;order=list(map(int,d['priority'][t]))
        for i in order:
            h=i//16
            if stock[i]>0 and not d['alone'][t,i] and p[t,h]<=TOL[d['tol'][t,i]] and 5*(1-p[t,h])>=1 and regular[h]<10:
                a[i]=2;regular[h]+=1
        claims=[[set(),set()] for e in range(4)]
        for phase in range(2 if q else 1):
            for i in order:
                if m=='none' or stock[i]<=J or a[i] or d['alone'][t,i] or not d['travel'][t,i]:continue
                h=i//16;options=[]
                for e,side in [((h-1)%4,1),(h,0)]:
                    owned=set(range(0,4) if side==0 else range(4,8))
                    available=reports[e]-(claims[e][side] if m=='overlap' else claims[e][0]|claims[e][1])
                    if phase:available&=release[e]-owned
                    elif m not in ('pooled','overlap'):available&=owned
                    if available:options.append((e,side,available))
                if not options:continue
                e,side,avail=max(options,key=lambda z:(len(z[2]),-z[0]))
                s=next(int(slot) for slot in d['slotrank'][t,e,side] if slot in avail)
                a[i]=3+8*e+s;claims[e][side].add(s)
        new=[]
        for i in range(N):
            if not stock[i]:new.append(0);continue
            if not a[i]:a[i]=1
            code=a[i];h=i//16
            if code==1:gain=int(d['private'][t,i])
            elif code==2:gain=5*int(d['draw'][t,i]>=p[t,h])
            else:
                e,s=divmod(code-3,8);side=int(h!=e);duplicate=s in claims[e][1-side]
                win=not duplicate or d['winner'][t,e,s]==side
                gain=5*int(win and bool(int(actual[t,e])&(1<<s)) and d['draw'][t,i]>=.1)
            new.append(max(stock[i]+gain-J*int(code>=3)-2,0))
        stock=new;logs.append(stock.copy());loga.append(a)
    return np.array(loga),np.array(logs)
def reconstruct(a,d,p,actual,L,E,J):
    """Independent physical reservation/arrival ledger; shapes [time,seed,founder]."""
    t,s,n=np.indices(a.shape);visitor=a>=3;code=np.maximum(a.astype(int)-3,0);edge=code//8;slot=code%8;side=(HOME!=edge).astype(int)
    counts=np.zeros((*a.shape[:2],4,8,2),np.uint8)
    np.add.at(counts,(t[visitor],s[visitor],edge[visitor],slot[visitor],side[visitor]),1)
    assert np.all(counts<=1)
    dup=visitor&(counts[t,s,edge,slot,1-side]>0)
    wins=visitor&(~dup|(d['winner'].transpose(1,0,2,3)[t,s,edge,slot]==side))
    active=(actual[t,s,edge]&(1<<slot))!=0
    report=actual[np.maximum(0,np.arange(T)-L)]^((d['flips'].transpose(1,0,2,3)<E)*BITS).sum(axis=-1).astype(np.uint16)
    shown=(report[t,s,edge]&(1<<slot))!=0
    gain=5*((a==2)&(d['draw'].transpose(1,0,2)>=p[:,:,HOME]))+5*(wins&active&(d['draw'].transpose(1,0,2)>=.1))+(a==1)*d['private'].transpose(1,0,2)
    return dict(visitor=visitor,edge=edge,slot=slot,side=side,counts=counts,dup=dup,wins=wins,active=active,report=report,shown=shown,gain=gain)
def verify(D,B):
    d=stacked();p,actual=conditions(d,D,B);p=p.transpose(1,0,2);actual=actual.transpose(1,0,2)
    pr=d['priority'].transpose(1,0,2);tol=TOL[d['tol'].transpose(1,0,2)];alone=d['alone'].transpose(1,0,2);willing=d['travel'].transpose(1,0,2)
    with np.load(filename(D,B)) as z:
        aa=z['actions'];ww=z['stocks'].astype(np.int32);assert np.array_equal(z['cells'],np.array(CELLS)) and np.array_equal(z['seeds'],SEEDS)
    n=0
    for j,cell in enumerate(CELLS):
        m,L,E,J=cell;a=aa[:,j];stock=ww[:,j];live=stock[:-1]>0
        assert np.array_equal(a>0,live) and np.all(a<=34) and np.array_equal(stock[0],d['initial'])
        rec=reconstruct(a,d,p,actual,L,E,J)
        v,e,sl,side,counts,dup,wins,active,report,shown,gain=[rec[k] for k in ('visitor','edge','slot','side','counts','dup','wins','active','report','shown','gain')]
        assert not np.any(v&(~np.isin((HOME-e)%4,[0,1])|alone|~willing|(stock[:-1]<=J)|~shown))
        if m=='none':assert not v.any()
        if m!='overlap':assert not dup.any()
        owned=((sl<4)&(side==0))|((sl>=4)&(side==1))
        if m=='separation':assert not np.any(v&~owned)
        q={'consent25':.25,'consent50':.5,'consent100':1.}.get(m,0)
        if q:
            ti,si,_=np.indices(a.shape);release=d['consent'].transpose(1,0,2,3)[ti,si,e,sl]<q
            assert not np.any(v&~owned&~release)
            # No eligible borrower or denied candidate has an unclaimed owner entitlement remaining
            # after phase one; reconstruct owner claims only, not the other side's borrowed claims.
            ownclaim=counts[:,:,:,0:4,0];otherown=counts[:,:,:,4:8,1]
            owner0=((ownclaim>0)*BITS[:4]).sum(axis=-1);owner1=((otherown>0)*BITS[4:]).sum(axis=-1)
            potential=(report&15&(255^owner0))[:,:,HOME]!=0
            potential|=(report&240&(255^owner1))[:,:,(HOME-1)%4]!=0
            eligible=live&(a!=2)&~alone&willing&(stock[:-1]>J)
            assert not np.any(eligible&~(v&owned)&potential)
        for h in range(4):
            local=(a==2)&(HOME==h)
            eligible=live&~alone&(p[:,:,HOME]<=tol)&(5*(1-p[:,:,HOME])>=1)&(HOME==h)
            ranked=np.take_along_axis(eligible,pr,axis=2)
            assert np.array_equal(ranked&(np.cumsum(ranked,axis=2)<=10),np.take_along_axis(local,pr,axis=2))
        pre=stock[:-1]+gain-J*v;assert np.all(pre>=0) and np.array_equal(np.maximum(pre-2*live,0),stock[1:])
        # Every double claim yields exactly one arbitration winner, including when inactive;
        # no more than one potential harvest per labeled physical place.
        assert int(wins.sum())==int((counts.sum(axis=-1)>0).sum())
        for k in (0,32):
            aa_ref,ss_ref=scalar(SEEDS[k],D,B,cell)
            assert np.array_equal(aa_ref,a[:,k]) and np.array_equal(ss_ref,stock[:,k]),(D,B,cell,k,'scalar')
            n+=1
    return n
if __name__=='__main__':
    n=0
    for D,B in ENVS:
        n+=verify(D,B);print(filename(D,B),'passed',flush=True)
    print('11712 complete ledgers; independent scalar exact',n,flush=True)
