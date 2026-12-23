"""Continuing consent with equal-capability projects and an independent outside option."""
import numpy as np
N,T,K=60,48,48
SEEDS=np.arange(7301,7373); QS=(0.,.05,.15,.3); LS=(4,12)
ENVS=("fixed_stress","rotating_stress","rotating_buffered")
ARMS=("independent","free_aware","free_blind","free_delay","locked_pause","locked_override","free_aware_costless")
G=np.arange(K)//16; ROLE=np.arange(K)%2; CODE=2*G+ROLE; BUDDY=np.arange(K)^1
H=tuple("alive private poorest_alive member pairs success failure team_people independent_people team_harvest independent_harvest harvest join_cost upkeep requests honored blocked new_requests refresh_requests environment_requests paused override stalled_pair joins reentries group_switch role_switch replacements proposals declined no_compatible no_slot no_afford no_alternative exits_death post_exit_alive post_exit_rounds post_exit_team post_exit_harvest slots_cooldown".split())+tuple(f"tol{g}_{k}" for g in range(3) for k in ("alive","wealth","team_people","requests","blocked","override"))
P=tuple("initial initial_tol wealth alive life_ticks harvest team_harvest independent_harvest join_cost upkeep requests honored blocked new_requests refresh_requests environment_requests paused override joins reentries group_switch role_switch replacements proposals declined no_compatible no_slot no_afford no_alternative team_rounds independent_rounds post_exit_rounds post_exit_team post_exit_harvest ever_exit ever_join last_slot".split())
HI={k:i for i,k in enumerate(H)};PI={k:i for i,k in enumerate(P)}

def tapes(seeds):
    B=len(seeds); init=np.empty((B,N),np.int32);ref=np.empty((B,T,N)); tol=np.empty((B,T,N),np.int8);role=tol.copy();gp=tol.copy();solo=np.empty((B,T,N),bool); outside=np.empty((B,T,N)); outcome=np.empty((B,T,K//2)); rank=np.empty((B,T,N));srank=np.empty((B,T,K))
    for j,z in enumerate(seeds):
        s=[np.random.default_rng(x) for x in np.random.SeedSequence(int(z)).spawn(10)]
        init[j]=s[0].integers(12,29,N);ref[j]=s[1].random((T,N));tol[j]=s[2].integers(0,3,(T,N))
        x=s[3].integers(0,8,(T,N));role[j]=np.where(x<3,0,np.where(x<6,1,2))
        y=s[4].integers(0,15,(T,N));gp[j]=np.where(y<6,y//2,3)
        solo[j]=s[5].random((T,N))<.1;outside[j]=s[6].random((T,N));outcome[j]=s[7].random((T,K//2))
        rank[j]=s[8].random((T,N));srank[j]=s[9].random((T,K))
    return init,ref,tol,role,gp,solo,outside,outcome,rank,srank

def prepared(tape,q,env):
    init,ref,tol,role,gp,solo,outside,outcome,rank,srank=tape
    B=len(init); prisk=np.array([np.roll([.1,.25,.45],t//12 if env.startswith("rotating") else 0) for t in range(T)])
    theta=np.array([.15,.35,.55]);refresh=ref<q;refresh[:,0]=True
    tt=tol[:,0].copy();rr=role[:,0].copy();gg=gp[:,0].copy();ss=solo[:,0].copy()
    accept=np.empty((B,T,N,6),bool)
    for t in range(T):
        tt=np.where(refresh[:,t],tol[:,t],tt);rr=np.where(refresh[:,t],role[:,t],rr);gg=np.where(refresh[:,t],gp[:,t],gg);ss=np.where(refresh[:,t],solo[:,t],ss)
        for k in range(6):
            g,r=k//2,k%2
            accept[:,t,:,k]=(~ss)&((rr==2)|(rr==r))&((gg==3)|(gg==g))&(prisk[t,g]<=theta[tt])
    refresh[:,0]=False
    return accept,refresh,prisk

def run(seeds,env,q,L,arm,tape=None,prep=None):
    tape=tapes(seeds) if tape is None else tape
    init,ref,tol,role,gp,solo,outside,outcome,rank,srank=tape
    acceptable,refresh,risk=prepared(tape,q,env) if prep is None else prep
    B=len(seeds);r=np.arange(B);row=r[:,None]
    w=init.copy();alive=np.ones_like(w,bool);mem=np.full((B,N),-1,np.int16);last=mem.copy();slots=np.full((B,K),-1,np.int16)
    end=np.zeros((B,N),np.int16);cool=np.zeros_like(slots);used=np.zeros_like(slots,bool);everexit=np.zeros_like(alive)
    h=np.zeros((B,T,len(H)),np.int32);a=np.zeros((B,N,len(P)),np.int32);a[:,:,PI["initial"]]=init;a[:,:,PI["initial_tol"]]=tol[:,0]
    poor=np.zeros_like(alive);poor[row,np.argsort(init,axis=1,kind="stable")[:,:15]]=True
    independent=arm=="independent";locked=arm.startswith("locked");override_arm=arm=="locked_override";blind=arm=="free_blind";delay=arm=="free_delay"
    fee=0 if arm=="free_aware_costless" else 1;outside_max=4 if env.endswith("buffered") else 3
    balance=init.sum(1);initial_t=tol[:,0]
    for t in range(T):
        state=acceptable[:,t]; compat=state[row,np.arange(N)[None,:],CODE[np.maximum(mem,0)]]
        member=mem>=0;request=alive&member&~compat
        prevcompat=acceptable[:,max(0,t-1)][row,np.arange(N)[None,:],CODE[np.maximum(mem,0)]]
        new_request=request&prevcompat
        release=request&((end<=t)|not_locked(locked));blocked=request&~release
        assert not np.any(release&blocked)
        everexit|=release
        b,i=np.nonzero(release);s=mem[b,i];slots[b,s]=-1;mem[b,i]=-1
        if delay:cool[b,s]=t+2
        renew=(mem>=0)&compat&(end<=t);end[renew]=t+L
        counts={k:np.zeros_like(w) for k in ("joins","reentries","group_switch","role_switch","replacements","proposals","declined","no_compatible","no_slot","no_afford","no_alternative")}
        jc=np.zeros_like(w)
        if not independent:
            free_agent=alive&(mem<0);afford=w>=3
            counts["no_afford"][:]=free_agent&~afford
            candidates=free_agent&afford
            order=np.argsort(np.where(candidates,rank[:,t],2),axis=1)
            # Only occupied, accepting members (or abstract override) available for pairing.
            oc=slots>=0;safe=np.maximum(slots,0)
            avail=oc&(state[row,safe,CODE[None,:]]|override_arm)
            vacant=(slots<0)&(cool<=t)
            # One opportunity per candidate; when no vacancy remains, later eligible agents are counted.
            for j in range(N):
                i=order[:,j];active=candidates[r,i]
                if not np.any(active):break
                ok=state[r,i][:,CODE];hasvac=vacant.any(1);hascompatible=(vacant&ok).any(1)
                counts["no_alternative"][r,i]+=active&~hascompatible
                counts["no_slot"][r,i]+=active&~hasvac
                counts["no_compatible"][r,i]+=active&hasvac&~hascompatible
                mask=vacant if blind else vacant&ok
                valid=active&mask.any(1)
                if not np.any(valid):continue
                scores=np.where(mask,srank[:,t]+2*(~avail[:,BUDDY]),10)
                selected=np.argmin(scores,axis=1)
                accepted=valid&ok[r,selected]
                counts["proposals"][r,i]+=valid;counts["declined"][r,i]+=valid&~accepted
                b=np.nonzero(accepted)[0]; ii=i[b]; ss=selected[b]
                old=last[b,ii];prior=old>=0;safe_old=np.maximum(old,0)
                counts["joins"][b,ii]+=1;counts["reentries"][b,ii]+=prior
                counts["group_switch"][b,ii]+=prior&(G[ss]!=G[safe_old])
                counts["role_switch"][b,ii]+=prior&(ROLE[ss]!=ROLE[safe_old])
                counts["replacements"][b,ii]+=used[b,ss]
                assert np.all(vacant[b,ss]) and np.all(w[b,ii]>=3) and np.all(ok[b,ss])
                used[b,ss]=True;slots[b,ss]=ii;mem[b,ii]=ss;last[b,ii]=ss;end[b,ii]=t+L
                w[b,ii]-=fee;jc[b,ii]=fee;avail[b,ss]=True;vacant[b,ss]=False
        compat=state[row,np.arange(N)[None,:],CODE[np.maximum(mem,0)]]
        member=mem>=0;paused=member&~compat&~override_arm
        oc=slots>=0;safe=np.maximum(slots,0)
        slot_avail=oc&(state[row,safe,CODE[None,:]]|override_arm)
        pair_occupied=oc[:,::2]&oc[:,1::2]
        pair_active=slot_avail[:,::2]&slot_avail[:,1::2]
        stalled=pair_occupied&~pair_active
        success=pair_active&(outcome[:,t]>=risk[t,G[::2]])
        execute=alive&member&pair_active[row,np.maximum(mem,0)//2]
        overridden=execute&~compat
        assert not np.any(overridden&~blocked)
        if not override_arm:assert not np.any(overridden)
        assert not np.any(blocked&(end<=t))
        independent_work=alive&~execute
        th=5*(execute&success[row,np.maximum(mem,0)//2]);ih=(outside[:,t]*(outside_max+1)).astype(np.int32)*independent_work
        harvest=th+ih;w+=harvest;upkeep=np.minimum(w,2)*alive;w-=upkeep
        dead=alive&(w==0);alive&=w>0
        death_exit=dead&(mem>=0);b,i=np.nonzero(death_exit);ss=mem[b,i];slots[b,ss]=-1;mem[b,i]=-1
        if delay:cool[b,ss]=t+2
        assert np.all(w>=0) and not np.any(w[~alive]) and np.all((mem>=0)<=alive)
        b,i=np.nonzero(mem>=0);assert np.array_equal(slots[b,mem[b,i]],i)
        b,ss=np.nonzero(slots>=0);assert np.array_equal(mem[b,slots[b,ss]],ss)
        balance+=harvest.sum(1)-jc.sum(1)-upkeep.sum(1);assert np.array_equal(balance,w.sum(1))
        dat={"alive":alive,"private":w,"poorest_alive":alive&poor,"member":mem>=0,"team_people":execute,"independent_people":independent_work,"team_harvest":th,"independent_harvest":ih,"harvest":harvest,"join_cost":jc,"upkeep":upkeep,
             "requests":request,"honored":release,"blocked":blocked,"new_requests":new_request,"refresh_requests":new_request&refresh[:,t],"environment_requests":new_request&~refresh[:,t],"paused":paused,"override":overridden,"exits_death":death_exit,"post_exit_alive":everexit&alive,"post_exit_rounds":everexit&(execute|independent_work),"post_exit_team":everexit&execute,"post_exit_harvest":everexit*harvest,**counts}
        for k,v in dat.items():h[:,t,HI[k]]=v.sum(1)
        for k,v in (("pairs",pair_active),("success",success),("failure",pair_active&~success),("stalled_pair",stalled),("slots_cooldown",(slots<0)&(cool>t))):h[:,t,HI[k]]=v.sum(1)
        for k in ("harvest","team_harvest","independent_harvest","join_cost","upkeep","requests","honored","blocked","new_requests","refresh_requests","environment_requests","paused","override","joins","reentries","group_switch","role_switch","replacements","proposals","declined","no_compatible","no_slot","no_afford","no_alternative","post_exit_rounds","post_exit_team","post_exit_harvest"):
            a[:,:,PI[k]]+=dat[k]
        a[:,:,PI["life_ticks"]]+=alive;a[:,:,PI["team_rounds"]]+=execute;a[:,:,PI["independent_rounds"]]+=independent_work
        for g in range(3):
            mask=initial_t==g
            for k,v in (("alive",alive),("wealth",w),("team_people",execute),("requests",request),("blocked",blocked),("override",overridden)):
                h[:,t,HI[f"tol{g}_{k}"]]=(v*mask).sum(1)
    a[:,:,PI["wealth"]]=w;a[:,:,PI["alive"]]=alive;a[:,:,PI["ever_exit"]]=everexit;a[:,:,PI["ever_join"]]=last>=0;a[:,:,PI["last_slot"]]=last+1
    return h,a

def not_locked(locked):return not locked
def main():
    import time
    now=time.monotonic();tape=tapes(SEEDS)
    for env in ENVS:
        for qidx,q in enumerate(QS):
            prep=prepared(tape,q,env)
            for L in LS:
                hs=[];aa=[]
                for arm in ARMS:
                    h,a=run(SEEDS,env,q,L,arm,tape,prep);hs.append(h);aa.append(a)
                name=f"raw_{env}_q{qidx}_L{L}.npz"
                np.savez_compressed(name,h=np.stack(hs),a=np.stack(aa),seeds=SEEDS,arms=ARMS,h_names=H,p_names=P,env=env,q=q,L=L)
                print(name,round(time.monotonic()-now,2),flush=True)
if __name__=="__main__":main()
