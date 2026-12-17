"""V027 factorial paired analysis, preserving both directions of each effect."""
import csv,gzip,statistics as st
from pathlib import Path
from itertools import product
from compare import read,write
def main():
    summary=[];windows=[]
    for scale,climate in product(("fine","broad"),("moderate","severe")):
        d=Path(f"comparison_{scale}_{climate}")
        summary+=read(d/"summary.csv");windows+=read(d/"windows.csv")
    assert len(summary)==320 and len(windows)==3200
    key=lambda r:(r["scale"],r["seed"],r["climate"],r["mode"],r["arm"])
    idx={key(r):r for r in summary};assert len(idx)==320
    first={key(r):r for r in windows if r["year"]=="1" and r["season"]=="winter"}
    for r in summary:
        w=first[key(r)]
        for k in ("start_population","end_population","start_stock","start_stock_per_capita","preservation_consumed","starvation_deaths"):
            r["first_winter_"+k]=w[k]
        r["first_winter_survived"]=int(int(w["end_population"])>0)
        r["survival"]=int(r["survived"]=="True")
    metrics=("survival","population_ticks","population","births","breeding_blocked","starvation_deaths","preservation_deposited","preservation_consumed","preservation_expired","preservation_cost","preservation_stock","first_winter_survived","first_winter_start_population","first_winter_end_population","first_winter_start_stock","first_winter_preservation_consumed","first_winter_starvation_deaths")
    arms=("baseline","breeding","planning","combined")
    outcomes=[];contrasts=[];paired=[];season=[]
    for climate,mode in product(("moderate","severe"),("none","joint")):
      for arm in arms:
        g=[r for r in summary if key(r)[2:]==(climate,mode,arm)];assert len(g)==20
        row=dict(climate=climate,mode=mode,arm=arm,n=20,**{k:st.mean(float(r[k]) for r in g) for k in metrics})
        row["survived"]=sum(r["survival"] for r in g);row["first_winter_alive"]=sum(r["first_winter_survived"] for r in g)
        stock=[float(r["first_winter_start_stock_per_capita"]) for r in g if r["first_winter_start_stock_per_capita"]!=""]
        row["first_winter_stock_per_capita"]=st.mean(stock) if stock else None
        outcomes.append(row);print(climate,mode,arm,row["survived"],row["first_winter_alive"],round(row["population_ticks"]),round(row["first_winter_start_population"],1),round(row["first_winter_start_stock"],1),round(row["first_winter_stock_per_capita"],3) if stock else None)
        for year,phase in product(range(1,6),("summer","winter")):
            xs=[r for r in windows if key(r)[2:]==(climate,mode,arm) and int(r["year"])==year and r["season"]==phase]
            assert len(xs)==20
            season.append(dict(climate=climate,mode=mode,arm=arm,year=year,season=phase,alive_end=sum(int(r["end_population"])>0 for r in xs),**{k:st.mean(float(r[k]) for r in xs) for k in ("start_population","end_population","start_stock","end_stock","births","starvation_deaths","preservation_consumed","preservation_expired")}))
      for label,terms in (("breeding_alone",(("breeding",1),("baseline",-1))),("planning_alone",(("planning",1),("baseline",-1))),("combined_vs_baseline",(("combined",1),("baseline",-1))),("breeding_with_planning",(("combined",1),("planning",-1))),("planning_with_breeding",(("combined",1),("breeding",-1))),("interaction",(("combined",1),("breeding",-1),("planning",-1),("baseline",1)))):
        rows=[]
        for scale,seed in product(("fine","broad"),map(str,range(1,11))):
            rows.append(dict(climate=climate,mode=mode,contrast=label,scale=scale,seed=seed,**{k:sum(weight*float(idx[scale,seed,climate,mode,arm][k]) for arm,weight in terms) for k in metrics}))
        paired.extend(rows);contrasts.append(dict(climate=climate,mode=mode,contrast=label,n=len(rows),**{k:st.mean(r[k] for r in rows) for k in metrics}))
    for name,rows in (("outcomes.csv",outcomes),("contrasts.csv",contrasts),("paired_deltas.csv",paired),("season_windows.csv",season),("all_windows.csv.gz",windows)):write(Path(name),rows)
if __name__=="__main__":main()
