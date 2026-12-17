"""Summarise primary and prespecified sensitivity strata; no post-hoc filtering."""
import csv,gzip,statistics as st
from pathlib import Path
from itertools import product
def read(p):
    with (gzip.open if p.suffix==".gz" else open)(p,"rt",newline="") as f:return list(csv.DictReader(f))
def write(p,rows):
    with open(p,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
    agg=[];pairs=[];summ=[];groups=[]
    for scale,strategy in product(("fine","broad"),("independent","sharing")):
        d=Path(f"comparison_{scale}_12_{strategy}")
        agg+=read(d/"aggregate.csv");pairs+=read(d/"pairs.csv");summ+=read(d/"summary.csv");groups+=read(d/"groups.csv.gz")
    write("strata.csv",agg);write("paired_deltas.csv",pairs)
    rows=[]
    for life,cad,panel in ((6,1,"primary"),(6,1,"sensitivity"),(6,5,"sensitivity"),(12,1,"sensitivity"),(12,5,"sensitivity")):
        subset=[x for x in summ if int(x["lifetime"])==life and int(x["cadence"])==cad and (panel=="primary" or (x["strategy"]=="sharing" and int(x["seed"])<=10))]
        data={(x["scale"],x["strategy"],x["seed"],x["mode"]):x for x in subset}
        for mode,base in (("alert","none"),("joint","none"),("joint","alert")):
            target=[x for x in subset if x["mode"]==mode];reference=[data[x["scale"],x["strategy"],x["seed"],base] for x in target]
            assert target and len(target)==len(reference)
            m=lambda k:st.mean(float(x[k]) for x in target)
            bm=lambda k:st.mean(float(x[k]) for x in reference)
            delta=lambda k:m(k)-bm(k)
            g=[x for x in groups if int(x["lifetime"])==life and int(x["cadence"])==cad and (panel=="primary" or (x["strategy"]=="sharing" and int(x["seed"])<=10))] if mode=="joint" else []
            s=lambda k:sum(int(x[k]) for x in g)
            row=dict(panel=panel,lifetime=life,cadence=cad,mode=mode,comparator=base,n=len(target),survived=sum(x["survived"]=="True" for x in target),
                population=m("population_ticks"),population_delta=delta("population_ticks"),population_pct=100*delta("population_ticks")/bm("population_ticks"),
                recovery=m("opportunity_recovered"),recovery_pct=100*m("opportunity_recovered")/2520,recovery_delta=delta("opportunity_recovered"),
                recovery_positive=sum(float(a["opportunity_recovered"])>float(b["opportunity_recovered"]) for a,b in zip(target,reference)),
                population_positive=sum(float(a["population_ticks"])>float(b["population_ticks"]) for a,b in zip(target,reference)),
                starvation=m("starvation_deaths"),starvation_delta=delta("starvation_deaths"),expired=m("opportunity_expired"),remote_actions=m("opportunity_remote_actions"),
                total_harvest=m("energy_eaten"),total_harvest_delta=delta("energy_eaten"),alerts=m("alert_sent"),accepted=m("alert_accepted"),groups=m("joint_formed"),
                group_arrivals=m("joint_arrivals"),group_harvest=m("joint_harvest"),group_actions=m("joint_actions"),
                arrival_delay=m("joint_arrival_delay")/m("joint_arrivals") if m("joint_arrivals") else None,
                first_harvest_delay=m("joint_harvest_delay")/m("joint_harvest_first") if m("joint_harvest_first") else None,
                initial_members=s("initial_members"),members_arrived=s("arrivals"),members_harvested=s("harvesters"),groups_two_harvesters=sum(int(x["harvesters"])>=2 for x in g))
            rows.append(row)
            print(panel,life,cad,mode,base,"n",row["n"],"recover",round(row["recovery_pct"],2),"delta",round(row["recovery_delta"],2),"pop%",round(row["population_pct"],3),"starve delta",round(row["starvation_delta"],2),"group",round(row["groups"],2),"group harvest",round(row["group_harvest"],2),"survive",row["survived"])
    write("contrasts.csv",rows)
if __name__=="__main__":main()
