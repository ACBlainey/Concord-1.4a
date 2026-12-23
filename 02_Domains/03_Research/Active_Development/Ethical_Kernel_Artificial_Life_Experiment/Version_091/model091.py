"""Abstract resource-support model. Integer resource ledger; no value/fitness bonus."""
import numpy as np
N,T=60,48
SEEDS=np.arange(7201,7273); MS=(5,9); PS=(0.,.5,1.); DS=(0,1,2,4)
ARMS=("independent","pool_no_aid","productive_only","possible_recovery","universal_need","universal_random","universal_emergency")
GROUPS=("stable","temp_recoverable","temp_nonrecoverable","persistent")
FIELDS=tuple("alive private active harvest gifts grants upkeep unmet_upkeep need4 request4 denied_policy budget_unmet target_gap declined grant_events".split())
H=tuple("alive private pool active harvest gifts grants upkeep unmet_upkeep admin need4 request4 denied_policy budget_unmet target_gap declined grant_events recovery_reached".split())+tuple(f"{g}_{k}" for g in GROUPS for k in FIELDS)
P=tuple("initial kind donor optin planned recovery_round wealth alive life_ticks active_ticks harvest gifts grants upkeep unmet_upkeep need4 request4 denied_policy budget_unmet target_gap declined grant_events recovery_reached produced_after".split())
HI={k:i for i,k in enumerate(H)};PI={k:i for i,k in enumerate(P)}
def tapes(seeds):
    B=len(seeds)
    init=np.empty((B,N),np.int32);kind=np.empty((B,N),np.int16);donor=np.zeros((B,N),bool);opt=np.zeros((B,N),bool)
    ru=np.empty((B,N));rt=np.empty((B,N),np.int16);hu=np.empty((B,T,N));rank=np.empty((B,T,N))
    for j,seed in enumerate(seeds):
        s=[np.random.default_rng(x) for x in np.random.SeedSequence(int(seed)).spawn(8)]
        init[j]=s[0].integers(6,19,N)
        indices=s[1].permutation(N);kind[j,indices[:30]]=0;kind[j,indices[30:45]]=1;kind[j,indices[45:]]=2
        donor[j,s[2].permutation(N)[:45]]=True;opt[j,s[3].permutation(N)[:57]]=True
        ru[j]=s[4].random(N);rt[j]=s[5].integers(12,32,N);hu[j]=s[6].random((T,N));rank[j]=s[7].random((T,N))
    return init,kind,donor,opt,ru,rt,hu,rank

def eligible(arm,kind,active,alive):
    if arm in ("independent","pool_no_aid"):return np.zeros_like(alive)
    if arm=="productive_only":return active
    if arm=="possible_recovery":return alive&(kind!=2)
    return alive.copy()

def grant_amounts(w,dem,budget,rank,target,random_policy):
    # fund one fully ordered request at a time, or progressively fill minimum wealth.
    amounts=np.zeros_like(w)
    if random_policy:
        order=np.argsort(rank,axis=1); sd=np.take_along_axis(dem,order,axis=1); prior=np.cumsum(sd,axis=1)-sd
        sorted_paid=np.minimum(sd,np.maximum(0,budget[:,None]-prior))
        np.put_along_axis(amounts,order,sorted_paid,axis=1)
    else:
        remaining=budget.copy()
        order=np.argsort(rank,axis=1); inv=np.argsort(order,axis=1)
        for level in range(target):
            subset=(dem>amounts)&(w+amounts==level)
            in_order=np.take_along_axis(subset,order,axis=1)
            alloc=in_order&(np.cumsum(in_order,axis=1)<=remaining[:,None])
            add=np.take_along_axis(alloc,inv,axis=1)
            amounts+=add; remaining-=add.sum(1)
    assert np.all(amounts<=dem) and np.all(amounts.sum(1)<=budget)
    return amounts

def run(seeds,M,p,d,arm,tape=None):
    init,kind,donor,opt,ru,rt,hu,rank=tapes(seeds) if tape is None else tape
    B=len(seeds); h=np.zeros((B,T,len(H)),np.int32);a=np.zeros((B,N,len(P)),np.int32)
    w=init.copy();alive=np.ones_like(w,bool);pool=np.full(B,120,np.int32)
    planned=(kind==1)&(ru<p);groups=(kind==0,planned,(kind==1)&~planned,kind==2)
    a[:,:,PI["initial"]]=init;a[:,:,PI["kind"]]=kind;a[:,:,PI["donor"]]=donor;a[:,:,PI["optin"]]=opt
    a[:,:,PI["planned"]]=planned;a[:,:,PI["recovery_round"]]=rt
    balance=w.sum(1)+pool;target=3 if arm=="universal_emergency" else 4
    for t in range(T):
        recovered=alive&planned&(rt==t)
        active=alive&((kind==0)|(planned&(rt<=t)))
        harvest=(hu[:,t]*(M+1)).astype(np.int32)*active
        assert not np.any(harvest[kind==2])
        w+=harvest
        gifts=np.minimum(d,np.maximum(0,w-8))*alive*donor if arm!="independent" else np.zeros_like(w)
        w-=gifts;pool+=gifts.sum(1);assert np.all(w[gifts>0]>=8)
        need4=np.maximum(4-w,0)*alive;request4=need4*opt
        elig=eligible(arm,kind,active,alive)
        if arm.startswith("universal"):
            # counterfactual category label rotation at fixed need, alive and consent.
            assert np.array_equal(elig,eligible(arm,(kind+1)%3,active,alive))
        declared=np.maximum(target-w,0)*elig*opt
        denied=request4*~elig;target_gap=request4*elig-declared
        fund=np.where((declared.sum(1)>0)&(pool>=2),pool-1,0)
        grants=grant_amounts(w,declared,fund,rank[:,t],target,arm=="universal_random")
        admin=(grants.sum(1)>0).astype(np.int32);pool-=grants.sum(1)+admin;w+=grants
        unserved=declared-grants;declined=need4-request4
        assert np.array_equal(request4,denied+target_gap+unserved+grants)
        assert np.all(grants[~(alive&opt&elig)]==0)
        upkeep=np.minimum(w,2)*alive;unmet=2*alive-upkeep;w-=upkeep;alive&=w>0
        balance+=harvest.sum(1)-upkeep.sum(1)-admin;assert np.array_equal(balance,w.sum(1)+pool)
        assert np.all(w>=0) and np.all(pool>=0) and not np.any(w[~alive])
        data=dict(alive=alive,private=w,active=active,harvest=harvest,gifts=gifts,grants=grants,upkeep=upkeep,unmet_upkeep=unmet,need4=need4,request4=request4,denied_policy=denied,budget_unmet=unserved,target_gap=target_gap,declined=declined,grant_events=grants>0)
        for k,z in data.items():h[:,t,HI[k]]=z.sum(1)
        for g,mask in zip(GROUPS,groups):
            for k,z in data.items():h[:,t,HI[g+"_"+k]]=(z*mask).sum(1)
        h[:,t,HI["pool"]]=pool;h[:,t,HI["admin"]]=admin;h[:,t,HI["recovery_reached"]]=recovered.sum(1)
        for k in ("harvest","gifts","grants","upkeep","unmet_upkeep","need4","request4","denied_policy","budget_unmet","target_gap","declined","grant_events"):
            a[:,:,PI[k]]+=data[k]
        a[:,:,PI["life_ticks"]]+=alive;a[:,:,PI["active_ticks"]]+=active;a[:,:,PI["recovery_reached"]]+=recovered
        a[:,:,PI["produced_after"]]|=(harvest>0)&planned
    a[:,:,PI["wealth"]]=w;a[:,:,PI["alive"]]=alive
    return h,a
def main():
    import time
    start=time.monotonic();tape=tapes(SEEDS)
    for M in MS:
        for j,p in enumerate(PS):
            for d in DS:
                hs=[];aa=[]
                for arm in ARMS:
                    h,a=run(SEEDS,M,p,d,arm,tape);hs.append(h);aa.append(a)
                name=f"raw_m{M}_p{j}_d{d}.npz"
                np.savez_compressed(name,h=np.stack(hs),a=np.stack(aa),seeds=SEEDS,arms=ARMS,h_names=H,p_names=P,M=M,p=p,d=d)
                print(name,round(time.monotonic()-start,2),flush=True)
if __name__=="__main__":main()
