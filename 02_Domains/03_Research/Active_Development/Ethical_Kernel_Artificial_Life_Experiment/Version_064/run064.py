"""V064 matched local communication-scope controllers."""
import csv,gzip,json,hashlib,os
from concurrent.futures import ProcessPoolExecutor,as_completed
from dataclasses import replace
from itertools import product
from pathlib import Path
from compare060 import cadence_config,cohort_metrics,f_signature,p_signature,arm_for
from model import simulate
from scope063 import NEW
from scope064 import *
SCALES=("fine","broad"); POPS=(8,24,60)
AMP=65; AID=4
BRIDGE=tuple(range(1901,1911)); FRESH=tuple(range(2001,2011)); SEEDS=BRIDGE+FRESH
ROOT=Path(__file__).resolve().parent
TRACE=("tick","population","coverage_population_ticks","covered_agent_ticks","query_attempts","query_replies","publication_attempts","messages_sent","messages_received","messages_dropped","region_reports_received","region_novel_reports","remote_plans_started","region_remote_exploit_harvest","starvation_deaths","births","board_record_ticks","board_current_records","board_evictions","board_capacity_rejections","renewal_attempts",*NEW[:4],"energy_eaten","send_distance_sum","fresh_region_age_sum","fresh_region_record_ticks",*NEW_SLOT)
def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":")).encode()).hexdigest()
def config(s,pop,p):
    return replace(cadence_config(s,AID,100,AMP),initial_population=pop,message_range=int(p[4:]) if p.startswith("peer") else 18)
def run(job):
    s,pop,seed,p=job;cfg=config(s,pop,p)
    r=simulate(cfg,seed,400,1,verify=True,world_class=CLASSES[p]);h=r["history"];last=h[-1]
    weather=[h[t]["winter_weather"] for t in (80,160,240,320,400)]
    assert len(h)==401 and len(r["opportunities"])==50 and last["opportunity_input"]==2000
    assert weather[0]=="regular" and sorted(weather[1:])==["harsh","harsh","mild","mild"]
    assert abs(sum(t["regrowth_rate"] for t in h[1:])/400-.08*AMP/100)<1e-9
    assert last["message_energy"]==0 and h[0]["population"]==pop
    cnt=last["transfer_count"];assert cnt==last["transfer_cost"] and cnt<=last["energy_transferred"]<=AID*cnt
    assert len(r["founders"])==pop
    kind="peer"
    scope=cfg.message_range
    meta=dict(scale=s,amplitude=AMP,policy=p,frequency=100.0,fanout=1,aid_cap=AID,rotation="expiry",breeding=0,arm=arm_for("truthful",AID),strategy=cfg.strategy,information=cfg.information_mode,seed_set="bridge" if seed in BRIDGE else "fresh",seed=seed,weather_sequence=";".join(weather))
    pt=sum(t["population"] for t in h)
    summary=dict(**meta,population_ticks=pt,survived=r["survived_horizon"],extinction_tick=r["extinction_tick"],peak_population=r["peak_population"],starvation_per_1000_pop_ticks=1000*last["starvation_deaths"]/pt,**cohort_metrics(r),**last,founding_population=pop,architecture=kind,scope=scope)
    return dict(summary=summary,trace=[[t.get(k,0) for k in TRACE] for t in h],founder_signature=digest(f_signature(r["founders"])),exogenous_signature=digest([last["food_map_sha256"],p_signature(r),weather]),founders=r["founders"],opportunities=r["opportunities"],lifetimes=r["lifetimes"],facilities=r["facilities"],sampled_history=h[::20])
def batch(job):
    s,pop,p=job;path=ROOT/"results"/f"{s}_{pop}_{p}.json.gz"
    if path.exists():
        with gzip.open(path,"rt") as f:assert len(json.load(f))==20
        return str(path)
    rows=[run((s,pop,seed,p)) for seed in SEEDS]
    tmp=path.with_suffix(".tmp")
    with gzip.open(tmp,"wt",compresslevel=5) as f:json.dump(rows,f,separators=(",",":"))
    tmp.replace(path)
    return str(path)
def main():
    (ROOT/"results").mkdir(exist_ok=True);jobs=list(product(SCALES,POPS,POLICIES))
    with ProcessPoolExecutor(max_workers=int(os.environ.get("WORKERS","8"))) as pool:
        tasks=[pool.submit(batch,j) for j in jobs]
        for i,f in enumerate(as_completed(tasks),1):print(i,"/42",f.result(),flush=True)
if __name__=="__main__":main()
