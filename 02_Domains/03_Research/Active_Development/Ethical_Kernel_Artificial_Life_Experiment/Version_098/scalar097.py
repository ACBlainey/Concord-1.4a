from ecology097 import *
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
