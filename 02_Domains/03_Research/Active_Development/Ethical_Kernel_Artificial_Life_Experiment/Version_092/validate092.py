"""Independently looped scalar state machine and complete ledger checks."""
import glob
import numpy as np
from model092 import H,P,HI,PI,ARMS,ENVS,QS,LS,SEEDS,tapes

def scalar(seed,env,q,L,arm):
    init,refresh,tol,role,gp,solo,outcome_ind,outcome_team,rank,srank=[x[0] for x in tapes([seed])]
    n=range(60);klist=range(48);w=list(map(int,init));alive=[True]*60;members=[-1]*60;last=[-1]*60;slots=[-1]*48;used=[False]*48;end=[0]*60;cool=[0]*48;everexit=[False]*60
    led=[dict.fromkeys(P,0) for _ in n];hist=[]
    poor=set(sorted(n,key=lambda i:(w[i],i))[:15])
    initial_t=list(map(int,tol[0]));pref=[None]*60;previous=None
    for i in n:led[i].update(initial=w[i],initial_tol=initial_t[i])
    locked=arm.startswith("locked");override_arm=arm=="locked_override";delay=arm=="free_delay";blind=arm=="free_blind"
    fee=0 if arm=="free_aware_costless" else 1;imax=4 if env.endswith("buffered") else 3
    keys=("joins","reentries","group_switch","role_switch","replacements","proposals","declined","no_compatible","no_slot","no_afford","no_alternative")
    for t in range(48):
        vals=[dict.fromkeys(("requests","honored","blocked","new_requests","refresh_requests","environment_requests","paused","override","team_people","independent_people","team_harvest","independent_harvest","harvest","join_cost","upkeep","exits_death","post_exit_rounds","post_exit_team","post_exit_harvest",*keys),0) for _ in n]
        shift=t//12 if env.startswith("rotating") else 0
        risk=[(.1,.25,.45)[(g-shift)%3] for g in range(3)]
        flips=[t>0 and refresh[t,i]<q for i in n]
        for i in n:
            if t==0 or flips[i]:pref[i]=(int(tol[t,i]),int(role[t,i]),int(gp[t,i]),bool(solo[t,i]))
        def accepts(i,s):
            theta,r,g,ind=pref[i];return not ind and (r==2 or r==s%2) and (g==3 or g==s//16) and risk[s//16]<=(.15,.35,.55)[theta]
        current=[[accepts(i,s) for s in klist] for i in n]
        if previous is None:previous=current
        for i in n:
            v=vals[i];s=members[i]
            if s<0:continue
            if not current[i][s]:
                v["requests"]=1
                if previous[i][s]:
                    v["new_requests"]=1;v["refresh_requests"]=int(flips[i]);v["environment_requests"]=int(not flips[i])
                if not locked or end[i]<=t:
                    v["honored"]=1;everexit[i]=True;members[i]=-1;slots[s]=-1
                    if delay:cool[s]=t+2
                else:v["blocked"]=1
            elif end[i]<=t:end[i]=t+L
        def available_partner(s):
            j=slots[s^1]
            return j>=0 and (current[j][s^1] or override_arm)
        if arm!="independent":
            for i in sorted((i for i in n if alive[i] and members[i]<0),key=lambda i:rank[t,i]):
                v=vals[i]
                if w[i]<3:v["no_afford"]=1;continue
                vacant=[s for s in klist if slots[s]<0 and cool[s]<=t]
                compatible=[s for s in vacant if current[i][s]]
                v["no_slot"]=int(not vacant);v["no_compatible"]=int(bool(vacant) and not compatible);v["no_alternative"]=int(not compatible)
                candidate=vacant if blind else compatible
                if not candidate:continue
                s=min(candidate,key=lambda s:(not available_partner(s),srank[t,s]));v["proposals"]=1
                if not current[i][s]:v["declined"]=1;continue
                old=last[i];v["joins"]=1;v["reentries"]=int(old>=0);v["group_switch"]=int(old>=0 and old//16!=s//16);v["role_switch"]=int(old>=0 and old%2!=s%2);v["replacements"]=int(used[s])
                used[s]=True;slots[s]=i;members[i]=s;last[i]=s;end[i]=t+L
                w[i]-=fee;v["join_cost"]=fee
        pairs=success=stalled=0;work=[False]*60;win=[False]*60
        for s in range(0,48,2):
            i,j=slots[s:s+2]
            if i<0 or j<0:continue
            if not override_arm and (not current[i][s] or not current[j][s+1]):stalled+=1;continue
            work[i]=work[j]=True;pairs+=1
            if outcome_team[t,s//2]>=risk[s//16]:success+=1;win[i]=win[j]=True
        for i in n:
            v=vals[i];v["paused"]=int(members[i]>=0 and not current[i][members[i]] and not override_arm)
            v["override"]=int(work[i] and not current[i][members[i]])
            v["team_people"]=int(work[i]);v["independent_people"]=int(alive[i] and not work[i])
            v["team_harvest"]=5*int(win[i]);v["independent_harvest"]=int(outcome_ind[t,i]*(imax+1))*v["independent_people"]
            v["harvest"]=v["team_harvest"]+v["independent_harvest"]
            v["post_exit_rounds"]=int(everexit[i] and alive[i]);v["post_exit_team"]=int(everexit[i] and work[i]);v["post_exit_harvest"]=v["harvest"]*int(everexit[i])
            w[i]+=v["harvest"];pay=min(w[i],2) if alive[i] else 0;v["upkeep"]=pay;w[i]-=pay
            if w[i]==0:
                alive[i]=False
                if members[i]>=0:
                    v["exits_death"]=1;s=members[i];slots[s]=-1;members[i]=-1
                    if delay:cool[s]=t+2
        res=dict.fromkeys(H,0)
        for i in n:
            for key,x in vals[i].items():
                res[key]+=x
                if key in P:led[i][key]+=x
            led[i]["life_ticks"]+=int(alive[i]);led[i]["team_rounds"]+=vals[i]["team_people"];led[i]["independent_rounds"]+=vals[i]["independent_people"]
        res.update(alive=sum(alive),private=sum(w),poorest_alive=sum(alive[i] for i in poor),member=sum(s>=0 for s in members),pairs=pairs,success=success,failure=pairs-success,stalled_pair=stalled,post_exit_alive=sum(everexit[i] and alive[i] for i in n),slots_cooldown=sum(slots[s]<0 and cool[s]>t for s in klist))
        for j in range(3):
            mask=[i for i in n if initial_t[i]==j]
            res[f"tol{j}_alive"]=sum(alive[i] for i in mask);res[f"tol{j}_wealth"]=sum(w[i] for i in mask)
            for key in ("team_people","requests","blocked","override"):res[f"tol{j}_{key}"]=sum(vals[i][key] for i in mask)
        hist.append([res[k] for k in H]);previous=current
    for i in n:led[i].update(wealth=w[i],alive=int(alive[i]),ever_exit=int(everexit[i]),ever_join=int(last[i]>=0),last_slot=last[i]+1)
    return np.array(hist),np.array([[x[k] for k in P] for x in led])

def validate():
    count=scalar_count=0
    for f in sorted(glob.glob("raw_*.npz")):
        with np.load(f) as z:h,a=z["h"],z["a"];env,q,L=str(z["env"]),float(z["q"]),int(z["L"])
        assert h.shape==(7,72,48,len(H)) and a.shape==(7,72,60,len(P))
        assert np.all(h>=0) and np.all(a>=0)
        def t(k):return h[...,HI[k]]
        def s(k):return t(k).sum(-1)
        def A(k):return a[...,PI[k]].sum(-1)
        def aa(k):return a[...,PI[k]]
        assert np.array_equal(A("initial")[...,None]+np.cumsum(t("harvest")-t("join_cost")-t("upkeep"),axis=-1),t("private"))
        assert np.array_equal(aa("wealth"),aa("initial")+aa("harvest")-aa("join_cost")-aa("upkeep"))
        assert np.array_equal(A("wealth"),t("private")[...,-1]) and np.array_equal(A("alive"),t("alive")[...,-1])
        assert np.array_equal(A("life_ticks"),s("alive")) and np.array_equal(A("team_rounds"),s("team_people")) and np.array_equal(A("independent_rounds"),s("independent_people"))
        prev_alive=np.concatenate([np.full((*h.shape[:2],1),60),t("alive")[...,:-1]],axis=-1)
        assert np.array_equal(t("team_people")+t("independent_people"),prev_alive)
        assert np.array_equal(t("requests"),t("honored")+t("blocked"))
        assert np.array_equal(t("new_requests"),t("refresh_requests")+t("environment_requests"))
        assert np.all(t("override")<=t("blocked")) and np.all(t("override")<=t("team_people"))
        assert not np.any(t("blocked")[[i for i,arm in enumerate(ARMS) if not arm.startswith("locked")]])
        assert not np.any(t("override")[[i for i,arm in enumerate(ARMS) if arm!="locked_override"]])
        assert np.array_equal(t("proposals"),t("joins")+t("declined"))
        assert np.all(t("pairs")<=24) and np.array_equal(t("pairs")*2,t("team_people")) and np.array_equal(t("pairs"),t("success")+t("failure"))
        assert np.array_equal(t("team_harvest"),10*t("success")) and np.array_equal(t("harvest"),t("team_harvest")+t("independent_harvest"))
        assert np.all(t("member")<=48) and np.all(t("member")<=t("alive"))
        for k in ("harvest","team_harvest","independent_harvest","join_cost","upkeep","requests","honored","blocked","new_requests","refresh_requests","environment_requests","paused","override","joins","reentries","group_switch","role_switch","replacements","proposals","declined","no_compatible","no_slot","no_afford","no_alternative","post_exit_rounds","post_exit_team","post_exit_harvest"):
            assert np.array_equal(s(k),A(k)),k
        for key,other in (("alive","alive"),("wealth","private"),("team_people","team_people"),("requests","requests"),("blocked","blocked"),("override","override")):
            assert np.array_equal(t(other),sum(t(f"tol{i}_{key}") for i in range(3)))
        if env=="fixed_stress" and q==0:
            assert not np.any(t("requests"))
            for arm in ("locked_pause","locked_override"):
                x,y=ARMS.index("free_aware"),ARMS.index(arm)
                assert np.array_equal(h[x],h[y]) and np.array_equal(a[x],a[y])
        for i,arm in enumerate(ARMS):
            for j in (0,71):
                hh,aa2=scalar(int(SEEDS[j]),env,q,L,arm)
                assert np.array_equal(hh,h[i,j]),(f,arm,j,"history",np.argwhere(hh!=h[i,j])[:5])
                assert np.array_equal(aa2,a[i,j]),(f,arm,j,"founder",np.argwhere(aa2!=a[i,j])[:5])
                scalar_count+=1
        count+=504; print(f,"passed",flush=True)
    print("Complete ledgers",count,"independent scalar exact",scalar_count,flush=True)
if __name__=="__main__":validate()
