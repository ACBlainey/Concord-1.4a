"""Scalar replay and independent resource/eligibility ledger verification."""
import glob
import numpy as np
from model091 import H,P,HI,PI,GROUPS,FIELDS,ARMS,SEEDS,tapes

def scalar(seed,M,p,d,arm):
    init,kind,don,opt,ru,rt,hu,ranks=[x[0] for x in tapes([seed])]
    w=list(map(int,init));kind=list(map(int,kind));don=list(map(bool,don));opt=list(map(bool,opt));rt=list(map(int,rt));universe=list(range(60))
    planned=[kind[i]==1 and ru[i]<p for i in universe];groups=[0 if kind[i]==0 else 1 if planned[i] else 2 if kind[i]==1 else 3 for i in universe]
    pool=120;alive=[True]*60;led=[dict.fromkeys(P,0) for _ in universe];history=[]
    target=3 if arm=="universal_emergency" else 4
    for i in universe:led[i].update(initial=w[i],kind=kind[i],donor=int(don[i]),optin=int(opt[i]),planned=int(planned[i]),recovery_round=rt[i])
    for t in range(48):
        r=dict.fromkeys(H,0);vals=[dict.fromkeys(FIELDS,0) for _ in universe];demand=[0]*60
        for i in universe:
            v=vals[i];active=alive[i] and (kind[i]==0 or (planned[i] and t>=rt[i]));v["active"]=int(active)
            harvest=int(hu[t,i]*(M+1)) if active else 0;w[i]+=harvest;v["harvest"]=harvest
            gift=min(d,max(w[i]-8,0)) if alive[i] and don[i] and arm!="independent" else 0
            w[i]-=gift;pool+=gift;v["gifts"]=gift
            need=max(4-w[i],0) if alive[i] else 0;request=need if opt[i] else 0
            may=alive[i] and ((arm=="productive_only" and active) or (arm=="possible_recovery" and kind[i]!=2) or arm.startswith("universal"))
            actual=max(target-w[i],0) if may and opt[i] else 0
            demand[i]=actual;v["need4"]=need;v["request4"]=request;v["declined"]=need-request;v["denied_policy"]=request if not may else 0;v["target_gap"]=request-actual if may else 0
            reached=alive[i] and planned[i] and t==rt[i]
            r["recovery_reached"]+=int(reached);led[i]["recovery_reached"]+=int(reached)
            if planned[i] and harvest>0:led[i]["produced_after"]=1
        paid=[0]*60
        available=max(0,pool-1) if sum(demand)>0 and pool>=2 else 0
        if arm=="universal_random":
            for i in sorted(universe,key=lambda j:ranks[t,j]):
                x=min(demand[i],available);paid[i]=x;available-=x;w[i]+=x
        else:
            while available>0:
                candidates=[i for i in universe if paid[i]<demand[i]]
                if not candidates:break
                i=min(candidates,key=lambda j:(w[j],ranks[t,j]));paid[i]+=1;w[i]+=1;available-=1
        admin=int(sum(paid)>0);pool-=sum(paid)+admin;r["pool"]=pool;r["admin"]=admin
        for i in universe:
            v=vals[i];v["grants"]=paid[i];v["budget_unmet"]=demand[i]-paid[i];v["grant_events"]=int(paid[i]>0)
            upkeep=min(2,w[i]) if alive[i] else 0;v["upkeep"]=upkeep;v["unmet_upkeep"]=2-upkeep if alive[i] else 0;w[i]-=upkeep
            if w[i]==0:alive[i]=False
            v["alive"]=int(alive[i]);v["private"]=w[i]
            for k,x in v.items():
                r[k]+=x;r[GROUPS[groups[i]]+"_"+k]+=x
                if k not in ("alive","private","active"):led[i][k]+=x
            led[i]["life_ticks"]+=int(alive[i]);led[i]["active_ticks"]+=v["active"]
        history.append([r[k] for k in H])
    for i in universe:led[i].update(wealth=w[i],alive=int(alive[i]))
    return np.array(history),np.array([[x[k] for k in P] for x in led])

def validate():
    count=scalar_count=control=0
    for f in sorted(glob.glob("raw_*.npz")):
        with np.load(f) as z:h,a=z["h"],z["a"];M,p,d=int(z["M"]),float(z["p"]),int(z["d"])
        assert h.shape==(7,72,48,len(H)) and a.shape==(7,72,60,len(P))
        assert np.all(h>=0) and np.all(a>=0)
        def t(k):return h[...,HI[k]]
        def s(k):return t(k).sum(-1)
        def A(k):return a[...,PI[k]].sum(-1)
        def aa(k):return a[...,PI[k]]
        assert np.array_equal(A("initial")[...,None]+120+np.cumsum(t("harvest")-t("upkeep")-t("admin"),axis=-1),t("private")+t("pool"))
        assert np.array_equal(t("pool"),120+np.cumsum(t("gifts")-t("grants")-t("admin"),-1))
        assert np.array_equal(aa("wealth"),aa("initial")+aa("harvest")-aa("gifts")+aa("grants")-aa("upkeep"))
        assert np.array_equal(A("wealth"),t("private")[...,-1]) and np.array_equal(A("alive"),t("alive")[...,-1])
        assert np.array_equal(A("life_ticks"),s("alive")) and np.array_equal(A("active_ticks"),s("active"))
        assert np.all(np.diff(t("alive"),axis=-1)<=0);assert np.all(t("admin")==(t("grants")>0))
        assert np.all(aa("gifts")[aa("donor")==0]==0) and np.all(aa("grants")[aa("optin")==0]==0)
        assert np.all(aa("harvest")[aa("kind")==2]==0)
        assert np.all(aa("harvest")[(aa("kind")==1)&(aa("planned")==0)]==0)
        if p==0:assert np.all(aa("harvest")[aa("kind")!=0]==0)
        if p==1:assert np.all(aa("recovery_reached")[(aa("kind")==1)&(aa("alive")==1)]==1)
        assert np.all(aa("recovery_reached")<=aa("planned")) and np.all(aa("produced_after")<=aa("recovery_reached"))
        assert np.array_equal(t("request4"),t("denied_policy")+t("target_gap")+t("budget_unmet")+t("grants"))
        assert np.array_equal(t("need4"),t("declined")+t("request4"))
        assert np.array_equal(A("donor"),np.full((7,72),45));assert np.array_equal(A("optin"),np.full((7,72),57))
        for k in FIELDS:assert np.array_equal(t(k),sum(t(g+"_"+k) for g in GROUPS)),k
        for k in ("harvest","gifts","grants","upkeep","unmet_upkeep","need4","request4","denied_policy","budget_unmet","target_gap","declined","grant_events","recovery_reached"):
            assert np.array_equal(s(k),A(k)),k
        if d==0:
            assert np.array_equal(h[0],h[1]) and np.array_equal(a[0],a[1]);control+=72
        for i,arm in enumerate(ARMS):
            for j in (0,71):
                hh,aa2=scalar(int(SEEDS[j]),M,p,d,arm)
                assert np.array_equal(hh,h[i,j]),(f,arm,j,"history",np.argwhere(hh!=h[i,j])[:5])
                assert np.array_equal(aa2,a[i,j]),(f,arm,j,"founder",np.argwhere(aa2!=a[i,j])[:5])
                scalar_count+=1
        count+=504;print(f,"passed",flush=True)
    print("Audited",count,"trajectories; independent scalar matches",scalar_count,"d0 exact pairs",control,flush=True)
if __name__=="__main__":validate()
