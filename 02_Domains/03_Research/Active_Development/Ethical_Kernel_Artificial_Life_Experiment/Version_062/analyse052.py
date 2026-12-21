"""V052 registered local group dissemination analysis; archived V051 fresh controls."""
import csv,random
from collections import defaultdict
from itertools import product
from pathlib import Path
from statistics import mean
from compare052 import read,BRIDGE,FRESH,LEVELS,AID_CAPS,POLICIES,FANOUT,FREQUENCY
from analyse051 import aggregate as base_aggregate,METRICS,GATE,ratio,write_union
HERE=Path(__file__).resolve().parent
SCALES=("fine","broad")
SETS={"bridge":BRIDGE,"fresh":FRESH,"pooled":BRIDGE+FRESH}
GROUPS=("G2E","G4E","G2B","G4B")
FLOW=("communication_events","attempted_copies","admitted_copies","received_copies","dropped_copies","fully_admitted_events","partly_admitted_events","zero_admitted_events")
METRIC_BOOT=("survival","population_ticks","mature_cohort_mean_lifespan","communication_events_per_1000_pop_ticks","attempted_copies_per_1000_pop_ticks","fresh_report_coverage")

def build_row(r,old):
    x=dict(r,origin="V051" if old else "V052")
    if old:x["seed_set"]="bridge"
    x["survival"]=int(x["survived"]=="True")
    x["observed_survival_ticks"]=400 if x["survival"] else int(x["extinction_tick"])
    x["communication_events"]=int(x.get("group_events",x["messages_sent"]))
    x["attempted_copies"]=int(x["messages_sent"])
    x["dropped_copies"]=int(x["messages_dropped"])
    x["admitted_copies"]=x["attempted_copies"]-x["dropped_copies"]
    x["received_copies"]=int(x["messages_received"])
    x["fully_admitted_events"]=int(x.get("group_all_admitted",x["admitted_copies"]))
    x["partly_admitted_events"]=int(x.get("group_some_admitted",0))
    x["zero_admitted_events"]=int(x.get("group_none_admitted",x["dropped_copies"]))
    return x

def key(r):return (r["scale"],int(r["seed"]),int(r["amplitude"]),int(r["aid_cap"]),r["policy"])

def aggregate(rows):
    res=base_aggregate(rows)
    z={m:sum(float(r[m]) for r in rows) for m in ("population_ticks","region_novel_reports",*FLOW)}
    res.update({m:z[m]/len(rows) for m in FLOW})
    res.update({m+"_per_1000_pop_ticks":1000*z[m]/z["population_ticks"] for m in FLOW})
    res.update(attempts_per_event=ratio(z["attempted_copies"],z["communication_events"]),
        admissions_per_event=ratio(z["admitted_copies"],z["communication_events"]),
        receipts_per_event=ratio(z["received_copies"],z["communication_events"]),
        novel_per_event=ratio(z["region_novel_reports"],z["communication_events"]),
        novel_per_copy=ratio(z["region_novel_reports"],z["attempted_copies"]),
        full_admission_fraction=ratio(z["fully_admitted_events"],z["communication_events"]),
        partial_admission_fraction=ratio(z["partly_admitted_events"],z["communication_events"]),
        zero_admission_fraction=ratio(z["zero_admitted_events"],z["communication_events"]))
    return res

def sample_metrics(rows):
    denom=sum(int(r["population_ticks"]) for r in rows)
    covden=sum(int(r["coverage_population_ticks"]) for r in rows)
    return dict(survival=mean(r["survival"] for r in rows),population_ticks=mean(int(r["population_ticks"]) for r in rows),mature_cohort_mean_lifespan=mean(float(r["mature_cohort_mean_lifespan"]) for r in rows),communication_events_per_1000_pop_ticks=1000*sum(r["communication_events"] for r in rows)/denom,attempted_copies_per_1000_pop_ticks=1000*sum(r["attempted_copies"] for r in rows)/denom,fresh_report_coverage=sum(int(r["covered_agent_ticks"]) for r in rows)/covden)

def main():
    allrows=[];attempts={};signatures={};checks=[];nested=[];origin=[]
    founder_cols=("id","x","y","initial_local_food","low_opportunity","initial_high_patch")
    episode_cols=("tick","x","y","input")
    for scale,lev,policy in product(SCALES,LEVELS,POLICIES):
        folder=f"comparison_{scale}_{lev:03}_{policy}"
        for root,old in ((HERE,False),(HERE.parent/"V051",True)):
            if old and policy not in ("S100","R100"):continue
            directory=root/folder
            relevant=lambda r:not old or int(r["seed"]) in BRIDGE
            rows=[build_row(r,old) for r in read(directory/"summary.csv") if relevant(r)]
            assert len(rows)==(40 if not old and policy not in ("S100","R100") else 20)
            allrows.extend(rows);origin.append(dict(scale=scale,amplitude=lev,policy=policy,origin="V051" if old else "V052",count=len(rows)))
            for r in read(directory/"renewal_trajectories.csv.gz"):
                k=(scale,lev,int(r["seed"]))
                if old and int(r["seed"]) not in BRIDGE:continue
                val=tuple(int(r[str(i)]) for i in range(401))
                assert attempts.setdefault(k,val)==val,k
            sig=defaultdict(list)
            for field,cols in (("founders",founder_cols),("episodes",episode_cols)):
                for r in read(directory/f"{field}.csv.gz"):
                    if relevant(r):sig[(field,int(r["seed"]),int(r["aid_cap"]))].append(tuple(r[c] for c in cols))
            for r in rows:
                _,seed,_,aid,_=key(r)
                signature=(tuple(sig["founders",seed,aid]),tuple(sig["episodes",seed,aid]),r["weather_sequence"])
                assert len(signature[0])==60 and len(signature[1])==50
                assert signatures.setdefault((scale,seed),signature)==signature,(scale,lev,seed,aid,policy)
                assert int(r["renewal_attempts"])==attempts[scale,lev,seed][-1]
                assert int(r["message_energy"])==0
                cnt=int(r["transfer_count"]);amount=int(r["energy_transferred"])
                assert int(r["transfer_cost"])==cnt and cnt<=amount<=aid*cnt
                assert r["received_copies"]<=r["admitted_copies"]
                assert r["communication_events"]<=r["attempted_copies"]<=FANOUT[policy]*r["communication_events"]
                assert r["communication_events"]==r["fully_admitted_events"]+r["partly_admitted_events"]+r["zero_admitted_events"]
                g={k:int(r["gate_"+k]) for k in GATE}
                assert g["slots"]==sum(g[k] for k in ("energy_blocked","no_payload","no_recipient","no_change","triggered"))
                assert g["triggered"]==r["communication_events"]==sum(g[k] for k in GATE[9:])
                assert g["attempted"]==r["attempted_copies"]==g["admitted"]+g["dropped"]
                assert int(r["coverage_population_ticks"])==int(r["population_ticks"])-60
                assert int(r["valid_region_receipts"])==int(r["region_reports_received"])
                checks.append(dict(scale=scale,amplitude=lev,policy=policy,seed=seed,aid_cap=aid,origin=r["origin"],founder_pulse_weather_match=1,renewal_match=1))
    ix={key(r):r for r in allrows}
    assert len(allrows)==len(ix)==1280 and sum(r["origin"]=="V052" for r in allrows)==1120
    assert len(attempts)==80
    for scale,seed in product(SCALES,BRIDGE+FRESH):
        for hi,lo in zip(LEVELS,LEVELS[1:]):
            x,y=attempts[scale,hi,seed],attempts[scale,lo,seed]
            assert all(x[i]-x[i-1]>=y[i]-y[i-1] for i in range(1,401))
            nested.append(dict(scale=scale,seed=seed,higher=hi,lower=lo,nested_every_tick=1))
    outcomes=[];strata=[];gates=[];out={}
    for sn,seeds in SETS.items():
        for lev,aid,p in product(LEVELS,AID_CAPS,POLICIES):
            rows=[ix[s,seed,lev,aid,p] for s,seed in product(SCALES,seeds)]
            meta=dict(seed_set=sn,amplitude=lev,aid_cap=aid,policy=p,fanout=FANOUT[p],frequency=FREQUENCY[p])
            result=aggregate(rows);out[sn,lev,aid,p]=result
            outcomes.append(dict(**meta,**result))
            for scale in SCALES:strata.append(dict(**meta,scale=scale,**aggregate([r for r in rows if r["scale"]==scale])))
            g={k:sum(int(r["gate_"+k]) for r in rows) for k in GATE}
            ev=sum(int(r["ledger_evictions"]) for r in rows)
            gates.append(dict(**meta,**g,ledger_evictions=ev,evictions_per_event=ratio(ev,g["triggered"]),evictions_per_admission=ratio(ev,g["admitted"]),suppressed_per_slot=ratio(g["no_change"],g["slots"]),max_region_ledger=max(int(r["max_region_ledger"]) for r in rows),max_opportunity_ledger=max(int(r["max_opportunity_ledger"]) for r in rows)))
    pairs=[(p,"S100","same_event" if p.endswith("E") else "nominal_copy_budget") for p in GROUPS]+[("G2B","S050","same_event_slow"),("G4B","S025","same_event_slow")]+[(p,"R100","recipient_addressed") for p in GROUPS]+[("G4E","G2E","fanout"),("G4B","G2B","fanout_cadence")]
    rng=random.Random(52001);draws=[[rng.choice(FRESH) for _ in FRESH] for _ in range(2000)]
    contrasts=[];paired=[];candidates=[];boot=[]
    for sn,seeds in SETS.items():
        for lev,aid,(p,ref,kind) in product(LEVELS,AID_CAPS,pairs):
            a,b=out[sn,lev,aid,p],out[sn,lev,aid,ref]
            meta=dict(seed_set=sn,amplitude=lev,aid_cap=aid,policy=p,reference=ref,kind=kind)
            diffs={m:a[m]-b[m] if a[m] is not None and b[m] is not None else None for m in a.keys()-{"n","survived"}}
            rx=[ix[scale,seed,lev,aid,p] for scale,seed in product(SCALES,seeds)]
            ry=[ix[scale,seed,lev,aid,ref] for scale,seed in product(SCALES,seeds)]
            contrasts.append(dict(**meta,gained=sum(x["survival"]>y["survival"] for x,y in zip(rx,ry)),lost=sum(x["survival"]<y["survival"] for x,y in zip(rx,ry)),**diffs))
            if sn!="pooled":
                for x,y in zip(rx,ry):
                    z={m:float(x[m])-float(y[m]) for m in (*METRICS,*FLOW)}
                    z.update({m:sample_metrics([x])[m]-sample_metrics([y])[m] for m in METRIC_BOOT})
                    paired.append(dict(**meta,scale=x["scale"],seed=x["seed"],**z))
            if ref=="S100":
                cov=ratio(a["fresh_report_coverage"],b["fresh_report_coverage"])
                pop=ratio(a["population_ticks"],b["population_ticks"]);life=ratio(a["mature_cohort_mean_lifespan"],b["mature_cohort_mean_lifespan"])
                events=ratio(a["communication_events_per_1000_pop_ticks"],b["communication_events_per_1000_pop_ticks"])
                copies=ratio(a["attempted_copies_per_1000_pop_ticks"],b["attempted_copies_per_1000_pop_ticks"])
                flags=(cov>=1.05,events<=1.10,copies<=1.25,diffs["survival"]>=-.05-1e-10,pop>=.95,life>=.95)
                candidates.append(dict(**meta,coverage_ratio=cov,event_ratio=events,copy_ratio=copies,survival_delta=diffs["survival"],population_ratio=pop,lifespan_ratio=life,coverage_pass=int(flags[0]),event_pass=int(flags[1]),copy_pass=int(flags[2]),survival_pass=int(flags[3]),population_pass=int(flags[4]),lifespan_pass=int(flags[5]),joint_pass=int(all(flags))))
            if sn=="fresh" and kind in ("same_event","nominal_copy_budget","same_event_slow"):
                vals=defaultdict(list)
                for draw in draws:
                    x=sample_metrics([ix[scale,seed,lev,aid,p] for scale,seed in product(SCALES,draw)])
                    y=sample_metrics([ix[scale,seed,lev,aid,ref] for scale,seed in product(SCALES,draw)])
                    for m in x:vals[m].append(x[m]-y[m])
                for m,v in vals.items():
                    v.sort();boot.append(dict(**meta,metric=m,difference=diffs[m],lower=v[49],upper=v[1949],resamples=2000,clusters=10))
    for name,rows in (("outcomes.csv",outcomes),("outcomes_by_stratum.csv",strata),("contrasts.csv",contrasts),("paired_contrasts.csv",paired),("gate_telemetry.csv",gates),("planning_candidates.csv",candidates),("fresh_cluster_bootstrap.csv",boot),("exogenous_signature_checks.csv",checks),("renewal_nesting_checks.csv",nested),("data_origins.csv",origin)):
        write_union(HERE/name,rows)
    shared=[dict(amplitude=l,aid_cap=a,policy=p,joint_both=int(all(next(r["joint_pass"] for r in candidates if (r["amplitude"],r["aid_cap"],r["policy"],r["seed_set"])==(l,a,p,s)) for s in ("bridge","fresh")))) for l,a,p in product(LEVELS,AID_CAPS,GROUPS)]
    write_union(HERE/"shared_candidates.csv",shared)
    print("Verified 1280 runs, 1120 new, 160 archived; 40 nested renewal checks; joint both:",sum(x["joint_both"] for x in shared))
if __name__=="__main__":main()
