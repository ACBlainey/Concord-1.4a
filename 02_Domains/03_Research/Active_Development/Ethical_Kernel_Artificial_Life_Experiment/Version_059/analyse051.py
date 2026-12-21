"""V051 registered matched analysis. No inferred archival coverage."""
import csv,random,statistics
from collections import defaultdict
from itertools import product
from pathlib import Path
from compare051 import read,write,BRIDGE,FRESH,LEVELS,AID_CAPS,POLICIES,f_signature,p_signature
from analyse import METRICS
from statistics import mean
HERE=Path(__file__).resolve().parent
SCALES=("fine","broad")
SETS={"bridge":BRIDGE,"fresh":FRESH,"pooled":BRIDGE+FRESH}
FLOW=("messages_sent","messages_received","messages_dropped","region_novel_reports","region_reports_received","opportunity_reports_received","opportunity_reports_used","remote_plans_started","opportunity_remote_actions")
COV=("valid_region_receipts","valid_opportunity_receipts","region_pairs","opportunity_pairs","region_recipients","opportunity_recipients","coverage_population_ticks","covered_agent_ticks","fresh_region_record_ticks","fresh_region_age_sum")
GATE=("slots","energy_blocked","no_payload","no_recipient","no_change","triggered","attempted","admitted","dropped","opportunity_new","opportunity_change","opportunity_refresh","region_new","region_change","region_refresh")
def ratio(a,b):return a/b if b else None
def source_row(r,old):
    r=dict(r,origin="V050" if old else "V051")
    if old:r["seed_set"]="bridge"
    r["survival"]=int(r["survived"]=="True")
    r["observed_survival_ticks"]=400 if r["survival"] else int(r["extinction_tick"])
    return r
def key(r):return (r["scale"],int(r["seed"]),int(r["amplitude"]),int(r["aid_cap"]),r["policy"])
def aggregate(rows):
    z={m:sum(float(x[m]) for x in rows) for m in ("population_ticks",*FLOW)}
    res=dict(n=len(rows),survived=sum(x["survival"] for x in rows),**{m:mean(float(x[m]) for x in rows) for m in METRICS})
    res.update({m+"_per_1000_pop_ticks":1000*z[m]/z["population_ticks"] for m in FLOW})
    res.update(drop_per_attempt=ratio(z["messages_dropped"],z["messages_sent"]),receipt_per_attempt=ratio(z["messages_received"],z["messages_sent"]),novel_per_region_received=ratio(z["region_novel_reports"],z["region_reports_received"]),novel_per_attempt=ratio(z["region_novel_reports"],z["messages_sent"]),opportunity_use_per_received=ratio(z["opportunity_reports_used"],z["opportunity_reports_received"]))
    if all("region_pairs" in x for x in rows):
        v={m:sum(float(x[m]) for x in rows) for m in COV}
        born=sum(int(x["life_records"]) for x in rows)
        res.update({m: v[m]/len(rows) for m in COV})
        res.update(fresh_report_coverage=ratio(v["covered_agent_ticks"],v["coverage_population_ticks"]),fresh_records_per_agent_tick=ratio(v["fresh_region_record_ticks"],v["coverage_population_ticks"]),mean_fresh_report_age=ratio(v["fresh_region_age_sum"],v["fresh_region_record_ticks"]),region_pairs_per_ever_born=ratio(v["region_pairs"],born),opportunity_pairs_per_ever_born=ratio(v["opportunity_pairs"],born),region_recipients_per_ever_born=ratio(v["region_recipients"],born),opportunity_recipients_per_ever_born=ratio(v["opportunity_recipients"],born),region_pairs_per_1000_pop_ticks=1000*v["region_pairs"]/z["population_ticks"])
    else:
        res.update({m:None for m in (*COV,"fresh_report_coverage","fresh_records_per_agent_tick","mean_fresh_report_age","region_pairs_per_ever_born","opportunity_pairs_per_ever_born","region_recipients_per_ever_born","opportunity_recipients_per_ever_born","region_pairs_per_1000_pop_ticks")})
    return res
def write_union(path,rows):
    cols=list(dict.fromkeys(k for r in rows for k in r))
    with open(path,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
def main():
    allrows=[];attempts={};signatures={};checks=[];nested=[];origin=[]
    founder_cols=("id","x","y","initial_local_food","low_opportunity","initial_high_patch")
    episode_cols=("tick","x","y","input")
    for scale,lev,policy in product(SCALES,LEVELS,POLICIES):
        folder=f"comparison_{scale}_{lev:03}_{policy}"
        for root,old in ((HERE,False),(HERE.parent/"V050",True)):
            if old and policy[0] in "SR":continue
            directory=root/folder
            relevant=lambda r:not old or int(r["seed"]) in BRIDGE
            rows=[source_row(r,old) for r in read(directory/"summary.csv") if relevant(r)]
            assert len(rows)==(40 if not old and policy[0] in "SR" else 20)
            allrows.extend(rows);origin.append(dict(scale=scale,amplitude=lev,policy=policy,origin="V050" if old else "V051",count=len(rows)))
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
                assert int(r["messages_received"])+int(r["messages_dropped"])<=int(r["messages_sent"])
                if policy[0] in "SR":
                    g={k:int(r["gate_"+k]) for k in GATE}
                    assert g["slots"]==sum(g[k] for k in ("energy_blocked","no_payload","no_recipient","no_change","triggered"))
                    assert g["triggered"]==g["attempted"]==sum(g[k] for k in GATE[9:])
                    assert g["attempted"]==g["admitted"]+g["dropped"]==int(r["messages_sent"])
                if not old:
                    assert int(r["coverage_population_ticks"])==int(r["population_ticks"])-60
                    assert int(r["valid_region_receipts"])==int(r["region_reports_received"])
                checks.append(dict(scale=scale,amplitude=lev,policy=policy,seed=seed,aid_cap=aid,origin=r["origin"],founder_pulse_weather_match=1,renewal_match=1))
    ix={key(r):r for r in allrows}
    assert len(allrows)==len(ix)==1920 and sum(r["origin"]=="V051" for r in allrows)==1440
    assert len(attempts)==120
    for scale,seed in product(SCALES,BRIDGE+FRESH):
        for hi,lo in zip(LEVELS,LEVELS[1:]):
            x,y=attempts[scale,hi,seed],attempts[scale,lo,seed]
            assert all(x[i]-x[i-1]>=y[i]-y[i-1] for i in range(1,401))
            nested.append(dict(scale=scale,seed=seed,higher=hi,lower=lo,nested_every_tick=1))
    outcomes=[];strata=[];gates=[];out={}
    for sn,seeds in SETS.items():
        for lev,aid,p in product(LEVELS,AID_CAPS,POLICIES):
            rows=[ix[s,seed,lev,aid,p] for s,seed in product(SCALES,seeds)]
            meta=dict(seed_set=sn,amplitude=lev,aid_cap=aid,policy=p)
            result=aggregate(rows);out[sn,lev,aid,p]=result
            outcomes.append(dict(**meta,**result))
            for scale in SCALES:strata.append(dict(**meta,scale=scale,**aggregate([r for r in rows if r["scale"]==scale])))
            if p[0] in "CSR":
                g={k:sum(int(r["gate_"+k]) for r in rows) for k in GATE}
                gates.append(dict(**meta,**g,suppression=ratio(g["no_change"],g["slots"]),ledger_evictions=sum(int(r.get("ledger_evictions",0)) for r in rows) if p[0] in "SR" else None,evictions_per_admission=ratio(sum(int(r.get("ledger_evictions",0)) for r in rows),g["admitted"]) if p[0] in "SR" else None,max_region_ledger=max(int(r["max_region_ledger"]) for r in rows),max_opportunity_ledger=max(int(r["max_opportunity_ledger"]) for r in rows)))
    contrasts=[];paired=[];candidates=[];boot=[]
    pairs=[(f"R{f}",f"S{f}","primary") for f in ("100","500")]+[(f"R{f}",f"{p}{f}","secondary") for f,p in product(("100","500"),"CP")]+[(f"S{f}",f"C{f}","timing") for f in ("100","500")]+[("R100","C500","cross_frequency"),("R500","P500","cross_frequency")]
    # Fresh cluster draws independently resample ten seed IDs; both scales stay paired.
    rng=random.Random(51001)
    draws=[[rng.choice(FRESH) for _ in FRESH] for _ in range(2000)]
    def sample_metrics(rows):
        denom=sum(int(r["population_ticks"]) for r in rows)
        covden=sum(int(r["coverage_population_ticks"]) for r in rows)
        return dict(survival=mean(r["survival"] for r in rows),population_ticks=mean(int(r["population_ticks"]) for r in rows),mature_cohort_mean_lifespan=mean(float(r["mature_cohort_mean_lifespan"]) for r in rows),messages_sent_per_1000_pop_ticks=1000*sum(int(r["messages_sent"]) for r in rows)/denom,fresh_report_coverage=sum(int(r["covered_agent_ticks"]) for r in rows)/covden)
    for sn,seeds in SETS.items():
        for lev,aid,(p,ref,kind) in product(LEVELS,AID_CAPS,pairs):
            a,b=out[sn,lev,aid,p],out[sn,lev,aid,ref]
            meta=dict(seed_set=sn,amplitude=lev,aid_cap=aid,policy=p,reference=ref,kind=kind)
            diffs={m:a[m]-b[m] if a[m] is not None and b[m] is not None else None for m in a.keys()-{"n","survived"}}
            rx=[ix[scale,seed,lev,aid,p] for scale,seed in product(SCALES,seeds)]
            ry=[ix[scale,seed,lev,aid,ref] for scale,seed in product(SCALES,seeds)]
            gained=sum(x["survival"]>y["survival"] for x,y in zip(rx,ry))
            lost=sum(x["survival"]<y["survival"] for x,y in zip(rx,ry))
            contrasts.append(dict(**meta,gained=gained,lost=lost,**diffs))
            if sn!="pooled":
                for x,y in zip(rx,ry):
                    z={m:float(x[m])-float(y[m]) for m in METRICS}
                    z.update(fresh_report_coverage=(int(x["covered_agent_ticks"])/int(x["coverage_population_ticks"])-int(y["covered_agent_ticks"])/int(y["coverage_population_ticks"])) if "covered_agent_ticks" in x and "covered_agent_ticks" in y else None)
                    paired.append(dict(**meta,scale=x["scale"],seed=x["seed"],**z))
            if kind=="primary":
                cov=ratio(a["fresh_report_coverage"],b["fresh_report_coverage"])
                pop=ratio(a["population_ticks"],b["population_ticks"]);life=ratio(a["mature_cohort_mean_lifespan"],b["mature_cohort_mean_lifespan"])
                traffic=ratio(a["messages_sent_per_1000_pop_ticks"],b["messages_sent_per_1000_pop_ticks"])
                flags=(cov>=1.10,a["survival"]-b["survival"]>=-.05-1e-10,pop>=.95,life>=.95,traffic<=1.25)
                candidates.append(dict(**meta,coverage_ratio=cov,survival_delta=a["survival"]-b["survival"],population_ratio=pop,lifespan_ratio=life,traffic_ratio=traffic,coverage_pass=int(flags[0]),survival_pass=int(flags[1]),population_pass=int(flags[2]),lifespan_pass=int(flags[3]),traffic_pass=int(flags[4]),joint_pass=int(all(flags))))
                if sn=="fresh":
                    vals=defaultdict(list)
                    for draw in draws:
                        x=sample_metrics([ix[scale,seed,lev,aid,p] for scale,seed in product(SCALES,draw)])
                        y=sample_metrics([ix[scale,seed,lev,aid,ref] for scale,seed in product(SCALES,draw)])
                        for m in x:vals[m].append(x[m]-y[m])
                    for m,v in vals.items():
                        v.sort();boot.append(dict(**meta,metric=m,difference=diffs[m],lower=v[49],upper=v[1949],resamples=2000,clusters=10))
    for name,rows in (("outcomes.csv",outcomes),("outcomes_by_stratum.csv",strata),("contrasts.csv",contrasts),("paired_contrasts.csv",paired),("gate_telemetry.csv",gates),("planning_candidates.csv",candidates),("fresh_cluster_bootstrap.csv",boot),("exogenous_signature_checks.csv",checks),("renewal_nesting_checks.csv",nested),("data_origins.csv",origin)):
        write_union(HERE/name,rows)
    shared=[dict(amplitude=l,aid_cap=a,policy=p,joint_both=int(all(next(r["joint_pass"] for r in candidates if (r["amplitude"],r["aid_cap"],r["policy"],r["seed_set"])==(l,a,p,s)) for s in ("bridge","fresh")))) for l,a,p in product(LEVELS,AID_CAPS,("R100","R500"))]
    write_union(HERE/"shared_candidates.csv",shared)
    print("Verified 1920 runs, 1440 new, 480 archived; 80 nested renewal checks; joint both:",sum(x["joint_both"] for x in shared))
if __name__=="__main__":main()
