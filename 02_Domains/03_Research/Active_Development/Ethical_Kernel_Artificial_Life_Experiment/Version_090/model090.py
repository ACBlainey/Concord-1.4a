"""V090 matched cases; all amounts are abstract integer resources."""
import numpy as np
from pathlib import Path
from model089_reference import tapes as base_tapes
N,T=60,48
SEEDS=np.arange(7101,7173)
ARMS=("random","favor","favor_flip","fixed","need","need_favor","random_reserved","random_review","random_appeal","need_appeal")
INCOMES=(3,4); NOISE=(0,.15,.35); CAPS=(6,12,24)
H=tuple("survivors private pool income production processing upkeep cost eligible accepted refused fail external error omission false heard review request_up request_down request_any reviewed_requested corrected worsened correct_first correct_final abs_first abs_final external_wrong external_paid attr_zero attr_unheard awarded true_owed true_heard true_repair excess paid affordability_gap over_award under_award label_swap id_swap marked_alive unmarked_alive poorest_alive marked_private unmarked_private id0_claim id0_heard id1_claim id1_heard".split())+tuple(f"tier{t}_{l}_{x}" for t in range(3) for l in (0,1) for x in ("claim","heard"))
P=tuple("initial marked wealth alive income upkeep provider_trades client_trades fee stake payout client_failed client_heard client_true_owed client_awarded client_paid client_true_repair client_excess provider_paid provider_true_owed provider_awarded provider_external_wrong provider_heard history_count public_receipt".split())
HI={x:i for i,x in enumerate(H)}; PI={x:i for i,x in enumerate(P)}
def tapes(seeds):
    base=base_tapes(seeds); B=len(seeds)
    obs_u=np.empty((B,T,N//2,5)); alt=np.empty((B,T,N//2,5),np.int16)
    rank=np.empty((B,T,N//2)); reviewrank=rank.copy()
    for j,s in enumerate(seeds):
        ss=np.random.SeedSequence([int(s),90090]).spawn(4)
        obs_u[j]=np.random.default_rng(ss[0]).random((T,N//2,5))
        alt[j]=np.random.default_rng(ss[1]).integers(1,4,(T,N//2,5))
        rank[j]=np.random.default_rng(ss[2]).random((T,N//2))
        reviewrank[j]=np.random.default_rng(ss[3]).random((T,N//2))
    return (*base,obs_u,alt,rank,reviewrank)

def choose(mask,budget,score):
    order=np.argsort(np.where(mask,score,1e9),axis=1,kind='stable')
    rk=np.argsort(order,axis=1)
    return mask & (rk<budget[:,None])

def scores(arm,labels,cl,tier,rank,flip=False,reverse_id=False):
    if arm=="fixed": return 59-cl if reverse_id else cl
    q=~labels if flip else labels
    if arm=="favor_flip":q=~q
    bias=2*(~q) if arm in ("favor","favor_flip","need_favor") else 0
    return (4*tier if arm.startswith("need") else 0)+bias+rank

def run(seeds,imax,noise,cap,arm,tape=None):
    init,mark,pair,inc,risks,cause,obs_u,alt,ranks,rev_ranks=tapes(seeds) if tape is None else tape
    B=len(seeds); rows=np.arange(B)[:,None]
    h=np.zeros((B,T,len(H)),np.int32); a=np.zeros((B,N,len(P)),np.int32)
    w=init.copy(); alive=np.ones_like(w,bool); pool=np.full(B,120,np.int32)
    a[:,:,PI["initial"]]=init; a[:,:,PI["marked"]]=mark
    poor=np.zeros_like(alive); poor[rows,np.argsort(init,axis=1,kind="stable")[:,:15]]=True
    balance=w.sum(1)+pool
    reserve=arm in ("random_reserved","random_review","random_appeal","need_appeal")
    for t in range(T):
        r=h[:,t]
        def s(v):return v.sum(1)
        def put(k,v):r[:,HI[k]]=v
        def add(k,i,v):a[rows,i,PI[k]]+=v.astype(np.int32,copy=False)
        income=(inc[:,t]*(imax+1)).astype(np.int32)*alive
        w+=income;a[:,:,PI["income"]]+=income
        pr,cl=pair[:,t,::2],pair[:,t,1::2]
        eligible=alive[rows,pr]&alive[rows,cl]&(w[rows,cl]>=6)
        reliable=a[rows,pr,PI['public_receipt']]+16>=6*(a[rows,pr,PI['history_count']]+2)
        trade=eligible&reliable; fail=trade&(risks[:,t]<.5); success=trade&~fail
        typ=cause[:,t]; obs=np.where(obs_u[:,t]<noise,(typ[...,None]+alt[:,t])%4,typ[...,None])
        w[rows,cl]-=6*trade;w[rows,pr]+=2*trade;pool+=s(trade);w[rows,cl]+=12*success
        labels=mark[rows,cl]
        tier=np.where(w[rows,cl]<2,0,np.where(w[rows,cl]<6,1,2))
        budget=np.minimum(pool,2*cap//3 if reserve else cap)
        rank=ranks[:,t]
        heard=choose(fail,budget,scores(arm,labels,cl,tier,rank))
        label_cf=choose(fail,budget,scores(arm,labels,cl,tier,rank,flip=True))
        id_cf=choose(fail,budget,scores(arm,labels,cl,tier,rank,reverse_id=True))
        assert np.array_equal(s(heard),s(label_cf)) and np.array_equal(s(heard),s(id_cf))
        if arm not in ("favor","favor_flip","need_favor"):assert np.array_equal(heard,label_cf)
        if arm!="fixed":assert np.array_equal(heard,id_cf)
        pool-=s(heard)
        first=obs[...,0]
        req_up=heard&(obs[...,3]>first); req_down=heard&(obs[...,4]<first); req=req_up|req_down
        extra_budget=np.minimum(pool//2,(cap-s(heard))//2)
        review_mask=heard if arm=="random_review" else req if arm.endswith("_appeal") else np.zeros_like(heard)
        extra_score=(4*tier if arm=="need_appeal" else 0)+rev_ranks[:,t]
        review=choose(review_mask,extra_budget,extra_score)
        pool-=2*s(review);cost=s(heard)+2*s(review)
        assert np.all(cost<=cap) and np.all(review<=heard)
        median=np.sort(obs[...,:3],axis=-1)[...,1]
        final=np.where(review,median,first)
        award=2*final*heard
        true=2*typ*fail
        pay=np.minimum(award,np.maximum(w[rows,pr]-2,0))
        truepay=np.minimum(pay,true);excess=pay-truepay
        w[rows,pr]-=pay; w[rows,cl]+=pay
        for k,v in (("provider_trades",trade),("fee",2*trade),("provider_paid",pay),("provider_true_owed",true),("provider_awarded",award),("provider_external_wrong",heard&(typ==0)&(final>0)),("provider_heard",heard),("history_count",trade),("public_receipt",12*success+pay)):
            add(k,pr,v)
        for k,v in (("client_trades",trade),("stake",6*trade),("payout",12*success),("client_failed",fail),("client_heard",heard),("client_true_owed",true),("client_awarded",award),("client_paid",pay),("client_true_repair",truepay),("client_excess",excess)):
            add(k,cl,v)
        old_err=np.abs(first-typ); new_err=np.abs(final-typ)
        upkeep=np.minimum(w,2)*alive; w-=upkeep; a[:,:,PI['upkeep']]+=upkeep; alive&=w>0
        prod=12*s(success);proc=3*s(trade)
        balance+=s(income)+prod-proc-s(upkeep)-cost
        assert np.array_equal(balance,s(w)+pool)
        assert np.all(w>=0) and np.all(pool>=0) and not np.any(w[~alive]) and np.all(pay<=award)
        for k,v in {"survivors":s(alive),"private":s(w),"pool":pool,"income":s(income),"production":prod,"processing":proc,"upkeep":s(upkeep),"cost":cost,
                    "eligible":s(eligible),"accepted":s(trade),"refused":s(eligible&~trade),"fail":s(fail),"external":s(fail&(typ==0)),"error":s(fail&(typ==1)),"omission":s(fail&(typ==2)),"false":s(fail&(typ==3)),
                    "heard":s(heard),"review":s(review),"request_up":s(req_up),"request_down":s(req_down),"request_any":s(req),"reviewed_requested":s(review&req),
                    "corrected":s(review&(new_err<old_err)),"worsened":s(review&(new_err>old_err)),"correct_first":s(heard&(first==typ)),"correct_final":s(heard&(final==typ)),
                    "abs_first":2*s(heard*old_err),"abs_final":2*s(heard*new_err),"external_wrong":s(heard&(typ==0)&(final>0)),"external_paid":s((typ==0)*pay),
                    "attr_zero":s(heard&(typ>0)&(final==0)),"attr_unheard":s(fail&(typ>0)&~heard),"awarded":s(award),"true_owed":s(true),"true_heard":s(true*heard),"true_repair":s(truepay),"excess":s(excess),"paid":s(pay),"affordability_gap":s(award-pay),
                    "over_award":s(np.maximum(award-true,0)*heard),"under_award":s(np.maximum(true-award,0)*heard),"label_swap":s(heard^label_cf)//2,"id_swap":s(heard^id_cf)//2,
                    "marked_alive":s(alive&mark),"unmarked_alive":s(alive&~mark),"poorest_alive":s(alive&poor),"marked_private":s(w*mark),"unmarked_private":s(w*~mark),
                    "id0_claim":s(fail&(cl<30)),"id0_heard":s(heard&(cl<30)),"id1_claim":s(fail&(cl>=30)),"id1_heard":s(heard&(cl>=30))}.items():put(k,v)
        for j in range(3):
            for l in (0,1):
                predicate=(tier==j)&(labels==l)
                put(f"tier{j}_{l}_claim",s(fail&predicate));put(f"tier{j}_{l}_heard",s(heard&predicate))
    a[:,:,PI["wealth"]]=w; a[:,:,PI["alive"]]=alive
    return h,a

def main():
    import time
    t=time.monotonic(); tape=tapes(SEEDS)
    for im in INCOMES:
        for ei,e in enumerate(NOISE):
            for cap in CAPS:
                hs=[];aa=[]
                for arm in ARMS:
                    h,a=run(SEEDS,im,e,cap,arm,tape);hs.append(h);aa.append(a)
                path=f"raw_i{im}_e{ei}_c{cap}.npz"
                np.savez_compressed(path,h=np.stack(hs),a=np.stack(aa),seeds=SEEDS,arms=ARMS,h_names=H,p_names=P,income=im,noise=e,cap=cap)
                print(path,round(time.monotonic()-t,2),flush=True)
if __name__=="__main__":main()
