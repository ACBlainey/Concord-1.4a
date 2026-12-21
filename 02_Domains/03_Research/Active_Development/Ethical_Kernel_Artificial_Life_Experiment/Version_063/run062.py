"""V062 matched matrix. One reproducible compressed bundle per configuration."""
import csv,gzip,json,hashlib,os
from concurrent.futures import ProcessPoolExecutor,as_completed
from itertools import product
from pathlib import Path
from compare060 import cadence_config,cohort_metrics,f_signature,p_signature,arm_for
from model import simulate
from architecture062 import *
SCALES=("fine","broad"); AMPLITUDES=(55,65); AIDS=(0,4)
BRIDGE=tuple(range(1701,1711)); FRESH=tuple(range(1801,1811)); SEEDS=BRIDGE+FRESH
ROOT=Path(__file__).resolve().parent
TRACE=("tick","population","coverage_population_ticks","covered_agent_ticks","query_attempts","query_replies","publication_attempts","messages_sent","messages_received","messages_dropped","region_reports_received","region_novel_reports","remote_plans_started","region_remote_exploit_harvest","starvation_deaths","births","board_record_ticks","board_current_records","renewal_attempts")
IGNORE={"board_failed","peer_active","peer_attempted","peer_admitted","peer_dropped","peer_received","peer_region_sent","peer_region_received","peer_opportunity_sent","peer_opportunity_received","peer_lost_on_death"}
def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":")).encode()).hexdigest()
def run(job):
    s,amp,aid,seed,p=job
    cfg=cadence_config(s,aid,100,amp)
    r=simulate(cfg,seed,400,1,verify=True,world_class=CLASSES[p])
    h=r["history"];last=h[-1]
    weather=[h[t]["winter_weather"] for t in (80,160,240,320,400)]
    assert len(h)==401 and len(r["opportunities"])==50 and last["opportunity_input"]==2000
    assert weather[0]=="regular" and sorted(weather[1:])==["harsh","harsh","mild","mild"]
    assert abs(sum(t["regrowth_rate"] for t in h[1:])/400-.08*amp/100)<1e-9
    assert last["message_energy"]==0
    cnt=last["transfer_count"];assert cnt==last["transfer_cost"] and cnt<=last["energy_transferred"]<=aid*cnt
    if p=="none":
        assert all(last[k]==0 for k in ("messages_sent","messages_received","region_reports_received","covered_agent_ticks"))
    if p=="board_outage":
        assert all(h[t]["board_failed"]==int(START<=t<=END) for t in range(401))
        assert all(h[END][k]==h[START-1][k] for k in ("query_replies","publication_attempts"))
        assert h[END]["board_current_records"]==0
    if p=="peer_outage":
        assert h[END]["messages_sent"]==h[START-2]["messages_sent"]
        assert h[END]["messages_received"]==h[START-1]["messages_received"]
    meta=dict(scale=s,amplitude=amp,policy=p,frequency=100.0,fanout=1,aid_cap=aid,rotation="expiry",breeding=0,arm=arm_for("truthful",aid),strategy=cfg.strategy,information=cfg.information_mode,seed_set="bridge" if seed in BRIDGE else "fresh",seed=seed,weather_sequence=";".join(weather))
    pop=sum(t["population"] for t in h)
    summary=dict(**meta,population_ticks=pop,survived=r["survived_horizon"],extinction_tick=r["extinction_tick"],peak_population=r["peak_population"],starvation_per_1000_pop_ticks=1000*last["starvation_deaths"]/pop,**cohort_metrics(r),**last)
    return dict(summary=summary,trace=[[t.get(k,0) for k in TRACE] for t in h],pre79=digest([{k:v for k,v in t.items() if k not in IGNORE} for t in h[:80]]),pre80=digest([{k:v for k,v in t.items() if k not in IGNORE} for t in h[:81]]),signature=digest([f_signature(r["founders"]),p_signature(r),weather]),founders=r["founders"],opportunities=r["opportunities"],lifetimes=r["lifetimes"],facilities=r["facilities"],sampled_history=h[::20])
def batch(job):
    s,amp,p=job
    path=ROOT/"results"/f"{s}_{amp}_{p}.json.gz"
    if path.exists():
        with gzip.open(path,"rt") as f:assert len(json.load(f))==40
        return str(path)
    rows=[run((s,amp,aid,seed,p)) for aid,seed in product(AIDS,SEEDS)]
    tmp=path.with_suffix(".tmp")
    with gzip.open(tmp,"wt",compresslevel=5) as f:json.dump(rows,f,separators=(",",":"))
    tmp.replace(path)
    return str(path)
def main():
    (ROOT/"results").mkdir(exist_ok=True)
    jobs=list(product(SCALES,AMPLITUDES,POLICIES))
    with ProcessPoolExecutor(max_workers=int(os.environ.get("WORKERS","8"))) as pool:
        tasks=[pool.submit(batch,j) for j in jobs]
        for i,f in enumerate(as_completed(tasks),1):
            print(i,"/20",f.result(),flush=True)
if __name__=="__main__":main()
