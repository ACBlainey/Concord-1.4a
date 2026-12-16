"""Collective stewardship across hybrid contribution rates, matched to Versions 008 and 009."""
import argparse, csv, gzip, hashlib, json, statistics
from dataclasses import asdict
from pathlib import Path
from model import Config, simulate, VERSION, TREATMENTS

SEASON_LENGTH=50
# Fixed before running: same mean renewal opportunity .16 per cell/tick as controls.
SCENARIOS={"moderate":(.28,.04),"severe":(.32,0.)}
HORIZON=500
SEEDS=tuple(range(1,21))
RATES=(10,20,40,60,100)

def write_csv(path, rows):
    with path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader();w.writerows(rows)

def read_rows(path):
    opener=gzip.open if path.suffix==".gz" else open
    with opener(path,"rt",newline="",encoding="utf-8") as f:return list(csv.DictReader(f))

def mean(values):
    v=[x for x in values if x is not None]
    return statistics.mean(v) if v else None

def measures(history, start, duration):
    """Exact end-of-tick observations; recovery is first crossing, not sustained."""
    end = start + duration
    pre = history[start]["population"]
    finish = history[end]["population"]
    nadir = min(v["population"] for v in history[start:end+1])
    recovered = next((v["tick"]-end for v in history[end:] if pre>0 and v["population"]>=pre), None)
    return dict(pre_population=pre, end_population=finish, minimum_population=nadir,
                end_fraction=finish/pre if pre else None,
                nadir_fraction=nadir/pre if pre else None,
                shock_end_alive=finish>0, recovered_ticks=recovered,
                recovery_success=recovered is not None,
                shock_starvation_deaths=history[end]["starvation_deaths"]-history[start]["starvation_deaths"],
                pre_food=history[start]["food"], end_food=history[end]["food"])

def cycles(history, length=SEASON_LENGTH):
    """Each summer/winter window counted even after extinction; no resurrection."""
    out=[]
    for i,start in enumerate(range(0,len(history)-1,2*length),1):
        summer=start+length; end=start+2*length
        if end>=len(history):break
        initial=history[start]; before=history[summer]; after=history[end]
        next_summer=history[end:min(end+length,len(history)-1)+1]
        recovered=(next((v["tick"]-end for v in next_summer
                         if before["population"]>0 and v["population"]>=before["population"]),None)
                   if end+length<len(history) else None)
        out.append(dict(year=i,start_tick=start,summer_end_tick=summer,winter_end_tick=end,
                        start_population=initial["population"],pre_winter_population=before["population"],
                        winter_end_population=after["population"],winter_minimum=min(v["population"] for v in history[summer:end+1]),
                        winter_survived=after["population"]>0,recovery_observable=end+length<len(history),
                        next_summer_recovered=recovered is not None if end+length<len(history) else None,
                        next_summer_recovery_ticks=recovered,
                        pre_winter_store=before.get("stored_energy",0),winter_end_store=after.get("stored_energy",0),
                        pre_winter_pool=before.get("pool_energy",0),winter_end_pool=after.get("pool_energy",0),
                        summer_regrowth=before.get("energy_regrown",0)-initial.get("energy_regrown",0),
                        winter_regrowth=after.get("energy_regrown",0)-before.get("energy_regrown",0),
                        winter_withdrawals=after.get("storage_withdrawn",0)-before.get("storage_withdrawn",0)))
    return out


MODES={"random":("random",0),"personal":("personal",0),
       "truthful_free":("truthful",0),"truthful_costly":("truthful",1),"sham_costly":("sham",1)}
REGIMES={"scarce":.08,"reference":.16}
STRATEGIES=("independent","sharing")

def main():
    p=argparse.ArgumentParser(description="Local information exchange, matched sensing and material assistance")
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--baseline-root",type=Path,required=True,help="Version_003 directory")
    p.add_argument("--reference-root",type=Path,required=True,help="Version_004 directory")
    p.add_argument("--regime",choices=REGIMES,required=True)
    p.add_argument("--strategy",choices=STRATEGIES,required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=False)
    path=a.baseline_root/"comparison_001"
    manifest=json.loads((path/"manifest.json").read_text())
    assert manifest["version"]=="0.3.0" and manifest["regimes"][a.regime]==REGIMES[a.regime]
    assert manifest["seeds"]==list(SEEDS)
    for k,v in manifest["base_config"].items():assert asdict(Config()).get(k)==v,(k,v)
    samples={(int(r["seed"]),int(r["tick"])):r for r in read_rows(path/"timeseries.csv.gz") if r["regime"]==a.regime and r["strategy"]==a.strategy}
    hashes={f:hashlib.sha256((path/f).read_bytes()).hexdigest() for f in ("manifest.json","timeseries.csv.gz")}
    ref={};ref_hash=None
    if a.regime=="reference":
        f=a.reference_root/"comparison_001"/"population_trajectories.csv.gz"
        ref={int(r["seed"]):r for r in read_rows(f) if r["scenario"]=="control" and r["strategy"]==a.strategy}
        ref_hash=hashlib.sha256(f.read_bytes()).hexdigest()
    rows=[];series=[];traj=[];founders=[];pairs=[];controls={};starts={};verified=0
    for label,(mode,cost) in MODES.items():
        for seed in SEEDS:
            cfg=Config(regrowth=REGIMES[a.regime],strategy=a.strategy,information_mode=mode,message_cost=cost)
            r=simulate(cfg,seed,HORIZON,1,verify=True);h=r["history"];f=r["founders"];v=h[-1]
            sig=[tuple(x[j] for j in ("id","x","y","strategy","initial_local_food","low_opportunity")) for x in f]
            if label=="random":
                starts[seed]=sig
                for t in h:
                    s=samples.get((seed,t["tick"]))
                    if s:assert all(val==("" if t[k] is None else str(t[k])) for k,val in s.items() if k in t),(seed,t["tick"])
                    if ref:assert str(t["population"])==ref[seed][str(t["tick"])]
                verified+=1
            else:assert sig==starts[seed]
            meta=dict(regime=a.regime,strategy=a.strategy,information_treatment=label,seed=seed)
            low=[x for x in f if x["low_opportunity"]];other=[x for x in f if not x["low_opportunity"]]
            def alive75(xs):return sum(x["death_tick"] is None or x["death_tick"]>75 for x in xs)
            counts=dict(low_alive75=alive75(low),other_alive75=alive75(other),
                        low_lifespan=mean(x["age"] for x in low),other_lifespan=mean(x["age"] for x in other),
                        low_starved=sum(x["death_cause"]=="starvation" for x in low),other_starved=sum(x["death_cause"]=="starvation" for x in other))
            row=dict(**meta,survived_horizon=r["survived_horizon"],extinction_tick=r["extinction_tick"],
                   population_ticks=sum(t["population"] for t in h),peak_population=r["peak_population"],**counts,**v)
            rows.append(row)
            if label=="personal":controls[seed]=row
            if label not in ("random","personal"):
                z=controls[seed]
                pairs.append(dict(**meta,survival_delta=int(row["survived_horizon"])-int(z["survived_horizon"]),
                    population_tick_delta=row["population_ticks"]-z["population_ticks"],
                    population_delta=v["population"]-z["population"],harvest_delta=v["energy_eaten"]-z["energy_eaten"],
                    low_alive75_delta=counts["low_alive75"]-z["low_alive75"],other_alive75_delta=counts["other_alive75"]-z["other_alive75"]))
            series.extend(dict(**meta,**t) for t in h if t["tick"]%25==0)
            traj.append(dict(**meta,**{str(t["tick"]):t["population"] for t in h}))
            founders.extend(dict(**meta,**{("founder_strategy" if k=="strategy" else k):val for k,val in x.items()}) for x in f)
        print(a.regime,a.strategy,label,"20 complete",flush=True)
    for name,data in (("summary.csv",rows),("timeseries.csv",series),("population_trajectories.csv",traj),("founders.csv",founders),("paired_deltas.csv",pairs)):
        write_csv(a.out/name,data)
    agg=[]
    for label in MODES:
        g=[x for x in rows if x["information_treatment"]==label]
        def m(k):return mean(x[k] for x in g)
        def ratio(num,den):
            d=sum(x[den] for x in g);return sum(x[num] for x in g)/d if d else None
        agg.append(dict(regime=a.regime,strategy=a.strategy,information_treatment=label,runs=len(g),
            surviving=sum(x["survived_horizon"] for x in g),mean_population=m("population"),mean_population_ticks=m("population_ticks"),
            mean_harvest=m("energy_eaten"),mean_messages=m("messages_sent"),mean_message_energy=m("message_energy"),
            mean_novel_reports=m("novel_reports"),mean_redundant_reports=m("redundant_reports"),
            accuracy_at_receipt=ratio("report_accuracy","report_accuracy_checks"),
            mean_known_cells=ratio("known_cell_sum","movement_decisions"),
            mean_remote_known_cells=ratio("remote_known_cell_sum","movement_decisions"),
            remote_choice_fraction=ratio("remote_choices","movement_decisions"),
            remote_changed_fraction=ratio("remote_changed_choices","movement_decisions"),
            remote_target_actual_food=ratio("remote_target_food","remote_choices"),
            remote_target_reported_food=ratio("remote_target_reported","remote_choices"),
            remote_choice_age=ratio("remote_target_age","remote_choices"),
            mean_low_alive75=m("low_alive75"),mean_other_alive75=m("other_alive75"),
            mean_low_lifespan=m("low_lifespan"),mean_other_lifespan=m("other_lifespan")))
    write_csv(a.out/"aggregate.csv",agg)
    (a.out/"manifest.json").write_text(json.dumps(dict(version=VERSION,regime=a.regime,regrowth=REGIMES[a.regime],
        strategy=a.strategy,modes=MODES,base_config=asdict(Config()),steps=HORIZON,seeds=SEEDS,verified_random=verified,
        verified_random_full_trajectory=bool(ref),baseline_hashes=hashes,reference_trajectory_hash=ref_hash,sample_every=25),indent=2)+"\n")

if __name__=="__main__":main()
