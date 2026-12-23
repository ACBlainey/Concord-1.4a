"""Descriptive matched trajectories, cohort exposure and predeclared paired intervals."""
import csv,glob
import numpy as np
from model092 import *
METRICS=tuple("survival poorest_survival wealth harvest team_harvest independent_harvest join_cost upkeep pairs success failure team_people independent_people requests honored blocked new_requests refresh_requests environment_requests paused override stalled_pair joins reentries group_switch role_switch replacements proposals declined no_compatible no_slot no_afford no_alternative exits_death ever_exited exit_survived post_exit_rounds post_exit_team post_exit_harvest last_members life_ticks cooldown_ticks".split())
CONTRASTS=(("free_aware","free_blind"),("free_aware","free_delay"),("free_aware","locked_pause"),("free_aware","locked_override"),("free_aware","independent"),("free_aware","free_aware_costless"),("locked_pause","locked_override"))
BOOT=tuple("survival poorest_survival wealth harvest join_cost pairs requests honored blocked override paused joins group_switch role_switch replacements team_people independent_people declined post_exit_team life_ticks".split())
def calc(h,a):
    def s(k):return h[...,HI[k]].sum(-1)
    def f(k):return h[...,-1,HI[k]]
    def A(k):return a[...,PI[k]].sum(-1)
    data=[100*f("alive")/60,100*f("poorest_alive")/15,f("private")]+[s(k) for k in METRICS[3:34]]+[A("ever_exit"),f("post_exit_alive"),s("post_exit_rounds"),s("post_exit_team"),s("post_exit_harvest"),f("member"),A("life_ticks"),s("slots_cooldown")]
    assert len(data)==len(METRICS),(len(data),len(METRICS))
    return np.stack(data,axis=-1)
def main():
    rng=np.random.default_rng(20261223);rows=[];means=[];coh=[];pair=[];curves=[]
    for fn in sorted(glob.glob("raw_*.npz")):
        with np.load(fn) as z:
            h,a=z["h"],z["a"];env,q,L=str(z["env"]),float(z["q"]),int(z["L"]);seeds=z["seeds"]
        v=calc(h,a)
        for i,arm in enumerate(ARMS):
            for j,seed in enumerate(seeds):rows.append((env,q,L,arm,int(seed),*v[i,j]))
        for split,sl in (("discovery",slice(0,48)),("holdout",slice(48,72)),("all",slice(None))):
            vv=v[:,sl];aa=a[:,sl];hh=h[:,sl]
            for i,arm in enumerate(ARMS):
                means.append((env,q,L,arm,split,len(vv[i]),*vv[i].mean(0)))
                ac=aa[i];initial=ac[...,PI["initial_tol"]]
                for j in range(3):
                    mask=initial==j;num=mask.sum();surv=(ac[...,PI["alive"]]*mask).sum()
                    coh.append((env,q,L,arm,split,j,num,surv,100*surv/num if num else "NA",*((ac[...,PI[k]]*mask).sum()/len(ac) for k in ("wealth","harvest","team_rounds","requests","honored","blocked","override","group_switch","role_switch"))))
                for t in (0,3,7,11,15,19,23,27,31,35,39,43,47):
                    curves.append((env,q,L,arm,split,t+1,*hh[i,:,t].mean(0),*hh[i,:,:t+1].sum(1).mean(0)))
            if split=="all":continue
            ix=rng.integers(len(vv[0]),size=(2000,len(vv[0])))
            for l,r in CONTRASTS:
                delta=vv[ARMS.index(l)]-vv[ARMS.index(r)]
                for k in BOOT:
                    x=delta[:,METRICS.index(k)];lo,hi=np.quantile(x[ix].mean(1),(.025,.975))
                    pair.append((env,q,L,split,l,r,k,x.mean(),lo,hi,len(x)))
    def write(name,header,rows):
        with open(name,"w",newline="") as f:w=csv.writer(f);w.writerow(header);w.writerows(rows)
    write("summary092.csv",("env","q","L","arm","split","n",*METRICS),means)
    write("seeds092.csv",("env","q","L","arm","seed",*METRICS),rows)
    write("paired092.csv",("env","q","L","split","lhs","rhs","metric","delta","low95","high95","n"),pair)
    write("cohorts092.csv",("env","q","L","arm","split","initial_tol","members","survivors","survival_pct","wealth","harvest","team_rounds","requests","honored","blocked","override","group_switch","role_switch"),coh)
    write("curves092.csv",("env","q","L","arm","split","round",*("end_"+k for k in H),*("cumulative_"+k for k in H)),curves)
    print(len(rows),"seed-worlds;",len(pair),"bootstrap intervals;",len(coh),"cohort records")
if __name__=="__main__":main()
