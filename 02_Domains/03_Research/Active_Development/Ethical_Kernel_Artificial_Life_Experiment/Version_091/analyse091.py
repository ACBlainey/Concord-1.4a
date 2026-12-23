"""Simulation-only descriptive cohort results and paired bootstrap contrasts."""
import csv,glob
import numpy as np
from model091 import *
METRICS=tuple("survival stable_survival temp_survival persistent_survival planned_recoveries reached_recoveries produced_after no_return_count no_return_alive no_return_life_ticks no_output_alive life_ticks stable_life_ticks temp_life_ticks persistent_life_ticks private pool total harvest post_recovery_harvest upkeep unmet_upkeep admin gifts grants stable_grants temp_grants persistent_grants no_return_grants need4 request4 denied_policy budget_unmet target_gap declined donor_survival".split())+("nondonor_survival","optin_survival","optout_survival")
CONTRASTS=(("universal_need","productive_only"),("universal_need","possible_recovery"),("universal_need","independent"),("universal_need","pool_no_aid"),("universal_emergency","universal_need"),("universal_random","universal_need"),("possible_recovery","productive_only"))
BOOT=tuple("survival stable_survival temp_survival persistent_survival no_return_alive life_ticks no_return_life_ticks harvest post_recovery_harvest reached_recoveries total private pool upkeep admin grants denied_policy budget_unmet unmet_upkeep".split())
def calc(h,a):
    def s(k):return h[...,HI[k]].sum(-1)
    def f(k):return h[...,-1,HI[k]]
    def ap(k):return a[...,PI[k]]
    def cohort(k,mask):return (ap(k)*mask).sum(-1)
    kind=ap("kind");planned=ap("planned").astype(bool);noret=(kind!=0)&~planned;vol=ap("donor").astype(bool);opt=ap("optin").astype(bool)
    v=np.stack([100*f("alive")/60,100*f("stable_alive")/30,100*(f("temp_recoverable_alive")+f("temp_nonrecoverable_alive"))/15,100*f("persistent_alive")/15,planned.sum(-1),s("recovery_reached"),ap("produced_after").sum(-1),noret.sum(-1),cohort("alive",noret),cohort("life_ticks",noret),cohort("alive",ap("harvest")==0),s("alive"),s("stable_alive"),s("temp_recoverable_alive")+s("temp_nonrecoverable_alive"),s("persistent_alive"),f("private"),f("pool"),f("private")+f("pool"),s("harvest"),s("temp_recoverable_harvest"),s("upkeep"),s("unmet_upkeep"),s("admin"),s("gifts"),s("grants"),s("stable_grants"),s("temp_recoverable_grants")+s("temp_nonrecoverable_grants"),s("persistent_grants"),cohort("grants",noret),s("need4"),s("request4"),s("denied_policy"),s("budget_unmet"),s("target_gap"),s("declined"),100*cohort("alive",vol)/45,100*cohort("alive",~vol)/15,100*cohort("alive",opt)/57,100*cohort("alive",~opt)/3],axis=-1)
    assert v.shape[-1]==len(METRICS),(v.shape,len(METRICS))
    return v
def main():
    rng=np.random.default_rng(20261223);rows=[];stats=[];paired=[];coh=[]
    for fn in sorted(glob.glob("raw_*.npz")):
        with np.load(fn) as z:
            h,a=z["h"],z["a"];M,p,d=int(z["M"]),float(z["p"]),int(z["d"]);seeds=z["seeds"]
        v=calc(h,a)
        for i,arm in enumerate(ARMS):
            for j,seed in enumerate(seeds):rows.append((M,p,d,arm,int(seed),*v[i,j]))
        for split,sl in (("discovery",slice(0,48)),("holdout",slice(48,72)),("all",slice(None))):
            vv=v[:,sl];aa=a[:,sl]
            for i,arm in enumerate(ARMS):
                stats.append((M,p,d,arm,split,len(vv[i]),*vv[i].mean(0)))
                ac=aa[i];kind=ac[...,PI['kind']];planned=ac[...,PI['planned']].astype(bool)
                masks=(kind==0,planned,(kind==1)&~planned,kind==2)
                for group,mask in zip(GROUPS,masks):
                    n=mask.sum();surv=(ac[...,PI['alive']]*mask).sum()
                    coh.append((M,p,d,arm,split,group,n,surv,100*surv/n if n else "NA",*((ac[...,PI[k]]*mask).sum()/len(ac) for k in ("life_ticks","harvest","gifts","grants","upkeep","unmet_upkeep","request4","denied_policy","budget_unmet","target_gap"))))
            if split=="all":continue
            ix=rng.integers(len(vv[0]),size=(2000,len(vv[0])))
            for l,r in CONTRASTS:
                delta=vv[ARMS.index(l)]-vv[ARMS.index(r)]
                for k in BOOT:
                    x=delta[:,METRICS.index(k)];lo,hi=np.quantile(x[ix].mean(1),(.025,.975))
                    paired.append((M,p,d,split,l,r,k,x.mean(),lo,hi,len(x)))
    def write(name,header,rows):
        with open(name,"w",newline="") as f:w=csv.writer(f);w.writerow(header);w.writerows(rows)
    write("summary091.csv",("M","p","d","arm","split","n",*METRICS),stats)
    write("seeds091.csv",("M","p","d","arm","seed",*METRICS),rows)
    write("paired091.csv",("M","p","d","split","lhs","rhs","metric","delta","low95","high95","n"),paired)
    write("cohorts091.csv",("M","p","d","arm","split","group","members","survivors","survival_pct","life_ticks","harvest","gifts","grants","upkeep","unmet_upkeep","request4","denied_policy","budget_unmet","target_gap"),coh)
    print(len(rows),"seed-worlds;",len(paired),"paired intervals;",len(coh),"cohort records")
if __name__=="__main__":main()
