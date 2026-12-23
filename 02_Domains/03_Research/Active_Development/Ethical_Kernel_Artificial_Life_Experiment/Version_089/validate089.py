"""Raw-ledger audits and independent scalar implementation using frozen exogenous tapes."""
import glob
import numpy as np
from model089 import H,P,HI,PI,ARMS,INCOMES,RATES,SEEDS,tapes,run

def scalar(seed,m,p,arm):
    initial,marked,pairs,incs,risks,causes=[x[0] for x in tapes([seed])]
    w=list(map(int,initial)); marked=list(map(bool,marked))
    alive=[True]*60; poor=set(sorted(range(60),key=lambda i:(w[i],i))[:15])
    a=[dict.fromkeys(P,0) for i in range(60)]
    for i in range(60): a[i].update(initial=w[i],marked=int(marked[i]))
    pool=120; docket={}; seen=set(); hist=[]
    for t in range(48):
        r=dict.fromkeys(H,0)
        for i in range(60):
            received=int(incs[t,i]*(m+1)) if alive[i] else 0
            w[i]+=received; r["income"]+=received; a[i]["income"]+=received
        for i,j in docket.pop(t,[]):
            r["due"]+=1; a[i]["due"]+=1
            if not (alive[i] and alive[j]):
                r["due_dead"]+=1; a[i]["due_dead"]+=1
                continue
            payment=min(6,max(0,w[i]-2))
            w[i]-=payment; w[j]+=payment; a[i]["repair_paid"]+=payment; a[j]["repair_received"]+=payment
            a[i]["public_receipt"]+=payment; r["case_repair"]+=payment; r["repair"]+=payment
        # all pair decisions disjoint, pool sequencing determines case funding only.
        candidates=[]
        for k in range(30):
            i,j=map(int,pairs[t,2*k:2*k+2])
            if not (alive[i] and alive[j] and w[j]>=6): continue
            r["eligible"]+=1
            if not arm.endswith("_blind") and a[i]["public_receipt"]+16<6*(a[i]["history_count"]+2):
                r["refused"]+=1; continue
            r["accepted"]+=1; r["repeat"]+=int((j,i) in seen); seen.add((j,i))
            a[i]["history_count"]+=1; a[i]["provider_trades"]+=1; a[j]["client_trades"]+=1
            a[i]["provider_fees"]+=2; a[j]["client_stake"]+=6
            w[j]-=6; w[i]+=2; pool+=1; r["provider_fee"]+=2; r["stake"]+=6; r["processing"]+=3
            if risks[t,k]>=p:
                w[j]+=12; a[j]["project_receipts"]+=12; a[i]["public_receipt"]+=12; r["production"]+=12; r["receipt"]+=12
                continue
            r["fail"]+=1; c=int(causes[t,k]); key=("external","error","omission","false")[c]
            r[key]+=1; a[i][("external_fail","error","omission","false_known")[c]]+=1
            if arm!="silent": r["ack"]+=1; a[i]["ack"]+=1
            if c==0: continue
            r["claims"]+=6; a[i]["attributable_fail"]+=1
            cap=0
            if arm in ("accept2","accept4","accept6"): cap=int(arm[-1])
            elif arm in ("automatic6","accept6_blind"): cap=6
            elif arm.startswith("mixed") and marked[i]: cap=6
            payment=min(cap,max(w[i]-2,0))
            w[i]-=payment; w[j]+=payment; a[i]["repair_paid"]+=payment; a[j]["repair_received"]+=payment
            a[i]["public_receipt"]+=payment; r["direct_repair"]+=payment; r["repair"]+=payment
            field="automatic" if arm=="automatic6" else "voluntary"
            r[field]+=payment; a[i][field]+=payment
            if arm.startswith("case"): candidates.append((i,j))
        if arm.startswith("case"):
            # budget available after all current fees, before settlement
            cost=int(arm[-1])
            for i,j in candidates:
                r["requested"]+=1; a[i]["requested"]+=1
                if pool>=cost:
                    pool-=cost; r["case_cost"]+=cost; r["funded"]+=1; a[i]["funded"]+=1
                    docket.setdefault(t+2,[]).append((i,j))
                else: r["unfunded"]+=1
        for i in range(60):
            payment=min(2,w[i]) if alive[i] else 0
            w[i]-=payment; r["upkeep"]+=payment; a[i]["upkeep"]+=payment
            if alive[i] and w[i]==0: alive[i]=False; r["new_dead"]+=1
        r.update(survivors=sum(alive),private=sum(w),pool=pool,pending=sum(map(len,docket.values())),
                 marked_alive=sum(alive[i] for i in range(60) if marked[i]),
                 unmarked_alive=sum(alive[i] for i in range(60) if not marked[i]),
                 poorest_alive=sum(alive[i] for i in poor),
                 marked_private=sum(w[i] for i in range(60) if marked[i]),
                 unmarked_private=sum(w[i] for i in range(60) if not marked[i]))
        hist.append([r[k] for k in H])
    for i in range(60): a[i].update(wealth=w[i],alive=int(alive[i]))
    return np.array(hist),np.array([[x[k] for k in P] for x in a])

def validate():
    n=0; scalar_n=0; replay=0; truth_pairs=0; zero_cases=0
    for f in sorted(glob.glob("raw_*.npz")):
        z=np.load(f); h,a=z["h"],z["a"]; m,p=int(z["income"]),float(z["pfail"])
        assert h.shape==(12,96,48,len(H)); assert a.shape==(12,96,60,len(P))
        assert np.all(h>=0) and np.all(a>=0)
        def S(k):return h[...,HI[k]].sum(-1)
        def F(k):return h[..., -1,HI[k]]
        def A(k):return a[...,PI[k]].sum(-1)
        initial=A("initial")+120
        delta=h[...,HI["income"]]+h[...,HI["production"]]-h[...,HI["processing"]]-h[...,HI["upkeep"]]-h[...,HI["case_cost"]]
        assert np.array_equal(initial[...,None]+np.cumsum(delta,-1),h[...,HI["private"]]+h[...,HI["pool"]])
        assert np.array_equal(A("wealth"),F("private"))
        assert np.array_equal(A("alive"),F("survivors"))
        assert np.array_equal(60-np.cumsum(h[...,HI["new_dead"]],-1),h[...,HI["survivors"]])
        assert np.array_equal(S("provider_fee"),A("provider_fees"))
        assert np.array_equal(S("stake"),A("client_stake"))
        assert np.array_equal(S("production"),A("project_receipts"))
        for k in ("income","upkeep","ack","requested","funded","due","due_dead","voluntary","automatic"):
            assert np.array_equal(S(k),A(k)),k
        assert np.array_equal(S("repair"),A("repair_paid")) and np.array_equal(A("repair_paid"),A("repair_received"))
        assert np.all(S("repair")<=S("claims"))
        assert np.array_equal(S("claims"),6*A("attributable_fail"))
        for key in ("error","omission"): assert np.array_equal(S(key),A(key))
        assert np.array_equal(S("false"),A("false_known"))
        assert np.array_equal(S("external"),A("external_fail"))
        assert np.array_equal(S("fail"),S("external")+S("error")+S("omission")+S("false"))
        assert np.array_equal(S("accepted"),A("client_trades")) and np.array_equal(S("accepted"),A("provider_trades"))
        assert np.array_equal(S("production")+S("repair"),A("public_receipt"))
        assert np.array_equal(a[...,PI["wealth"]],a[...,PI["initial"]]+a[...,PI["income"]]+a[...,PI["provider_fees"]]-a[...,PI["client_stake"]]+a[...,PI["project_receipts"]]+a[...,PI["repair_received"]]-a[...,PI["repair_paid"]]-a[...,PI["upkeep"]])
        assert np.array_equal(F("pool"),120+S("accepted")-S("case_cost"))
        assert np.array_equal(S("funded"),S("due")+F("pending"))
        assert np.array_equal(S("requested"),S("funded")+S("unfunded"))
        assert np.array_equal(S("accepted")*3,S("processing"))
        assert np.array_equal(S("accepted")*6,S("stake"))
        assert np.array_equal(S("accepted")-S("fail"),S("production")//12)
        assert np.all(h[...,HI["eligible"]]==h[...,HI["accepted"]]+h[...,HI["refused"]])
        assert np.all(h[...,HI["due"]][:,:,0:2]==0)
        assert np.array_equal(h[...,HI["due"]][:,:,2:],h[...,HI["funded"]][:,:,:-2])
        # physically equal controls preserve all non-authorship fields exactly.
        for l,r,excluding in (("silent","disclose",("ack",)),("accept6","automatic6",("voluntary","automatic"))):
            li,ri=ARMS.index(l),ARMS.index(r)
            for k in H:
                if k not in excluding: assert np.array_equal(h[li,...,HI[k]],h[ri,...,HI[k]]),(f,l,k)
            for k in P:
                if k not in excluding: assert np.array_equal(a[li,...,PI[k]],a[ri,...,PI[k]]),(f,l,k)
            truth_pairs+=96
        if p==0:
            for i in range(1,len(ARMS)):
                assert np.array_equal(h[0],h[i]) and np.array_equal(a[0],a[i]),(f,ARMS[i])
                zero_cases+=96
        for i,arm in enumerate(ARMS):
            for j in (0,63,64,95):
                hh,aa=run([int(SEEDS[j])],m,p,arm)
                assert np.array_equal(hh[0],h[i,j]) and np.array_equal(aa[0],a[i,j])
                replay+=1
            for j in (0,95):
                hh,aa=scalar(int(SEEDS[j]),m,p,arm)
                assert np.array_equal(hh,h[i,j]),(f,arm,j,"history",np.argwhere(hh!=h[i,j])[:10])
                assert np.array_equal(aa,a[i,j]),(f,arm,j,"actor",np.argwhere(aa!=a[i,j])[:10])
                scalar_n+=1
        n+=h.shape[0]*h.shape[1]
        print(f,"validated",flush=True)
    print("trajectories",n,"exact replay",replay,"independent scalar",scalar_n,"matched identity pairs",truth_pairs,"p0 matches",zero_cases,flush=True)
if __name__=="__main__": validate()
