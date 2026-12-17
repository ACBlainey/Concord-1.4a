"""Matched longitudinal contrasts, 100-tick windows and four 500-tick periods."""
import csv,statistics as st
from pathlib import Path
from itertools import product
def read(p):
    with open(p,newline="") as f:return list(csv.DictReader(f))
def write(p,rows):
    with open(p,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
    windows=[];summary=[]
    for sc,ss in product(("fine","broad"),("independent","sharing")):
        path=Path(f"comparison_{sc}_12_{ss}")
        windows+=read(path/"windows.csv");summary+=read(path/"summary.csv")
    keys=("scale","strategy","seed","mode")
    runs={tuple(r[k] for k in keys):r for r in summary}
    assert len(runs)==120 and len(windows)==2400
    write("all_windows.csv",windows)
    out=[];paired=[]
    for start,end in [(x,x+100) for x in range(0,2000,100)]+[(x,x+500) for x in range(0,2000,500)]+[(0,2000)]:
        group={}
        for r in windows:
            if int(r["start"])>=start and int(r["end"])<=end:group.setdefault(tuple(r[k] for k in keys),[]).append(r)
        s={k:dict(pop=st.mean(float(r["mean_population"]) for r in v),starve=sum(int(r["starvation_deaths"]) for r in v),births=sum(int(r["births"]) for r in v),harvest=sum(int(r["opportunity_recovered"]) for r in v),input=sum(int(r["opportunity_input"]) for r in v),end=int(v[-1]["final_population"])) for k,v in group.items()}
        for mode,base in (("alert","none"),("joint","none"),("joint","alert")):
            g=[(key,v,s[(*key[:3],base)]) for key,v in s.items() if key[3]==mode]
            for key,v,b in g:
                paired.append(dict(start=start,end=end,scale=key[0],strategy=key[1],seed=key[2],mode=mode,comparator=base,pop_delta=v["pop"]-b["pop"],starve_delta=v["starve"]-b["starve"],harvest_delta=v["harvest"]-b["harvest"],end_delta=v["end"]-b["end"]))
            mean=lambda k:st.mean(v[k] for _,v,_ in g);bmean=lambda k:st.mean(b[k] for _,_,b in g)
            delta=mean("pop")-bmean("pop")
            row=dict(start=start,end=end,mode=mode,comparator=base,n=len(g),population=mean("pop"),baseline=bmean("pop"),population_delta=delta,pct_delta=100*delta/bmean("pop") if bmean("pop") else None,positive=sum(v["pop"]>b["pop"] for _,v,b in g),negative=sum(v["pop"]<b["pop"] for _,v,b in g),
                end_population=mean("end"),base_end_population=bmean("end"),starvation=mean("starve"),baseline_starvation=bmean("starve"),starvation_per_1000=1000*sum(v["starve"] for _,v,_ in g)/sum(v["pop"]*(end-start) for _,v,_ in g),baseline_starvation_per_1000=1000*sum(b["starve"] for _,_,b in g)/sum(b["pop"]*(end-start) for _,_,b in g),births=mean("births"),baseline_births=bmean("births"),recovery=mean("harvest"),baseline_recovery=bmean("harvest"),recovery_pct=100*mean("harvest")/mean("input"),baseline_recovery_pct=100*bmean("harvest")/bmean("input"))
            out.append(row)
            if end-start>=500:print(start,end,mode,base,'pop',round(row["population"],3),'baseline',round(row["baseline"],3),'change%',round(row["pct_delta"],3),'positive',row["positive"],'starvation rates',round(row["starvation_per_1000"],2),round(row["baseline_starvation_per_1000"],2),'recovery%',round(row["recovery_pct"],2),round(row["baseline_recovery_pct"],2))
    write("window_contrasts.csv",out);write("paired_window_deltas.csv",paired)
    for mode in ("none","alert","joint"):
        r=[v for k,v in runs.items() if k[3]==mode];print(mode,'survived',sum(x["survived"]=="True" for x in r),'end pop',st.mean(int(x["population"]) for x in r),'groups',st.mean(int(x["joint_formed"]) for x in r))
if __name__=="__main__":main()
