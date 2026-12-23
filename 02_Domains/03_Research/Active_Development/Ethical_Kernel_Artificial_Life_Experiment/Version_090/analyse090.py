"""Summary, pooled exposure rates and paired within-context seed contrasts."""
import csv,glob
import numpy as np
from model090 import ARMS,H,P,HI,PI
CONTRASTS=(("favor","random"),("favor_flip","favor"),("fixed","random"),("need","random"),("need_favor","need"),("random_appeal","random"),("random_appeal","random_reserved"),("random_appeal","random_review"),("need_appeal","need"),("random_review","random_reserved"))
M=("survival","poorest_survival","private","pool","total","client_net","trades","claims","heard","review","requests","cost","correct_first","correct_final","abs_first","abs_final","external_wrong","external_paid","attr_zero","attr_unheard","awarded","true_owed","true_heard","true_repair","excess","paid","unmet","affordability_gap","over_award","under_award","label_swap","id_swap","corrected","worsened","marked_survival","unmarked_survival","marked_private","unmarked_private")
METRICS=("survival","poorest_survival","total","private","trades","heard","cost","true_repair","unmet","excess","external_wrong","abs_final","client_net","label_swap","id_swap","marked_survival","unmarked_survival")
def calc(h,a):
    def s(x):return h[...,HI[x]].sum(-1)
    def f(x):return h[...,-1,HI[x]]
    v=np.stack([f("survivors")*100/60,f("poorest_alive")*100/15,f("private"),f("pool"),f("private")+f("pool"),s("production")+s("paid")-6*s("accepted"),s("accepted"),s("fail"),s("heard"),s("review"),s("request_any"),s("cost"),s("correct_first"),s("correct_final"),s("abs_first"),s("abs_final"),s("external_wrong"),s("external_paid"),s("attr_zero"),s("attr_unheard"),s("awarded"),s("true_owed"),s("true_heard"),s("true_repair"),s("excess"),s("paid"),s("true_owed")-s("true_repair"),s("affordability_gap"),s("over_award"),s("under_award"),s("label_swap"),s("id_swap"),s("corrected"),s("worsened"),100*f("marked_alive")/30,100*f("unmarked_alive")/30,f("marked_private"),f("unmarked_private")],axis=-1)
    extheard=s("heard")-(s("fail")-s("external")-s("attr_unheard"))
    rates={"heard":(s("heard"),s("fail")),"correct_first":(s("correct_first"),s("heard")),"correct_final":(s("correct_final"),s("heard")),"wrong_external":(s("external_wrong"),extheard),"true_repair":(s("true_repair"),s("true_owed")),"identity_slots":(s("label_swap"),s("heard")),"id_slots":(s("id_swap"),s("heard")),"appealed_review":(s("reviewed_requested"),s("request_any")),"corrected_review":(s("corrected"),s("review")),"worsened_review":(s("worsened"),s("review"))}
    for l in (0,1):
        rates[f"label{l}_heard"]=(sum(s(f"tier{t}_{l}_heard") for t in range(3)),sum(s(f"tier{t}_{l}_claim") for t in range(3)))
        rates[f"id{l}_heard"]=(s(f"id{l}_heard"),s(f"id{l}_claim"))
    for t in range(3):
        rates[f"tier{t}_heard"]=(sum(s(f"tier{t}_{l}_heard") for l in (0,1)),sum(s(f"tier{t}_{l}_claim") for l in (0,1)))
        for l in (0,1):rates[f"tier{t}_label{l}"]=(s(f"tier{t}_{l}_heard"),s(f"tier{t}_{l}_claim"))
    return v,rates
def main():
    rng=np.random.default_rng(20261223);means=[]; rates_out=[]; seeds=[]; paired=[]
    for fn in sorted(glob.glob("raw_*.npz")):
        with np.load(fn) as z:
            h=z["h"];a=z["a"];se=z["seeds"];im,e,c=int(z["income"]),float(z["noise"]),int(z["cap"])
            assert tuple(z["h_names"])==H and tuple(z["p_names"])==P and tuple(z["arms"])==ARMS
        v,rates=calc(h,a)
        for i,arm in enumerate(ARMS):
            for j,seed in enumerate(se):seeds.append((im,e,c,arm,int(seed),*v[i,j]))
        for split,sl in (("discover",slice(0,48)),("holdout",slice(48,72)),("all",slice(None))):
            vv=v[:,sl]
            for i,arm in enumerate(ARMS):
                means.append((im,e,c,arm,split,len(vv[i]),*vv[i].mean(0)))
                for k,(num,den) in rates.items():
                    n,d=num[i,sl].sum(),den[i,sl].sum()
                    rates_out.append((im,e,c,arm,split,k,n,d,100*n/d if d else "NA"))
            if split=="all":continue
            samp=rng.integers(len(vv[0]),size=(2000,len(vv[0])))
            for lhs,rhs in CONTRASTS:
                delta=vv[ARMS.index(lhs)]-vv[ARMS.index(rhs)]
                for k in METRICS:
                    x=delta[:,M.index(k)];lo,hi=np.quantile(x[samp].mean(1),(.025,.975))
                    paired.append((im,e,c,split,lhs,rhs,k,x.mean(),lo,hi,len(x)))
    def write(name,head,data):
        with open(name,"w",newline="") as f:
            w=csv.writer(f);w.writerow(head);w.writerows(data)
    write("summary090.csv",("income","noise","capacity","arm","split","n",*M),means)
    write("rates090.csv",("income","noise","capacity","arm","split","rate","num","den","percent"),rates_out)
    write("seeds090.csv",("income","noise","capacity","arm","seed",*M),seeds)
    write("paired090.csv",("income","noise","capacity","split","lhs","rhs","metric","delta","low95","high95","n"),paired)
    print(len(seeds),"trajectories",len(paired),"seed contrast intervals",len(rates_out),"pooled rates")
if __name__=="__main__":main()
