"""Independent scalar adjudication replay, accounting and controls."""
import glob,hashlib,sys
import numpy as np
from model090 import H,P,HI,PI,ARMS,NOISE,CAPS,INCOMES,SEEDS,tapes,run

def scalar(seed,im,e,cap,arm):
    init,mark,pair,inc,risks,cause,ou,alt,ranks,rranks=[x[0] for x in tapes([seed])]
    w=list(map(int,init)); mark=list(map(bool,mark)); alive=[True]*60; pool=120
    poor=set(sorted(range(60),key=lambda i:(w[i],i))[:15])
    ledger=[dict.fromkeys(P,0) for _ in range(60)]
    for i in range(60):ledger[i].update(initial=w[i],marked=int(mark[i]))
    history=[]
    for t in range(48):
        v=dict.fromkeys(H,0);cases=[]
        for i in range(60):
            val=int(inc[t,i]*(im+1)) if alive[i] else 0
            w[i]+=val;ledger[i]["income"]+=val;v["income"]+=val
        for k in range(30):
            i,j=map(int,pair[t,2*k:2*k+2])
            if not(alive[i] and alive[j] and w[j]>=6):continue
            v["eligible"]+=1
            prov,cli=ledger[i],ledger[j]
            if prov["public_receipt"]+16<6*(prov["history_count"]+2):v["refused"]+=1;continue
            v["accepted"]+=1; v["processing"]+=3
            prov["provider_trades"]+=1; prov["fee"]+=2; prov["history_count"]+=1
            cli["client_trades"]+=1;cli["stake"]+=6
            w[j]-=6;w[i]+=2;pool+=1
            if risks[t,k]>=.5:
                w[j]+=12;v["production"]+=12;cli["payout"]+=12;prov["public_receipt"]+=12;continue
            c=int(cause[t,k]);v["fail"]+=1;v[("external","error","omission","false")[c]]+=1
            tier=0 if w[j]<2 else 1 if w[j]<6 else 2
            l=int(mark[j]);v[f"tier{tier}_{l}_claim"]+=1;v[f"id{int(j>=30)}_claim"]+=1
            cli["client_failed"]+=1;cli["client_true_owed"]+=2*c;prov["provider_true_owed"]+=2*c;v["true_owed"]+=2*c
            ob=[(c+int(alt[t,k,z]))%4 if ou[t,k,z]<e else c for z in range(5)]
            cases.append((k,i,j,c,tier,l,ob))
        reserve=arm in ("random_reserved","random_review","random_appeal","need_appeal")
        limit=min(pool,2*cap//3 if reserve else cap)
        def key(record,flip=False,rev=False):
            k,i,j,c,tier,l,ob=record
            if arm=="fixed":return (59-j if rev else j,)
            fav=(1-l) if arm!="favor_flip" else l
            if flip:fav=1-fav
            return (tier if arm.startswith("need") else 0,fav if arm in ("favor","favor_flip","need_favor") else 0,ranks[t,k])
        heard=sorted(cases,key=key)[:limit]; hset={x[0] for x in heard}
        flipped={x[0] for x in sorted(cases,key=lambda x:key(x,flip=True))[:limit]}
        rev={x[0] for x in sorted(cases,key=lambda x:key(x,rev=True))[:limit]}
        v["label_swap"]=len(hset-flipped);v["id_swap"]=len(hset-rev)
        v["heard"]=len(heard); pool-=len(heard); v["cost"]+=len(heard)
        reqs=set()
        for k,i,j,c,tier,l,ob in heard:
            up=ob[3]>ob[0];down=ob[4]<ob[0];v["request_up"]+=up;v["request_down"]+=down
            if up or down:reqs.add(k)
        v["request_any"]=len(reqs)
        if arm=="random_review":eligible_review=heard
        elif arm.endswith("_appeal"):eligible_review=[x for x in heard if x[0] in reqs]
        else:eligible_review=[]
        extra=sorted(eligible_review,key=lambda x:(x[4] if arm=="need_appeal" else 0,rranks[t,x[0]]))[:min(pool//2,(cap-len(heard))//2)]
        reviewed={x[0] for x in extra};pool-=2*len(extra);v["cost"]+=2*len(extra)
        v["review"]=len(extra);v["reviewed_requested"]=len(reviewed&reqs)
        for k,i,j,c,tier,l,ob in cases:
            if k not in hset:
                v["attr_unheard"]+=int(c>0);continue
            v[f"tier{tier}_{l}_heard"]+=1;v[f"id{int(j>=30)}_heard"]+=1
            first=ob[0];result=sorted(ob[:3])[1] if k in reviewed else first
            ve=abs(result-c); old=abs(first-c)
            if k in reviewed:v["corrected"]+=int(ve<old);v["worsened"]+=int(ve>old)
            v["correct_first"]+=int(first==c);v["correct_final"]+=int(result==c);v["abs_first"]+=2*old;v["abs_final"]+=2*ve
            liability=2*c;award=result*2;pay=min(award,max(0,w[i]-2));true=min(pay,liability);excess=pay-true
            w[i]-=pay;w[j]+=pay
            v["external_wrong"]+=int(c==0 and result>0);v["external_paid"]+=pay if c==0 else 0
            v["attr_zero"]+=int(c>0 and result==0);v["awarded"]+=award;v["true_heard"]+=liability;v["true_repair"]+=true
            v["excess"]+=excess;v["paid"]+=pay;v["affordability_gap"]+=award-pay
            v["over_award"]+=max(0,award-liability);v["under_award"]+=max(0,liability-award)
            p=ledger[i];cl=ledger[j]
            p["provider_paid"]+=pay;p["provider_awarded"]+=award;p["provider_external_wrong"]+=int(c==0 and result>0);p["provider_heard"]+=1;p["public_receipt"]+=pay
            cl["client_heard"]+=1;cl["client_awarded"]+=award;cl["client_paid"]+=pay;cl["client_true_repair"]+=true;cl["client_excess"]+=excess
        for i in range(60):
            pay=min(2,w[i]) if alive[i] else 0
            w[i]-=pay;ledger[i]["upkeep"]+=pay;v["upkeep"]+=pay
            if w[i]==0:alive[i]=False
        v.update(survivors=sum(alive),private=sum(w),pool=pool,marked_alive=sum(alive[i] for i in range(60) if mark[i]),unmarked_alive=sum(alive[i] for i in range(60) if not mark[i]),poorest_alive=sum(alive[i] for i in poor),marked_private=sum(w[i] for i in range(60) if mark[i]),unmarked_private=sum(w[i] for i in range(60) if not mark[i]))
        history.append([v[x] for x in H])
    for i in range(60):ledger[i].update(wealth=w[i],alive=int(alive[i]))
    return np.array(history),np.array([[x[k] for k in P] for x in ledger])

def validate():
    # parent tapes: exact bytes of immutable reference, plus actual parent generator comparison.
    sys.path.insert(0,"../v089")
    from model089 import tapes as parent
    seeds=[7070,7101,7172,*range(7200,7212)]
    original=parent(seeds)
    for old,new in zip(original,tapes(seeds)[:6]):assert np.array_equal(old,new)
    assert open("model089_reference.py","rb").read()==open("../v089/model089.py","rb").read()
    print("15 parent tape bridges, six independent arrays each; reference exact.",flush=True)
    trajectories=independent=exact_control=0
    for file in sorted(glob.glob("raw_*.npz")):
        with np.load(file) as z:
            h,a=z["h"],z["a"];im,e,c=int(z["income"]),float(z["noise"]),int(z["cap"])
        assert h.shape==(10,72,48,len(H));assert a.shape==(10,72,60,len(P))
        assert np.all(h>=0) and np.all(a>=0)
        def s(k):return h[...,HI[k]].sum(-1)
        def f(k):return h[...,-1,HI[k]]
        def t(k):return h[...,HI[k]]
        def A(k):return a[...,PI[k]].sum(-1)
        assert np.array_equal(A("initial")[...,None]+120+np.cumsum(t("income")+t("production")-t("processing")-t("upkeep")-t("cost"),axis=-1),t("private")+t("pool"))
        assert np.array_equal(A("wealth"),f("private")) and np.array_equal(A("alive"),f("survivors"))
        assert np.array_equal(t("cost"),t("heard")+2*t("review")) and np.all(t("cost")<=c)
        assert np.array_equal(t("eligible"),t("accepted")+t("refused"))
        assert np.array_equal(t("fail"),t("external")+t("error")+t("omission")+t("false"))
        assert np.all(t("review")<=t("heard")) and np.all(t("heard")<=t("fail"))
        assert np.array_equal(t("true_owed"),2*t("error")+4*t("omission")+6*t("false"))
        assert np.array_equal(t("paid"),t("true_repair")+t("excess")) and np.all(t("true_repair")<=t("true_heard"))
        assert np.array_equal(t("awarded"),t("affordability_gap")+t("paid"))
        assert np.array_equal(t("awarded"),t("true_heard")+t("over_award")-t("under_award"))
        assert np.array_equal(t("abs_final"),t("over_award")+t("under_award"))
        for x,y in (("income","income"),("upkeep","upkeep"),("accepted","client_trades"),("production","payout"),("fail","client_failed"),("heard","client_heard"),("true_owed","client_true_owed"),("paid","client_paid"),("true_repair","client_true_repair"),("excess","client_excess"),("awarded","client_awarded"),("external_wrong","provider_external_wrong"),("paid","provider_paid"),("true_owed","provider_true_owed"),("awarded","provider_awarded"),("heard","provider_heard")):
            assert np.array_equal(s(x),A(y)),(x,y)
        assert np.array_equal(s("production")+s("paid"),A("public_receipt"))
        assert np.array_equal(a[...,PI["wealth"]],a[...,PI["initial"]]+a[...,PI["income"]]+a[...,PI["fee"]]-a[...,PI["stake"]]+a[...,PI["payout"]]+a[...,PI["client_paid"]]-a[...,PI["provider_paid"]]-a[...,PI["upkeep"]])
        assert np.array_equal(t("fail"),sum(t(f"tier{j}_{l}_claim") for j in range(3) for l in (0,1)))
        assert np.array_equal(t("heard"),sum(t(f"tier{j}_{l}_heard") for j in range(3) for l in (0,1)))
        assert np.array_equal(t("fail"),t("id0_claim")+t("id1_claim"))
        assert np.array_equal(t("heard"),t("id0_heard")+t("id1_heard"))
        assert np.all(t("label_swap")[[i for i,arm in enumerate(ARMS) if arm not in ("favor","favor_flip","need_favor")]]==0)
        assert np.all(t("id_swap")[[i for i,arm in enumerate(ARMS) if arm!="fixed"]]==0)
        if e==0:
            x,y=ARMS.index("random_appeal"),ARMS.index("random_reserved")
            assert np.array_equal(h[x],h[y]) and np.array_equal(a[x],a[y]);exact_control+=72
            assert np.all(t("abs_final")==0) and np.all(t("excess")==0) and np.all(t("request_any")==0)
        for i,arm in enumerate(ARMS):
            for j in (0,71):
                x,y=scalar(int(SEEDS[j]),im,e,c,arm)
                assert np.array_equal(x,h[i,j]),(file,arm,j,"history",np.argwhere(x!=h[i,j])[:5])
                assert np.array_equal(y,a[i,j]),(file,arm,j,"ledger",np.argwhere(y!=a[i,j])[:5])
                independent+=1
        trajectories+=720;print(file,"passed",flush=True)
    print("Full ledger checks",trajectories,"independent scalar exact",independent,"e0 pairs",exact_control,flush=True)
if __name__=="__main__":validate()
