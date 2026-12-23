"""Independent aggregation of preregistered raw results and paired seed intervals."""
import csv,glob
import numpy as np
from model089 import H,P,PI,HI,ARMS,INCOMES,RATES
METRICS=("survival","poorest_survival","trades","eligible","refused","repeat","total_wealth","private_wealth","public_pool","client_net","production_net","case_cost","repair","obligation","coverage","unmet_repair","failures","acknowledged","funded","unfunded","due_dead","pending","marked_survival","unmarked_survival","marked_private","unmarked_private","marked_provider_trades","unmarked_provider_trades","marked_repair_paid","unmarked_repair_paid","marked_client_net","unmarked_client_net")
CONTRASTS=(("accept6","disclose"),("accept2","disclose"),("accept4","disclose"),("case2","disclose"),("case5","disclose"),("accept6","case2"),("accept6","case5"),("accept6","automatic6"),("disclose","silent"),("accept6_blind","disclose_blind"),("accept6","accept6_blind"),("disclose","disclose_blind"),("mixed50","disclose"),("mixed50","mixed50_blind"))
BOOT_METRICS=("survival","poorest_survival","trades","repeat","total_wealth","client_net","production_net","case_cost","repair","obligation","unmet_repair")
def values(h,a):
    def s(k):return h[...,HI[k]].sum(axis=-1)
    def f(k):return h[..., -1,HI[k]]
    mark=a[...,PI["marked"]].astype(bool)
    def cohort(field,mark):return (a[...,PI[field]]*mark).sum(axis=-1)
    def cn(mark):return cohort("project_receipts",mark)+cohort("repair_received",mark)-cohort("client_stake",mark)
    claims=s("claims"); repair=s("repair")
    return np.stack((100*f("survivors")/60,100*f("poorest_alive")/15,s("accepted"),s("eligible"),s("refused"),s("repeat"),f("private")+f("pool"),f("private"),f("pool"),s("production")+repair-s("stake"),s("production")-s("processing"),s("case_cost"),repair,claims,np.divide(100*repair,claims,out=np.zeros_like(repair,dtype=float),where=claims>0),claims-repair,s("fail"),s("ack"),s("funded"),s("unfunded"),s("due_dead"),f("pending"),100*f("marked_alive")/30,100*f("unmarked_alive")/30,f("marked_private"),f("unmarked_private"),cohort("provider_trades",mark),cohort("provider_trades",~mark),cohort("repair_paid",mark),cohort("repair_paid",~mark),cn(mark),cn(~mark)),axis=-1)
def main():
    agg=[]; paired=[]; per=[]; curves=[]
    rng=np.random.default_rng(20261223)
    for fn in sorted(glob.glob("raw_*.npz")):
        z=np.load(fn)
        h,a=z["h"],z["a"]
        assert tuple(z["arms"])==ARMS and tuple(z["h_names"])==H and tuple(z["p_names"])==P
        m,p=int(z["income"]),float(z["pfail"])
        v=values(h,a)
        for ai,arm in enumerate(ARMS):
            for j,seed in enumerate(z["seeds"]): per.append((m,p,arm,int(seed),*v[ai,j]))
        for split,sl in (("discovery",slice(0,64)),("holdout",slice(64,96)),("all",slice(None))):
            vv=v[:,sl]
            for ai,arm in enumerate(ARMS):
                agg.append((m,p,arm,split,len(vv[ai]),*vv[ai].mean(0)))
                hh=h[ai,sl]
                for t in (0,3,7,11,15,23,31,39,47):
                    curves.append((m,p,arm,split,t+1,*hh[:,:t+1].sum(1).mean(0),*hh[:,t].mean(0)))
            if split=="all": continue
            idx=rng.integers(0,len(vv[0]),(2000,len(vv[0])))
            for left,right in CONTRASTS:
                d=vv[ARMS.index(left)]-vv[ARMS.index(right)]
                for k in BOOT_METRICS:
                    x=d[:,METRICS.index(k)]; low,high=np.quantile(x[idx].mean(1),[.025,.975])
                    paired.append((m,p,split,left,right,k,x.mean(),low,high,len(x)))
    def write(name,header,rows):
        with open(name,"w",newline="") as f:
            w=csv.writer(f);w.writerow(header);w.writerows(rows)
    write("summary089.csv",("income_max","pfail","arm","split","n",*METRICS),agg)
    write("paired089.csv",("income_max","pfail","split","left","right","metric","delta","low95","high95","n"),paired)
    write("seeds089.csv",("income_max","pfail","arm","seed",*METRICS),per)
    write("curves089.csv",("income_max","pfail","arm","split","round",*("cumulative_"+k for k in H),*("end_"+k for k in H)),curves)
    print(len(per),"trajectories",len(paired),"paired intervals",len(curves),"curve samples")
    for row in agg:
        if row[:2]==(3,.65) and row[3]=="all":
            print(row[2],dict(zip(METRICS,np.round(row[5:],2))))
if __name__=="__main__": main()
