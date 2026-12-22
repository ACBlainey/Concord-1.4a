"""Verify V066 matched physical trials and compute paired seed-cluster outcomes."""
from expedition066 import *
import csv
from collections import defaultdict
def write(name,rows):
    with open(ROOT/name,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def mean(x):return float(np.mean(x))
def main():
    manifest=[];contexts=[];trials={};forecasts=[];uniform_hash=None
    metrics=("net","trip","loss","regret","harvest","duration","missed_profitable")
    for turn,(p,q) in TURNOVER.items():
        f=ROOT/f"results_{turn}.json.gz"
        with gzip.open(f,"rt") as stream:b=json.load(stream)
        assert tuple(b["seed_ids"])==SEEDS
        if uniform_hash is None:uniform_hash=b["uniform_sha256"]
        assert b["uniform_sha256"]==uniform_hash
        assert len(b["rows"])==200
        manifest.append(dict(file=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest(),physical_contexts=len(b["rows"]),seeds=len(SEEDS),policy_context_seed_decisions=len(b["rows"])*len(HORIZONS)*len(POLICIES)*len(SEEDS)))
        seen=set()
        for r in b["rows"]:
            c,a,d,fill=(r[k] for k in ("capacity","age","distance","fill"))
            assert (c,a,d,fill) not in seen;seen.add((c,a,d,fill))
            assert r["turnover"]==turn and r["stock"]==observed_stock(c,fill)
            arr=np.asarray(r["arrival_stock"]);v=np.array(r["harvest_prefix"])
            assert arr.shape==(len(SEEDS),) and np.all((arr>=0)&(arr<=c))
            assert v.shape==(len(SEEDS),max(HORIZONS)-2*d+1) and np.all(v[:,0]==0)
            assert np.array_equal(v[:,1],np.minimum(arr,INTAKE))
            assert np.all((np.diff(v,axis=1)>=0)&(np.diff(v,axis=1)<=INTAKE)) and np.max(v)<=CARRY
            for policy in POLICIES:
                est=forecast(c,r["stock"],a,d,p,q,policy);assert r["forecasts"][policy]==est
                forecasts.append(dict(turnover=turn,capacity=c,distance=d,age=a,fill=fill,policy=policy,observed_fill=r["stock"]/c,arrival_fill=mean(arr/c),forecast_fill=est/c if est is not None else None,mean_absolute_error_fraction=mean(abs(arr-est)/c) if est is not None else None,mean_squared_error_fraction=mean(((arr-est)/c)**2) if est is not None else None))
            for H in HORIZONS:
                n=max(0,H-2*d)
                # Candidate 0 is home fallback, not an empty return trip.
                hurdle=LOCAL*(2*d+np.arange(n+1))+COST*2*d;net=v[:,:n+1]-hurdle
                net[:,0]=0.;best=np.max(net,axis=1)
                key=turn,c,d,a,fill,H
                assert key not in trials;trials[key]={}
                for policy in POLICIES:
                    h,pred=choose(c,r["forecasts"][policy],d,H,p,q)
                    dec=r["decisions"][str(H)][policy]
                    assert h==dec["h"] and pred==dec["predicted_net"]
                    assert 0<=h<=n
                    realized=net[:,h];regret=best-realized
                    assert np.all(regret>=-1e-9)
                    tr=np.full(len(SEEDS),int(h>0));loss=(realized<0).astype(int)
                    if h==0:assert not realized.any()
                    vals=dict(net=realized,trip=tr,loss=loss,regret=regret,harvest=v[:,h],duration=np.full(len(SEEDS),h),missed_profitable=(best>0)&(h==0))
                    trials[key][policy]=vals
                    contexts.append(dict(turnover=turn,capacity=c,distance=d,age=a,fill=fill,horizon=H,policy=policy,feasible=int(n>0),seeds=len(SEEDS),chosen_h=h,forecast_net=pred,mean_arrival_stock=mean(arr),hindsight_mean_net=mean(best),hindsight_positive=mean(best>0),**{k:mean(x) for k,x in vals.items()},loss_given_trip=mean(loss) if h else None,net_p05=float(np.quantile(realized,.05)),net_p95=float(np.quantile(realized,.95))))
    assert len(trials)==800 and len(contexts)==3200
    assert all(np.array_equal(trials[k]["expire"]["net"],trials[k]["split"]["net"]) and np.array_equal(trials[k]["split"]["net"],trials[k]["aged"]["net"]) for k in trials if k[3]<=20)
    assert all(not trials[k]["expire"]["trip"].any() for k in trials if k[3]>20)
    assert all(not trials[k][p]["trip"].any() for k in trials for p in POLICIES if 2*k[2]>=k[5])
    write("archive_manifest.csv",manifest);write("contexts066.csv",contexts);write("forecasts066.csv",forecasts)
    prim=[k for k in trials if k[3]>20 and k[5]==48]
    groups={"primary_all":prim}
    for turn in TURNOVER:groups[f"primary_{turn}"]=[k for k in prim if k[0]==turn]
    for c,d in product(CAPS,DISTANCES):groups[f"primary_C{c}_D{d}"]=[k for k in prim if (k[1],k[2])==(c,d)]
    for turn,a,fill in product(TURNOVER,AGES,FILLS):groups[f"H48_{turn}_A{a}_{fill}"]=[k for k in trials if (k[0],k[3],k[4],k[5])==(turn,a,fill,48)]
    for H in HORIZONS:groups[f"stale_H{H}"]=[k for k in trials if k[3]>20 and k[5]==H]
    rng=np.random.default_rng(66001);draws=rng.integers(0,len(SEEDS),(2000,len(SEEDS)))
    aggregate=[];boots=[]
    for name,keys in groups.items():
        assert keys
        stats={}
        for pol in POLICIES:
            vals={metric:np.stack([trials[k][pol][metric] for k in keys]).mean(axis=0) for metric in metrics}
            stats[pol]=vals
            totals={k:mean(v) for k,v in vals.items()}
            aggregate.append(dict(group=name,contexts=len(keys),policy=pol,**totals,loss_given_trip=totals["loss"]/totals["trip"] if totals["trip"] else None))
        for policy,base in (("split","expire"),("aged","split"),("aged","stale")):
            for metric in metrics:
                v=stats[policy][metric]-stats[base][metric];b=v[draws].mean(axis=1)
                boots.append(dict(group=name,contexts=len(keys),policy=policy,comparator=base,metric=metric,paired_mean=mean(v),lower=float(np.quantile(b,.025)),upper=float(np.quantile(b,.975)),resamples=len(draws),seeds=len(SEEDS)))
    write("aggregates066.csv",aggregate);write("bootstrap066.csv",boots)
    print("800 matched contexts; 819,200 policy-context-seed decisions; all verification checks passed")
    print("Primary stale (age 30/60), H48, per context-seed mean net / trip fraction / loss fraction / regret")
    for r in aggregate:
        if r["group"] in ("primary_all","primary_slow","primary_fast") or r["group"].startswith("stale_H"):
            print(r["group"],r["policy"],*[round(r[k],4) for k in ("net","trip","loss","regret")])
    print("Primary split and aged mean net and trip fraction by capacity/distance")
    for c,d in product(CAPS,DISTANCES):
        name=f"primary_C{c}_D{d}";print(c,d,*[(r["policy"],round(r["net"],3),round(r["trip"],3),round(r["loss"],3)) for r in aggregate if r["group"]==name and r["policy"] in ("split","aged","stale")])
if __name__=="__main__":main()
