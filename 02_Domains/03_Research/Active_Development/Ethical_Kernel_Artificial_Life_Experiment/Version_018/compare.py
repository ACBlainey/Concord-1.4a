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


CONTROLS={"personal":("personal",0,"cell"),"raw_free":("truthful",0,"cell"),"raw_costly":("truthful",1,"cell"),"regional_free":("truthful",0,"region"),"regional_costly":("truthful",1,"region"),"sham_costly":("sham",1,"cell")}
MODES={f"{prefix}_{error}":("truthful",1,kind,error) for prefix,kind in (("raw","cell"),("regional","region")) for error in ("noise","inflate","deflate")}
BASE={name:name.split("_")[0]+"_costly" for name in MODES}
REGIMES={"scarce":.08,"reference":.16}
STRATEGIES=("independent","sharing")

def main():
    p=argparse.ArgumentParser(description="Spatially heterogeneous renewal and information exchange")
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--baseline-root",type=Path,required=True,help="Version_017 directory")
    p.add_argument("--landscape",choices=("fixed","shifting"),required=True)
    p.add_argument("--regime",choices=REGIMES,required=True)
    p.add_argument("--strategy",choices=STRATEGIES,required=True)
    p.add_argument("--scale",choices=("fine","broad"),required=True)
    p.add_argument("--reach",type=int,choices=(4,12),required=True)
    a=p.parse_args();
    assert a.landscape=="fixed" and a.regime=="scarce" and a.reach==12
    pw,ph=(5,7) if a.scale=="fine" else (20,14)
    a.out.mkdir(parents=True,exist_ok=False)
    path=a.baseline_root/("comparison_"+a.scale+"_"+str(a.reach)+"_"+a.strategy)
    manifest=json.loads((path/"manifest.json").read_text())
    assert manifest["version"]=="0.17.0" and manifest["regrowth"]==REGIMES[a.regime] and manifest["strategy"]==a.strategy
    assert manifest["seeds"]==list(SEEDS) and manifest["steps"]==HORIZON
    for k,v in manifest["base_config"].items():assert asdict(Config()).get(k)==v,(k,v)
    def key(r):return (r["information_treatment"],int(r["seed"]))
    samples={(*key(r),int(r["tick"])):r for r in read_rows(path/"timeseries.csv.gz")}
    base_traj={key(r):r for r in read_rows(path/"population_trajectories.csv.gz")}
    base_summary={key(r):r for r in read_rows(path/"summary.csv")}
    base_founders={}
    for r in read_rows(path/"founders.csv.gz"):base_founders.setdefault(key(r),[]).append(r)
    hashes={f:hashlib.sha256((path/f).read_bytes()).hexdigest() for f in ("manifest.json","timeseries.csv.gz","population_trajectories.csv.gz","summary.csv","founders.csv.gz")}
    from dataclasses import replace
    rows=[];series=[];traj=[];founders=[];pairs=[];controls={};starts={};verified=0
    def config(mode,cost,kind,error="none"):
        return Config(regrowth=REGIMES[a.regime],strategy=a.strategy,information_mode=mode,message_cost=cost,landscape=a.landscape,
                      regional_learning=True,report_kind=kind,patch_width=pw,patch_height=ph,message_range=a.reach,
                      planning=True,forward_evaluation=True,regional_objectives=True,report_distortion=error)
    for label,(mode,cost,kind) in CONTROLS.items():
        reg=simulate(config(mode,cost,kind),1,HORIZON,1,verify=True)
        for t in reg["history"]:
            assert str(t["population"])==base_traj[label,1][str(t["tick"])]
            old=samples.get((label,1,t["tick"]))
            if old:assert all(val==("" if t[k] is None else str(t[k])) for k,val in old.items() if k in t),(label,1,t["tick"])
        verified+=1
    print("six archived regression controls verified",flush=True)
    for label,(mode,cost,kind,error) in MODES.items():
        for seed in SEEDS:
            r=simulate(config(mode,cost,kind,error),seed,HORIZON,1,verify=True);h=r["history"];f=r["founders"];v=h[-1]
            fields=("id","x","y","initial_local_food","low_opportunity")
            sig=[tuple(str(x[j]) for j in fields)+(x["strategy"],) for x in f]
            zsig=[tuple(x[j] for j in fields)+(x["founder_strategy"],) for x in base_founders[BASE[label],seed]]
            assert sig==zsig
            meta=dict(scale=a.scale,reach=a.reach,regime=a.regime,strategy=a.strategy,landscape=a.landscape,information_treatment=label,seed=seed)
            low=[x for x in f if x["low_opportunity"]];other=[x for x in f if not x["low_opportunity"]]
            def alive75(xs):return sum(x["death_tick"] is None or x["death_tick"]>75 for x in xs)
            hi=[x for x in f if x["initial_high_patch"]];lo=[x for x in f if not x["initial_high_patch"]]
            counts=dict(initial_high_founders=len(hi),initial_low_founders=len(lo),
                        initial_high_alive75=alive75(hi),initial_low_alive75=alive75(lo),
                        low_alive75=alive75(low),other_alive75=alive75(other),
                        low_lifespan=mean(x["age"] for x in low),other_lifespan=mean(x["age"] for x in other),
                        low_starved=sum(x["death_cause"]=="starvation" for x in low),other_starved=sum(x["death_cause"]=="starvation" for x in other))
            row=dict(**meta,survived_horizon=r["survived_horizon"],extinction_tick=r["extinction_tick"],
                   population_ticks=sum(t["population"] for t in h),peak_population=r["peak_population"],**counts,**v)
            rows.append(row)
            base=base_summary[BASE[label],seed]
            gd=dict(archived_v017_survival_delta=int(row["survived_horizon"])-int(base["survived_horizon"]=="True"),
                    archived_v017_population_tick_delta=row["population_ticks"]-int(base["population_ticks"]),
                    archived_v017_population_delta=v["population"]-int(base["population"]),archived_v017_harvest_delta=v["energy_eaten"]-int(base["energy_eaten"]))
            z=base_summary["personal",seed]
            pairs.append(dict(**meta,**gd,survival_delta=int(row["survived_horizon"])-int(z["survived_horizon"]=="True"),
                    population_tick_delta=row["population_ticks"]-int(z["population_ticks"]),
                    population_delta=v["population"]-int(z["population"]),harvest_delta=v["energy_eaten"]-int(z["energy_eaten"]),
                    low_alive75_delta=counts["low_alive75"]-int(z["low_alive75"]),other_alive75_delta=counts["other_alive75"]-int(z["other_alive75"])))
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
        agg.append(dict(scale=a.scale,reach=a.reach,regime=a.regime,strategy=a.strategy,landscape=a.landscape,information_treatment=label,runs=len(g),
            surviving=sum(x["survived_horizon"] for x in g),mean_population=m("population"),mean_population_ticks=m("population_ticks"),
            mean_harvest=m("energy_eaten"),mean_renewal=m("energy_regrown"),
            high_renewal_fraction=ratio("high_regrown","energy_regrown"),high_harvest_fraction=ratio("high_harvest","energy_eaten"),
            high_population_fraction=sum(x["high_population_ticks"] for x in g)/max(1,sum(x["high_population_ticks"]+x["low_population_ticks"] for x in g)),
            mean_uphill_moves=m("uphill_moves"),mean_downhill_moves=m("downhill_moves"),mean_remote_uphill=m("remote_uphill_moves"),
            remote_target_high_fraction=ratio("remote_high_targets","remote_choices"),
            initial_high_alive75_fraction=ratio("initial_high_alive75","initial_high_founders"),
            initial_low_alive75_fraction=ratio("initial_low_alive75","initial_low_founders"),
            region_choice_fraction=ratio("region_choices","movement_decisions"),
            remote_region_choice_fraction=ratio("remote_region_choices","movement_decisions"),
            mean_region_reports_sent=m("region_reports_sent"),mean_region_reports_received=m("region_reports_received"),
            mean_send_distance=ratio("send_distance_sum","messages_sent"),
            raw_receive_distance=ratio("raw_receive_distance_sum","report_accuracy_checks"),
            regional_receive_distance=ratio("region_receive_distance_sum","region_reports_received"),
            raw_beyond_fraction=ratio("raw_beyond_sensing","report_accuracy_checks"),
            regional_beyond_fraction=ratio("region_beyond_sensing","region_reports_received"),
            region_novel_fraction=ratio("region_novel_reports","region_reports_received"),
            remote_target_distance=ratio("remote_target_distance_sum","remote_choices"),
            remote_target_beyond_fraction=ratio("remote_target_beyond_sensing","remote_choices"),
            mean_forward_evaluations=m("forward_evaluations"),mean_forward_candidates=m("forward_candidates"),
            forward_selected_fraction=ratio("forward_selected","forward_evaluations"),
            forward_remote_fraction=ratio("forward_remote","forward_selected"),forward_regional_fraction=ratio("forward_regional","forward_selected"),
            forward_mean_distance=ratio("forward_distance_sum","forward_selected"),
            forward_mean_local_return=ratio("forward_local_sum","forward_selected"),forward_mean_journey_return=ratio("forward_return_sum","forward_selected"),
            mean_region_objectives=m("region_objectives_started"),region_inside_fraction=ratio("region_started_inside","region_objectives_started"),
            region_entry_fraction=ratio("region_entries","region_objectives_started"),region_remote_entry_fraction=ratio("region_remote_entries","region_objectives_remote"),
            region_completion_fraction=ratio("region_completions","region_objectives_started"),region_remote_completion_fraction=ratio("region_remote_completions","region_objectives_remote"),
            region_exploit_steps_per_entry=ratio("region_exploit_steps","region_entries"),region_harvest_per_entry=ratio("region_exploit_harvest","region_entries"),
            region_harvest_per_step=ratio("region_exploit_harvest","region_exploit_steps"),region_unique_per_terminated=ratio("region_unique_terminated","region_terminated"),
            mean_region_exploit_harvest=m("region_exploit_harvest"),
            mean_plans=m("plans_started"),mean_remote_plans=m("remote_plans_started"),
            arrival_fraction=ratio("plans_arrived","plans_started"),remote_arrival_fraction=ratio("remote_plans_arrived","remote_plans_started"),
            committed_step_fraction=ratio("plan_steps","movement_decisions"),override_fraction=ratio("plan_override_steps","movement_decisions"),
            remote_override_fraction=ratio("remote_plan_override_steps","movement_decisions"),
            mean_plan_harvest=m("plan_harvest"),mean_arrival_harvest=m("plan_arrival_harvest"),
            mean_active=m("plans_active"),mean_plan_deaths=m("plan_deaths"),
            **{"mean_abort_"+k:m("plan_abort_"+k) for k in ("energy","stale","timeout","empty","blocked","depleted")},
            mean_messages=m("messages_sent"),mean_message_energy=m("message_energy"),
            mean_novel_reports=m("novel_reports"),mean_redundant_reports=m("redundant_reports"),
            accuracy_at_receipt=ratio("report_accuracy","report_accuracy_checks"),
            mean_semantic_packets=m("semantic_sent"),semantic_modified_fraction=ratio("semantic_modified","semantic_sent"),
            semantic_abs_error_mean=ratio("semantic_abs_error","semantic_sent"),semantic_signed_error_mean=ratio("semantic_signed_error","semantic_sent"),
            raw_receipt_abs_error_mean=ratio("raw_receipt_abs_error","report_accuracy_checks"),
            raw_receipt_signed_error_mean=ratio("raw_receipt_signed_error","report_accuracy_checks"),
            region_receipt_abs_error_mean=ratio("region_receipt_abs_error","region_reports_received"),
            region_receipt_signed_error_mean=ratio("region_receipt_signed_error","region_reports_received"),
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
        strategy=a.strategy,landscape=a.landscape,scale=a.scale,reach=a.reach,patch_width=pw,patch_height=ph,planning=True,forward_evaluation=True,regional_objectives=True,modes=MODES,regression_modes=CONTROLS,base_config=asdict(Config()),steps=HORIZON,seeds=SEEDS,verified_v017=verified,
        verified_v017_full_trajectory=True,baseline_hashes=hashes,sample_every=25),indent=2)+"\n")

if __name__=="__main__":main()
