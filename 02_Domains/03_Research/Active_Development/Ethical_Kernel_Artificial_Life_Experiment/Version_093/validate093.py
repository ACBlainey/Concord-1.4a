"""Independent scalar reference plus complete resource, quota, permission checks."""
import numpy as np
from pathlib import Path
from model093 import *
def scalar(seed,env,C,S,Q):
    d=tape(seed); pc,shared_safe=ENVS[env]
    stock=[int(x) for x in d['initial']]
    for h in range(4):
        ordered=[int(a) for a in d['priority'][0] if a//16==h]
        for i,a in enumerate(ordered): stock[a]-=5*S//16+int(i<5*S%16)
    allstocks=[stock.copy()]; allactions=[]
    for t in range(T):
        b=t//4
        ps=[float(RISK[d['shared'][b] if d['common'][b]<pc else d['regional'][b,h]]) for h in range(4)]
        act=[0]*N; local=[0]*4; visit=[0]*4; safe=[0]*4
        for a in map(int,d['priority'][t+1]):
            h=a//16
            if stock[a]>0 and not d['alone'][t,a] and ps[h]<=TOL[d['tol'][t,a]] and 5*(1-ps[h])>=1.5 and local[h]<12:
                act[a]=3;local[h]+=1
        for a in map(int,d['priority'][t+1]):
            if stock[a]==0 or act[a]:continue
            h=a//16; opts=[(1.5,1)]
            sp=ps[h] if shared_safe else .10
            if safe[h]<S:opts.append((3*(1-sp),2))
            if not d['alone'][t,a] and d['willing'][t,a] and stock[a]>C:
                for g in range(4):
                    if (h-g)%4 in (1,3) and ps[g]<=TOL[d['tol'][t,a]] and local[g]+visit[g]<12 and visit[g]<Q:
                        opts.append((5*(1-ps[g])-C,4+g))
            value,code=max(opts,key=lambda x:(x[0],-x[1]));act[a]=code
            if code==2:safe[h]+=1
            if code>=4:visit[code-4]+=1
        nxt=[]
        for a,code in enumerate(act):
            h=a//16
            if code==0:nxt.append(0);continue
            if code==1: gain=int(d['draw_private'][t,a])
            elif code==2: gain=3*int(d['draw_safe'][t,a]>=(ps[h] if shared_safe else .10))
            else:gain=5*int(d['draw_group'][t,a]>=ps[h if code==3 else code-4])
            nxt.append(max(0,stock[a]+gain-C*int(code>=4)-2))
        stock=nxt;allstocks.append(stock.copy());allactions.append(act)
    return np.array(allactions),np.array(allstocks)
def stacked():
    ts=[tape(s) for s in SEEDS]
    return {k:np.stack([t[k] for t in ts]) for k in ts[0]}
def inspect(env,C,file):
    d=stacked(); ps=risk(d,env).transpose(1,0,2); sp=ps if ENVS[env][1] else np.full_like(ps,.10)
    with np.load(file) as raw:
        a=raw['actions']; w=raw['stocks'].astype(np.int32); assert np.array_equal(raw['cells'],CELLS) and np.array_equal(raw['seeds'],SEEDS)
    assert a.shape==(T,16,72,N) and w.shape==(T+1,16,72,N)
    checks=0
    for j,(S,Q) in enumerate(CELLS):
        act=a[:,j]; stock=w[:,j]; live=stock[:-1]>0
        assert np.array_equal(act>0,live);assert np.all(act<=7)
        assert np.all(stock[0]>0)
        # Verify the cost schedule for each seed and region from the independent tape.
        expected=d['initial'].copy()
        for k in range(72):
            for h in range(4):
                order=[i for i in d['priority'][k,0] if i//16==h]
                expected[k,order]-=np.array([5*S//16+int(i<5*S%16) for i in range(16)])
        assert np.array_equal(stock[0],expected)
        for h in range(4):
            residents=(act[:,:,HOME==h]==3).sum(axis=2)
            arrivals=(act==4+h).sum(axis=2)
            assert np.all(residents+arrivals<=12) and np.all(arrivals<=Q)
            assert np.all((act[:,:,HOME==h]==2).sum(axis=2)<=S)
            eligible=(live[:,:,HOME==h]&~d['alone'].transpose(1,0,2)[:,:,HOME==h]&(ps[:,:,h,None]<=TOL[d['tol'].transpose(1,0,2)[:,:,HOME==h]])&(5*(1-ps[:,:,h,None])>=1.5))
            assert np.array_equal(residents,np.minimum(12,eligible.sum(axis=2)))
            # Independent residents get first call; verify exact rank winners, not merely count.
            pr=d['priority'][:,1:].transpose(1,0,2)
            full=np.zeros_like(live);full[:,:,HOME==h]=eligible
            ranked=np.take_along_axis(full,pr,axis=2)
            winners=ranked&(np.cumsum(ranked,axis=2)<=12)
            got=(act==3)&(HOME==h)
            assert np.array_equal(np.take_along_axis(got,pr,axis=2),winners)
        visitor=act>=4; group=act>=3
        target=np.where(visitor,act.astype(int)-4,HOME)
        gp=np.take_along_axis(ps,target,axis=2)
        assert not np.any(group&d['alone'].transpose(1,0,2))
        assert not np.any(group&(gp>TOL[d['tol'].transpose(1,0,2)]))
        assert not np.any(visitor&(~d['willing'].transpose(1,0,2)|(stock[:-1]<=C)|~np.isin((HOME-target)%4,[1,3])))
        assert not np.any(visitor&(5*(1-gp)-C<=1.5))
        assert not np.any((act==2)&(3*(1-sp[:,:,HOME])<=1.5))
        gross=5*(group&(d['draw_group'].transpose(1,0,2)>=gp))+3*((act==2)&(d['draw_safe'].transpose(1,0,2)>=sp[:,:,HOME]))+(act==1)*d['draw_private'].transpose(1,0,2)
        pre=stock[:-1]+gross-C*visitor
        assert np.all(pre>=0); assert np.array_equal(stock[1:],np.maximum(0,pre-2*live))
        for k in (0,48):
            sa,sw=scalar(SEEDS[k],env,C,S,Q)
            assert np.array_equal(sa,act[:,k]),(env,C,S,Q,k,'actions')
            assert np.array_equal(sw,stock[:,k]),(env,C,S,Q,k,'stocks')
            checks+=1
    return checks
if __name__=='__main__':
    n=0
    for env in ENVS:
        for c in (1,2):
            f=f'raw_{env}_c{c}.npz'
            n+=inspect(env,c,f)
            print(f,'passed',flush=True)
    print('9216 complete ledgers; independent scalar exact',n,flush=True)
