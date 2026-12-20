"""V044 factorial analysis: matched world configurations, explicit interaction."""
from itertools import product
from collections import defaultdict
from pathlib import Path
from statistics import mean
from compare import read,write,ARMS,SEEDS
METRICS=("survival","population_ticks","population","peak_population","births","starvation_deaths","age_deaths","starvation_per_1000_pop_ticks","mature_cohort_n","mature_cohort_mean_lifespan","survive_age25_pct","survive_age50_pct","survive_age75_pct","low_founder_mean_lifespan","other_founder_mean_lifespan","low_founder_survive75_pct","other_founder_survive75_pct","low_founder_starved_pct","other_founder_starved_pct","transfer_count","energy_transferred","transfer_cost","messages_sent","messages_received","messages_dropped","region_novel_reports","region_beyond_sensing","remote_plans_started","opportunity_reports_sent","opportunity_reports_received","opportunity_reports_used","opportunity_remote_actions","opportunity_recovered","opportunity_expired","energy_eaten","energy_regrown","preservation_cost","preservation_expired","preservation_consumed","preservation_stock","ordinary_cost","rotation_units","rotation_only_cost","continuity_shortfalls","development_only_shortfalls","physical_capacity_conflicts","deferred_created","deferred_activated","deferred_ready","deferred_pending","deferred_extinct","deferred_request_fulfilled","deferred_request_lapsed","expansion_requests","expansion_fulfilled","expansion_lapsed")
# Comparison directions: the more cooperative arm minus the comparison.
CONTRASTS={"aid_personal":("B","A"),"information_independent":("C","A"),"combined":("D","A"),"information_sharers":("D","B"),"aid_informed":("D","C")}
def key(r):return tuple(r[k] for k in ("scale","rotation","breeding","seed_set","seed","arm"))
def avg(rows,k):return mean(float(r[k]) for r in rows)
def match(rows,k,fields):
    return tuple(rows[f] for f in fields)
def main():
    summary=[];windows=[];signatures={};pulse_sigs={}
    for scale,rotation in product(("fine","broad"),("none","expiry")):
        d=Path(f"comparison_{scale}_{rotation}");s=read(d/"summary.csv")
        assert len(s)==160;summary+=s;windows+=read(d/"windows.csv.gz")
        for name,cache,fields in (("founders.csv.gz",signatures,("id","x","y","initial_local_food","low_opportunity","initial_high_patch")),("episodes.csv.gz",pulse_sigs,("tick","x","y","input"))):
            groups=defaultdict(list)
            for r in read(d/name):groups[key(r)].append(tuple(r[k] for k in fields))
            assert len(groups)==160
            for k,v in groups.items():
                common=(k[0],k[4]);assert cache.setdefault(common,v)==v
    assert len(summary)==640 and len(windows)==6400
    index={key(r):r for r in summary};assert len(index)==640
    weather={}
    for r in summary:
        r["survival"]=int(r["survived"]=="True")
        assert weather.setdefault(r["seed"],r["weather_sequence"])==r["weather_sequence"]
    outcomes=[];context=[];pairs=[];contrasts=[];interactions=[];interaction_sums=[];harsh=[];recovery=[]
    for scale,rot,b,seed in product(("fine","broad"),("none","expiry"),("0","1"),map(str,SEEDS)):
        ss="bridge" if int(seed)<100 else "holdout"
        z={a:index[scale,rot,b,ss,seed,a] for a in ARMS}
        meta=dict(scale=scale,rotation=rot,breeding=b,seed_set=ss,seed=seed)
        for name,(a,c) in CONTRASTS.items():
            pairs.append(dict(**meta,contrast=name,**{m:float(z[a][m])-float(z[c][m]) for m in METRICS}))
        interactions.append(dict(**meta,**{m:float(z["D"][m])-float(z["B"][m])-float(z["C"][m])+float(z["A"][m]) for m in METRICS}))
    assert len(pairs)==800 and len(interactions)==160
    for ss,rot,b,arm in product(("bridge","holdout","all"),("none","expiry"),("0","1"),ARMS):
        g=[r for r in summary if (ss=="all" or ss==r["seed_set"]) and r["rotation"]==rot and r["breeding"]==b and r["arm"]==arm]
        assert len(g)==(40 if ss=="all" else 20)
        meta=dict(seed_set=ss,rotation=rot,breeding=b,arm=arm,n=len(g),survived=sum(r["survival"] for r in g))
        outcomes.append(dict(**meta,**{k:avg(g,k) for k in METRICS}))
        if ss!="all":
            for scale in ("fine","broad"):
                v=[r for r in g if r["scale"]==scale];assert len(v)==10
                context.append(dict(**{**meta,"n":10,"survived":sum(r["survival"] for r in v)},scale=scale,**{k:avg(v,k) for k in METRICS}))
        w=[r for r in windows if (ss=="all" or ss==r["seed_set"]) and r["rotation"]==rot and r["breeding"]==b and r["arm"]==arm]
        h=[r for r in w if r["weather"]=="harsh"];assert len(h)==2*len(g)
        def window_summary(rows):
            live=[r for r in rows if int(r["start_population"])>0]
            return dict(n_scheduled=len(rows),n_start_alive=len(live),n_end_alive=sum(int(r["end_population"])>0 for r in rows),mean_start_population=avg(rows,"start_population"),mean_end_population=avg(rows,"end_population"),mean_retention=avg(live,"retention") if live else None)
        harsh.append(dict(seed_set=ss,rotation=rot,breeding=b,arm=arm,**window_summary(h)))
        wi={(key(r),int(r["year"]),r["season"]):r for r in w}
        follow=[wi[key(r),int(r["year"])+1,"summer"] for r in h if int(r["year"])<5]
        recovery.append(dict(seed_set=ss,rotation=rot,breeding=b,arm=arm,**window_summary(follow)))
    for ss,rot,b in product(("bridge","holdout","all"),("none","expiry"),("0","1")):
        for name in CONTRASTS:
            g=[r for r in pairs if (ss=="all" or ss==r["seed_set"]) and r["rotation"]==rot and r["breeding"]==b and r["contrast"]==name]
            assert len(g)==(40 if ss=="all" else 20)
            contrasts.append(dict(seed_set=ss,rotation=rot,breeding=b,contrast=name,n=len(g),gained_survival=sum(r["survival"]>0 for r in g),lost_survival=sum(r["survival"]<0 for r in g),positive_population_ticks=sum(r["population_ticks"]>0 for r in g),negative_population_ticks=sum(r["population_ticks"]<0 for r in g),**{k:avg(g,k) for k in METRICS}))
        g=[r for r in interactions if (ss=="all" or ss==r["seed_set"]) and r["rotation"]==rot and r["breeding"]==b]
        interaction_sums.append(dict(seed_set=ss,rotation=rot,breeding=b,n=len(g),positive_survival_interaction=sum(r["survival"]>0 for r in g),negative_survival_interaction=sum(r["survival"]<0 for r in g),positive_population_interaction=sum(r["population_ticks"]>0 for r in g),negative_population_interaction=sum(r["population_ticks"]<0 for r in g),**{k:avg(g,k) for k in METRICS}))
    for name,rows in (("outcomes.csv",outcomes),("outcomes_by_stratum.csv",context),("paired_contrasts.csv",pairs),("contrasts.csv",contrasts),("paired_interactions.csv",interactions),("interactions.csv",interaction_sums),("harsh_windows.csv",harsh),("post_harsh_recovery.csv",recovery),("all_windows.csv.gz",windows)):write(Path(name),rows)
    for r in outcomes:
        print(r["seed_set"],r["rotation"],r["breeding"],r["arm"],r["survived"],"/",r["n"],round(r["population_ticks"],1),round(r["mature_cohort_mean_lifespan"],2))
    print("640 trials, 160 matched quartets, 800 contrasts, 160 interactions; cross-rotation seed signatures verified.")
if __name__=="__main__":main()
