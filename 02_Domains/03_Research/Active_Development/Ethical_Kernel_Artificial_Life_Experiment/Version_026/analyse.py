"""Pooled seasonal outcomes, at-risk window summaries, and matched contrasts."""
import csv,gzip,statistics as st
from pathlib import Path
from itertools import product
def read(p):
    with (gzip.open if p.suffix==".gz" else open)(p,"rt",newline="") as f:return list(csv.DictReader(f))
def write(p,rows):
    p=Path(p)
    with (gzip.open if p.suffix==".gz" else open)(p,"wt",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def main():
    summary=[];windows=[];pulses=[]
    for scale,climate in product(("fine","broad"),("constant","moderate","severe")):
        d=Path(f"comparison_{scale}_{climate}")
        summary+=read(d/"summary.csv");windows+=read(d/"windows.csv");pulses+=read(d/"episodes.csv.gz")
    assert len(summary)==360 and len(windows)==3600
    # Same exogenous centre draws for all climates and behaviours; matched quantities within climates.
    sig={}
    for r in pulses:
        k=(r["scale"],r["seed"],r["tick"]);v=(r["x"],r["y"]);assert sig.setdefault(k,v)==v
    write("all_windows.csv.gz",windows)
    key=lambda r:(r["scale"],r["seed"],r["climate"],r["mode"],r["provision"])
    index={key(r):r for r in summary}
    metrics=("population_ticks","population","starvation_deaths","births","opportunity_input","opportunity_recovered","energy_regrown","renewal_attempts","renewal_blocked","actual_consumption","preservation_deposited","preservation_consumed","preservation_aged_consumed","preservation_expired","preservation_cost","preservation_stock","preservation_starvation_averted","joint_formed","facility_setup")
    avg=[];season=[];paired=[];contrasts=[]
    for climate,mode,provision in product(("constant","moderate","severe"),("none","joint"),("none","private","shared")):
        g=[r for r in summary if (r["climate"],r["mode"],r["provision"])==(climate,mode,provision)]
        w=[r for r in windows if (r["climate"],r["mode"],r["provision"])==(climate,mode,provision)]
        assert len(g)==20 and len(w)==200
        mean=lambda k:st.mean(float(r[k]) for r in g)
        win=[r for r in w if r["season"]=="winter"];risk=[r for r in win if int(r["start_population"])>0]
        row=dict(climate=climate,mode=mode,provision=provision,n=len(g),survived=sum(r["survived"]=="True" for r in g),first_winter_survived=sum(int(r["end_population"])>0 for r in win if r["year"]=="1"),winter_windows_at_risk=len(risk),winter_extinctions=sum(int(r["end_population"])==0 for r in risk),mean_winter_retention=st.mean(float(r["retention"]) for r in risk) if risk else None,
            winter_consumed=st.mean(sum(int(x["preservation_consumed"]) for x in win if key(x)==key(r)) for r in g),winter_aged_consumed=st.mean(sum(int(x["preservation_aged_consumed"]) for x in win if key(x)==key(r)) for r in g),starvation_rate=1000*mean("starvation_deaths")/mean("population_ticks"),**{"mean_"+k:mean(k) for k in metrics})
        avg.append(row)
        print(climate,mode,provision,"alive",row["survived"],"first winter",row["first_winter_survived"],"pop ticks",round(mean("population_ticks"),1),"win retention",round(row["mean_winter_retention"],3) if risk else None,"winter consumed",round(row["winter_consumed"],1),"starve rate",round(row["starvation_rate"],2))
        for year in range(1,6):
          for phase in ("summer","winter"):
            xs=[r for r in w if int(r["year"])==year and r["season"]==phase];rs=[r for r in xs if int(r["start_population"])>0]
            m=lambda k:st.mean(float(r[k]) for r in xs)
            season.append(dict(climate=climate,mode=mode,provision=provision,year=year,season=phase,n=20,at_risk=len(rs),alive_end=sum(int(r["end_population"])>0 for r in xs),
                mean_start=m("start_population"),mean_end=m("end_population"),mean_nadir=m("nadir"),mean_retention=st.mean(float(r["retention"]) for r in rs) if rs else None,mean_population_ticks=m("population_ticks"),mean_stock_start=m("start_stock"),mean_stock_end=m("end_stock"),mean_preserved_used=m("preservation_consumed"),mean_preserved_beyond=m("preservation_aged_consumed"),mean_starvation=m("starvation_deaths"),starvation_rate=1000*sum(int(r["starvation_deaths"]) for r in xs)/sum(int(r["population_ticks"]) for r in xs) if sum(int(r["population_ticks"]) for r in xs) else None))
    comps=[]
    for c in ("constant","moderate","severe"):
        comps += [((c,m,p),(c,m,b)) for m in ("none","joint") for p,b in (("private","none"),("shared","none"),("shared","private"))]
        comps += [((c,"joint",p),(c,"none",p)) for p in ("none","private","shared")]
    comps += [((c,m,p),("constant",m,p)) for c,m,p in product(("moderate","severe"),("none","joint"),("none","private","shared"))]
    for t,b in comps:
        g=[r for r in summary if key(r)[2:]==t];rs=[index[(*key(r)[:2],*b)] for r in g]
        for x,y in zip(g,rs):
            paired.append(dict(scale=x["scale"],seed=x["seed"],climate=t[0],mode=t[1],provision=t[2],base_climate=b[0],base_mode=b[1],base_provision=b[2],survived=x["survived"],base_survived=y["survived"],**{k+"_delta":float(x[k])-float(y[k]) for k in metrics}))
        m=lambda k:st.mean(float(r[k]) for r in g);bm=lambda k:st.mean(float(r[k]) for r in rs)
        contrasts.append(dict(climate=t[0],mode=t[1],provision=t[2],base_climate=b[0],base_mode=b[1],base_provision=b[2],n=len(g),survived=sum(x["survived"]=="True" for x in g),base_survived=sum(x["survived"]=="True" for x in rs),survival_positive=sum(x["survived"]=="True" and y["survived"]!="True" for x,y in zip(g,rs)),survival_negative=sum(x["survived"]!="True" and y["survived"]=="True" for x,y in zip(g,rs)),population_pct=100*(m("population_ticks")-bm("population_ticks"))/bm("population_ticks") if bm("population_ticks") else None,population_positive=sum(float(x["population_ticks"])>float(y["population_ticks"]) for x,y in zip(g,rs)),**{k+"_delta":m(k)-bm(k) for k in metrics}))
    write("outcomes.csv",avg);write("season_windows.csv",season);write("contrasts.csv",contrasts);write("paired_deltas.csv",paired)
if __name__=="__main__":main()
