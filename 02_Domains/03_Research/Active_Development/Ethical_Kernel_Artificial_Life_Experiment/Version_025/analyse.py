"""Aggregate fixed 40-seed contrasts and infrastructure × group interaction."""
import csv,statistics as st
from pathlib import Path
from itertools import product
def read(p):
    with open(p,newline="") as f:return list(csv.DictReader(f))
def write(p,rows):
    with open(p,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
    strata=[];pairs=[];summary=[]
    for sc,ss in product(("fine","broad"),("independent","sharing")):
        d=Path(f"comparison_{sc}_12_{ss}")
        strata+=read(d/"aggregate.csv");pairs+=read(d/"pairs.csv");summary+=read(d/"summary.csv")
    assert len(summary)==240
    write("strata.csv",strata);write("paired_deltas.csv",pairs)
    key=lambda r:(r["scale"],r["strategy"],r["seed"],r["mode"],r["infrastructure"])
    d={key(r):r for r in summary}
    kfields=("population_ticks","opportunity_recovered","opportunity_expired","energy_eaten","actual_consumption","starvation_deaths","births","preservation_deposited","preservation_consumed","preservation_expired","preservation_lost","preservation_cost","preservation_stock","preservation_aged_consumed","preservation_age_sum","preservation_starvation_averted","joint_formed","joint_harvest","facility_setup","facility_reuse","facility_cross_user","facility_reimbursed","facility_processed","facility_capacity_closed","facility_expiry_closed")
    rows=[];inter=[]
    for m,p,bm,bp in dict.fromkeys((r["mode"],r["infrastructure"],r["comparator_mode"],r["comparator_infrastructure"]) for r in strata):
        g=[r for r in summary if r["mode"]==m and r["infrastructure"]==p];b=[d[(*key(r)[:3],bm,bp)] for r in g]
        mean=lambda k:st.mean(float(r[k]) for r in g);base=lambda k:st.mean(float(r[k]) for r in b);delta=lambda k:mean(k)-base(k)
        row=dict(mode=m,infrastructure=p,comparator_mode=bm,comparator_infrastructure=bp,n=len(g),survived=sum(r["survived"]=="True" for r in g),population_pct=100*delta("population_ticks")/base("population_ticks"),
                 pop_positive=sum(float(x["population_ticks"])>float(y["population_ticks"]) for x,y in zip(g,b)),starvation_per_1000=1000*mean("starvation_deaths")/mean("population_ticks"),baseline_starvation_per_1000=1000*base("starvation_deaths")/base("population_ticks"),
                 recovery_fraction=mean("opportunity_recovered")/2520,cost_per_deposit=mean("preservation_cost")/mean("preservation_deposited") if mean("preservation_deposited") else None,cost_per_consumed=mean("preservation_cost")/mean("preservation_consumed") if mean("preservation_consumed") else None,facility_utilisation=mean("facility_processed")/(8*mean("facility_setup")) if mean("facility_setup") else None,consumed_fraction=mean("preservation_consumed")/mean("preservation_deposited") if mean("preservation_deposited") else None,mean_age_when_consumed=mean("preservation_age_sum")/mean("preservation_consumed") if mean("preservation_consumed") else None,
                 **{"mean_"+k:mean(k) for k in kfields},**{"delta_"+k:delta(k) for k in kfields})
        rows.append(row);print(m,p,"vs",bm,bp,"pop%",round(row["population_pct"],3),"recovered",round(mean("opportunity_recovered"),2),"deposited",round(mean("preservation_deposited"),2),"consumed",round(mean("preservation_consumed"),2),"beyond",round(mean("preservation_aged_consumed"),2),"cost",round(mean("preservation_cost"),2),"starved delta",round(delta("starvation_deaths"),2),"survived",row["survived"])
    for sc,ss,seed in product(("fine","broad"),("independent","sharing"),map(str,range(1,11))):
        for p,bp in (("shared","private"),("shared","legacy"),("private","legacy")):
            delta=lambda m,k:float(d[sc,ss,seed,m,p][k])-float(d[sc,ss,seed,m,bp][k])
            inter.append(dict(scale=sc,strategy=ss,seed=seed,infrastructure=p,comparator=bp,**{k+"_interaction":delta("joint",k)-delta("none",k) for k in kfields}))
    write("contrasts.csv",rows);write("interactions.csv",inter)
    for p,bp in (("shared","private"),("shared","legacy"),("private","legacy")):
        g=[r for r in inter if r["infrastructure"]==p and r["comparator"]==bp]
        print("interaction",p,bp,[(k,round(st.mean(r[k+"_interaction"] for r in g),3)) for k in ("population_ticks","preservation_cost","preservation_aged_consumed","actual_consumption","starvation_deaths")])
if __name__=="__main__":main()
