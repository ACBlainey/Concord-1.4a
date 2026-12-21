"""V055 crossed poll and retention, registered comparisons."""
import csv,random,gzip,io,tarfile
from collections import defaultdict
from itertools import product
from pathlib import Path
from statistics import mean
from compare055 import read,BRIDGE,FRESH,LEVELS,AID_CAPS,POLICIES,BOARD,FANOUT,POLL,RETENTION
from analyse051 import aggregate as base_aggregate,METRICS,GATE,ratio,write_union
from publication import PublicationWorld
HERE=Path(__file__).resolve().parent
SCALES=("fine","broad")
SETS={"bridge":BRIDGE,"fresh":FRESH,"pooled":BRIDGE+FRESH}
from crossed import CONTROLS,POLLS,DURATIONS,label
FLOW=("origin_events","query_attempts_count","query_empty_count","attempted_payload_copies","admitted_payload_copies","received_payload_copies","dropped_payload_copies","origin_plus_query","logical_operations")
BC=PublicationWorld.COUNTERS+("board_replacements","max_total_board_records","max_sector_board_records","sectors_ever")
BOOT=("survival","population_ticks","mature_cohort_mean_lifespan","fresh_report_coverage","origin_events_per_1000_pop_ticks","query_attempts_count_per_1000_pop_ticks","received_payload_copies_per_1000_pop_ticks")

def build_row(r,old):
    x=dict(r,origin="V054" if old else "V055")
    if old:x["seed_set"]="bridge"
    x["survival"]=int(x["survived"]=="True")
    x["observed_survival_ticks"]=400 if x["survival"] else int(x["extinction_tick"])
    board=x["policy"] in BOARD
    x["origin_events"]=int(x["publication_attempts"] if board else x.get("group_events",x["messages_sent"]))
    x["query_attempts_count"]=int(x["query_attempts"]) if board else 0
    x["query_empty_count"]=int(x["query_empty"]) if board else 0
    x["attempted_payload_copies"]=int(x["messages_sent"])
    x["dropped_payload_copies"]=int(x["messages_dropped"])
    x["admitted_payload_copies"]=x["attempted_payload_copies"]-x["dropped_payload_copies"]
    x["received_payload_copies"]=int(x["messages_received"])
    x["origin_plus_query"]=x["origin_events"]+x["query_attempts_count"]
    x["logical_operations"]=x["origin_plus_query"]+x["attempted_payload_copies"]
    return x

def key(r):return (r["scale"],int(r["seed"]),int(r["amplitude"]),int(r["aid_cap"]),r["policy"])

def aggregate(rows):
    res=base_aggregate(rows)
    z={m:sum(float(r[m]) for r in rows) for m in ("population_ticks","region_novel_reports",*FLOW)}
    res.update({m:z[m]/len(rows) for m in FLOW})
    res.update({m+"_per_1000_pop_ticks":1000*z[m]/z["population_ticks"] for m in FLOW})
    res.update(novel_per_origin=ratio(z["region_novel_reports"],z["origin_events"]),novel_per_copy=ratio(z["region_novel_reports"],z["attempted_payload_copies"]))
    if rows[0]["policy"] in BOARD:
        v={m:sum(float(r[m]) for r in rows) for m in BC}
        res.update({m:v[m]/len(rows) for m in BC})
        res.update({m+"_per_1000_pop_ticks":1000*v[m]/z["population_ticks"] for m in PublicationWorld.COUNTERS})
        res.update(query_yield=ratio(v["query_replies"],v["query_attempts"]),publication_update_fraction=ratio(v["publication_updated"],v["publication_attempts"]),late_reply_fraction=ratio(v["reply_late"],v["query_replies"]),preentry_reply_fraction=ratio(v["reply_preentry"],v["query_replies"]),absent_author_reply_fraction=ratio(v["reply_absent_author"],v["query_replies"]),mean_oldest_reply_publication_age=ratio(v["reply_age_sum"],v["query_replies"]),mean_board_records=v["board_record_ticks"]/(400*len(rows)),board_max_total_observed=max(int(r["max_total_board_records"]) for r in rows))
    else:
        res.update({m:None for m in (*BC,*(m+"_per_1000_pop_ticks" for m in PublicationWorld.COUNTERS),"query_yield","publication_update_fraction","late_reply_fraction","preentry_reply_fraction","absent_author_reply_fraction","mean_oldest_reply_publication_age","mean_board_records","board_max_total_observed")})
    v={m:sum(float(r[m]) for r in rows) for m in ("remote_choices","remote_target_age","remote_target_food","remote_target_reported","remote_harvest","remote_plans_started","remote_plans_arrived","remote_plan_steps","region_remote_exploit_harvest")}
    res.update({m+"_per_run":v[m]/len(rows) for m in v})
    res.update(mean_remote_target_age=ratio(v["remote_target_age"],v["remote_choices"]),mean_remote_target_food=ratio(v["remote_target_food"],v["remote_choices"]),mean_remote_target_reported=ratio(v["remote_target_reported"],v["remote_choices"]),remote_harvest_per_choice=ratio(v["remote_harvest"],v["remote_choices"]),plan_arrival_per_start=ratio(v["remote_plans_arrived"],v["remote_plans_started"]))
    return res

def sample_metrics(rows):
    denom=sum(int(r["population_ticks"]) for r in rows)
    covden=sum(int(r["coverage_population_ticks"]) for r in rows)
    return dict(survival=mean(r["survival"] for r in rows),population_ticks=mean(int(r["population_ticks"]) for r in rows),mature_cohort_mean_lifespan=mean(float(r["mature_cohort_mean_lifespan"]) for r in rows),fresh_report_coverage=sum(int(r["covered_agent_ticks"]) for r in rows)/covden,origin_events_per_1000_pop_ticks=1000*sum(r["origin_events"] for r in rows)/denom,query_attempts_count_per_1000_pop_ticks=1000*sum(r["query_attempts_count"] for r in rows)/denom,received_payload_copies_per_1000_pop_ticks=1000*sum(r["received_payload_copies"] for r in rows)/denom)

def read_data(path):
    if path.exists():return read(path)
    with tarfile.open(path.parent/"trajectories.tar.gz","r:gz") as t:
        with t.extractfile(path.name) as raw:
            with gzip.GzipFile(fileobj=raw) as g:
                return list(csv.DictReader(io.TextIOWrapper(g,newline="")))

def main():
    allrows=[];attempts={};signatures={};checks=[];nested=[];origin=[]
    founder_cols=("id","x","y","initial_local_food","low_opportunity","initial_high_patch")
    episode_cols=("tick","x","y","input")
    for scale,lev,policy in product(SCALES,LEVELS,POLICIES):
        folder=f"comparison_{scale}_{lev:03}_{policy}"
        for root,old in ((HERE,False),(HERE.parent/"V054",True)):
            if old and policy not in CONTROLS:continue
            directory=root/folder
            relevant=lambda r:not old or int(r["seed"]) in BRIDGE
            rows=[build_row(r,old) for r in read(directory/"summary.csv") if relevant(r)]
            assert len(rows)==(40 if not old and policy not in CONTROLS else 20)
            allrows.extend(rows);origin.append(dict(scale=scale,amplitude=lev,policy=policy,origin="V054" if old else "V055",count=len(rows)))
            for r in read_data(directory/"renewal_trajectories.csv.gz"):
                k=(scale,lev,int(r["seed"]))
                if old and int(r["seed"]) not in BRIDGE:continue
                val=tuple(int(r[str(i)]) for i in range(401))
                assert attempts.setdefault(k,val)==val,k
            sig=defaultdict(list)
            for field,cols in (("founders",founder_cols),("episodes",episode_cols)):
                for r in read_data(directory/f"{field}.csv.gz"):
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
                assert r["received_payload_copies"]<=r["admitted_payload_copies"]
                g={k:int(r["gate_"+k]) for k in GATE}
                assert g["slots"]==sum(g[k] for k in ("energy_blocked","no_payload","no_recipient","no_change","triggered"))
                assert g["triggered"]==r["origin_events"]==sum(g[k] for k in GATE[9:])
                if policy in BOARD:
                    b={k:int(r[k]) for k in BC}
                    assert g["triggered"]==g["admitted"]==g["attempted"]==b["publication_attempts"]==b["publication_updated"]+b["publication_no_update"]
                    assert b["query_attempts"]==b["query_empty"]+b["query_replies"]
                    assert b["query_replies"]==r["attempted_payload_copies"]==r["received_payload_copies"] and not r["dropped_payload_copies"]
                    assert b["max_total_board_records"]<=384 and b["max_sector_board_records"]<=16
                    if RETENTION[policy]==1:assert b["reply_late"]==0
                else:
                    assert r["origin_events"]<=r["attempted_payload_copies"]<=FANOUT[policy]*r["origin_events"]
                    assert g["attempted"]==r["attempted_payload_copies"]==g["admitted"]+g["dropped"]
                assert int(r["coverage_population_ticks"])==int(r["population_ticks"])-60
                assert int(r["valid_region_receipts"])==int(r["region_reports_received"])
                checks.append(dict(scale=scale,amplitude=lev,policy=policy,seed=seed,aid_cap=aid,origin=r["origin"],founder_pulse_weather_match=1,renewal_match=1))
    ix={key(r):r for r in allrows}
    assert len(allrows)==len(ix)==2400 and sum(r["origin"]=="V055" for r in allrows)==2000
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
            meta=dict(seed_set=sn,amplitude=lev,aid_cap=aid,policy=p,poll_period=POLL.get(p),retention=RETENTION.get(p))
            result=aggregate(rows);out[sn,lev,aid,p]=result
            outcomes.append(dict(**meta,**result))
            for scale in SCALES:strata.append(dict(**meta,scale=scale,**aggregate([r for r in rows if r["scale"]==scale])))
            g={k:sum(int(r["gate_"+k]) for r in rows) for k in GATE}
            ev=sum(int(r["ledger_evictions"]) for r in rows)
            gates.append(dict(**meta,**g,ledger_evictions=ev,evictions_per_event=ratio(ev,g["triggered"]),evictions_per_admission=ratio(ev,g["admitted"]),suppressed_per_slot=ratio(g["no_change"],g["slots"]),max_region_ledger=max(int(r["max_region_ledger"]) for r in rows),max_opportunity_ledger=max(int(r["max_opportunity_ledger"]) for r in rows)))
    pairs=[(label(p,r),label(p,ref),"adjacent" if i-j==1 else "same_poll") for p in POLLS for i,r in enumerate(DURATIONS) for j,ref in enumerate(DURATIONS[:i])]
    cycles=[label(p,p) for p in POLLS]
    pairs += [(c,"B5","cycle_vs_P5R20") for c in cycles if c!="L05"]
    pairs += [(c,d,"cycle_vs_cycle") for i,c in enumerate(cycles) for d in cycles[:i]]
    bootstrap_pairs={(label(p,20),label(p,p)) for p in POLLS}|{(c,d) for i,c in enumerate(cycles) for d in cycles[:i]}
    rng=random.Random(55001);draws=[[rng.choice(FRESH) for _ in FRESH] for _ in range(2000)]
    contrasts=[];paired=[];candidates=[];boot=[];saturation=[];scaling=[]
    def gate(a,b,meta):
        cov=ratio(a["fresh_report_coverage"],b["fresh_report_coverage"])
        pop=ratio(a["population_ticks"],b["population_ticks"]);life=ratio(a["mature_cohort_mean_lifespan"],b["mature_cohort_mean_lifespan"])
        operations=ratio(a["origin_plus_query_per_1000_pop_ticks"],b["origin_plus_query_per_1000_pop_ticks"])
        records=ratio(a["board_record_ticks"],b["board_record_ticks"])
        surv=a["survival"]-b["survival"]
        flags=(cov>=.95,pop>=.95,life>=.95,surv>=-.05-1e-10,operations<=1.10,records<=.80)
        return dict(**meta,coverage_ratio=cov,population_ratio=pop,lifespan_ratio=life,survival_delta=surv,origin_query_ratio=operations,record_tick_ratio=records,coverage_pass=int(flags[0]),population_pass=int(flags[1]),lifespan_pass=int(flags[2]),survival_pass=int(flags[3]),origin_query_pass=int(flags[4]),record_tick_pass=int(flags[5]),joint_pass=int(all(flags)))
    for sn,seeds in SETS.items():
        for lev,aid,(p,ref,kind) in product(LEVELS,AID_CAPS,pairs):
            a,b=out[sn,lev,aid,p],out[sn,lev,aid,ref]
            meta=dict(seed_set=sn,amplitude=lev,aid_cap=aid,policy=p,reference=ref,kind=kind,poll=POLL[p],ref_poll=POLL[ref],retention=RETENTION[p],ref_retention=RETENTION[ref])
            diffs={m:a[m]-b[m] if a[m] is not None and b[m] is not None else None for m in a.keys()-{"n","survived"}}
            rx=[ix[scale,seed,lev,aid,p] for scale,seed in product(SCALES,seeds)]
            ry=[ix[scale,seed,lev,aid,ref] for scale,seed in product(SCALES,seeds)]
            contrasts.append(dict(**meta,gained=sum(x["survival"]>y["survival"] for x,y in zip(rx,ry)),lost=sum(x["survival"]<y["survival"] for x,y in zip(rx,ry)),coverage_gain_per_tick=diffs["fresh_report_coverage"]/(RETENTION[p]-RETENTION[ref]) if POLL[p]==POLL[ref] else None,**diffs))
            if sn!="pooled":
                for x,y in zip(rx,ry):
                    z={m:float(x[m])-float(y[m]) for m in (*METRICS,*FLOW)}
                    xx,yy=sample_metrics([x]),sample_metrics([y])
                    z.update({m:xx[m]-yy[m] for m in BOOT})
                    z.update(board_record_ticks=int(x["board_record_ticks"])-int(y["board_record_ticks"]))
                    paired.append(dict(**meta,scale=x["scale"],seed=x["seed"],**z))
            if POLL[p]==POLL[ref] and RETENTION[p]==20:
                candidates.append(gate(b,a,dict(seed_set=sn,amplitude=lev,aid_cap=aid,policy=ref,reference=p,poll=POLL[p],retention=RETENTION[ref],kind="same_poll")))
            if kind=="cycle_vs_P5R20":
                candidates.append(gate(a,b,dict(seed_set=sn,amplitude=lev,aid_cap=aid,policy=p,reference=ref,poll=POLL[p],retention=RETENTION[p],kind=kind)))
            if sn=="fresh" and (p,ref) in bootstrap_pairs:
                vals=defaultdict(list)
                for draw in draws:
                    xx=[ix[scale,seed,lev,aid,p] for scale,seed in product(SCALES,draw)]
                    yy=[ix[scale,seed,lev,aid,ref] for scale,seed in product(SCALES,draw)]
                    x,y=sample_metrics(xx),sample_metrics(yy)
                    x["board_record_ticks"]=mean(int(r["board_record_ticks"]) for r in xx)
                    y["board_record_ticks"]=mean(int(r["board_record_ticks"]) for r in yy)
                    for m in x:vals[m].append(x[m]-y[m])
                for m,v in vals.items():
                    v.sort();boot.append(dict(**meta,metric=m,difference=diffs[m],lower=v[49],upper=v[1949],resamples=2000,clusters=10))
        for lev,aid in product(LEVELS,AID_CAPS):
            firsts=[]
            for poll in POLLS:
                y=[out[sn,lev,aid,label(poll,r)]["fresh_report_coverage"] for r in DURATIONS]
                gain=y[-1]-y[0]
                first=next((r for r,v in zip(DURATIONS,y) if v-y[0]>=.9*gain),None) if gain>0 else None
                cycle=y[DURATIONS.index(poll)]
                firsts.append(first)
                saturation.append(dict(seed_set=sn,amplitude=lev,aid_cap=aid,poll=poll,**{f"coverage_{r}":v for r,v in zip(DURATIONS,y)},gain_1_to_20=gain,first_90pct_gain=first,first_poll_ratio=ratio(first,poll) if first else None,cycle_coverage=cycle,cycle_coverage_ratio=ratio(cycle,y[-1]),cycle_gain_fraction=(cycle-y[0])/gain if gain>0 else None,cycle_coverage_delta=cycle-y[-1],monotonic=int(all(b>=a for a,b in zip(y,y[1:]))),**{f"slope_{a}_{b}":(v-u)/(b-a) for a,b,u,v in zip(DURATIONS,DURATIONS[1:],y,y[1:])}))
            scaling.append(dict(seed_set=sn,amplitude=lev,aid_cap=aid,**{f"first_poll{p}":r for p,r in zip(POLLS,firsts)},nondecreasing=int(all(x is not None for x in firsts) and all(b>=a for a,b in zip(firsts,firsts[1:]))),strict_increase=int(all(x is not None for x in firsts) and all(b>a for a,b in zip(firsts,firsts[1:]))),constant=int(len(set(firsts))==1 and firsts[0] is not None)))
    for name,rows in (("outcomes.csv",outcomes),("outcomes_by_stratum.csv",strata),("gate_telemetry.csv",gates),("planning_candidates.csv",candidates),("saturation.csv",saturation),("scaling.csv",scaling),("fresh_cluster_bootstrap.csv",boot),("exogenous_signature_checks.csv",checks),("renewal_nesting_checks.csv",nested),("data_origins.csv",origin)):
        write_union(HERE/name,rows)
    for name,rows in (("contrasts.csv.gz",contrasts),("paired_contrasts.csv.gz",paired)):
        cols=list(dict.fromkeys(k for r in rows for k in r))
        with gzip.open(HERE/name,"wt",newline="") as f:
            w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
    shared=[]
    for lev,aid,p,ref,kind in sorted({(r["amplitude"],r["aid_cap"],r["policy"],r["reference"],r["kind"]) for r in candidates}):
        shared.append(dict(amplitude=lev,aid_cap=aid,policy=p,reference=ref,kind=kind,poll=POLL[p],retention=RETENTION[p],joint_both=int(all(next(r["joint_pass"] for r in candidates if (r["amplitude"],r["aid_cap"],r["policy"],r["reference"],r["kind"],r["seed_set"])==(lev,aid,p,ref,kind,s)) for s in ("bridge","fresh")))))
    write_union(HERE/"shared_candidates.csv",shared)
    print("Verified 2400 matched observations: 2000 new, 400 archived; all 40 nested renewal checks.")
    print("Joint both",sum(x["joint_both"] for x in shared),"/",len(shared))
if __name__=="__main__":main()
