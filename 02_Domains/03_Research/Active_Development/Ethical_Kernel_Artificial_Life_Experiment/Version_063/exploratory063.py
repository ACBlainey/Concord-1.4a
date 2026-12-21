"""Post-analysis exploratory check: total (not only remote-plan) harvest.
Not a preregistered endpoint; does not distinguish substitution from causality.
"""
import csv,gzip,json
from itertools import product
from run063 import ROOT,POPS,POLICIES,SCALES,TRACE
rows=[];ci=TRACE.index("coverage_population_ticks")
for pop,p in product(POPS,POLICIES):
    runs=[]
    for s in SCALES:
        with gzip.open(ROOT/"results"/f"{s}_{pop}_{p}.json.gz","rt") as f:runs.extend(json.load(f))
    for t in (40,400):
        harvest=sum(x["sampled_history"][t//20]["energy_eaten"] for x in runs)
        exposure=sum(x["trace"][t][ci] for x in runs)
        rows.append(dict(founding_population=pop,policy=p,end_tick=t,runs=len(runs),total_harvest=harvest,live_actor_ticks=exposure,harvest_per_1000_actor_ticks=1000*harvest/exposure))
with open(ROOT/"exploratory_total_harvest063.csv","w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
