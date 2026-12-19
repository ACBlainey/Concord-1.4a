"""Post-trial full-tick audit of treatment/control histories; does not change simulations."""
import gzip,json
from collections import Counter
from pathlib import Path
from compare import write

def main():
    rows=[];counts=Counter();samples=Counter()
    for d in sorted(Path(".").glob("comparison_*")):
        scale,mode=d.name.split("_")[1:]
        for p in sorted((d/"checkpoints").glob("*_deferred_*.json.gz")):
            breeding,*parts,seed=p.name.removesuffix(".json.gz").split("_")
            arm="_".join(parts).removeprefix("deferred_")
            with gzip.open(p,"rt") as f:a=json.load(f)["history"]
            with gzip.open(p.with_name(p.name.replace("deferred_","",1)),"rt") as f:b=json.load(f)["history"]
            assert len(a)==len(b)==401
            assert a[:21]==b[:21] and (breeding=="0" or a==b)
            diff=Counter()
            for x,y in zip(a,b):
                assert x.keys()==y.keys()
                diff.update(k for k in x if x[k]!=y[k])
            rows.append(dict(scale=scale,mode=mode,breeding=breeding,seed=seed,policy=arm,ticks=401,differing_fields=len(diff),population_tick_differences=diff["population"],non_deferred_field_differences=sum(v for k,v in diff.items() if not k.startswith("deferred_"))))
            for k in a[0]:
                samples[breeding,arm,k]+=401
                counts[breeding,arm,k]+=diff[k]
    assert len(rows)==240
    write(Path("full_history_pair_audit.csv"),rows)
    write(Path("full_history_field_differences.csv"),[dict(breeding=b,policy=a,field=k,paired_ticks=n,differences=counts[b,a,k]) for (b,a,k),n in sorted(samples.items())])
    print("240 within-lifetime full-history audits;",sum(r["population_tick_differences"] for r in rows),"population tick differences;",sum(r["non_deferred_field_differences"] for r in rows),"non-deferred field differences")
if __name__=="__main__":main()
