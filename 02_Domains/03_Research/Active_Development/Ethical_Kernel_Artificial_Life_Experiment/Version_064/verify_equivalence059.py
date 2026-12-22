"""Supplementary exact comparisons of saturation endpoints after observation.
Ignore only policy identity and precedence-specific stale/fallback reason labels
in the reason-neutral comparison; compare all other columns, rows and order."""
import csv
from itertools import product
from pathlib import Path
from analyse059 import read_data
from compare059 import LEVELS
from verify_bundles059 import names
HERE=Path(__file__).resolve().parent
pairs=(("T12F15","T12F20"),("T12F20","T12Foff"),("T21F20","T21Foff"))
attribution={"pull_fallback","pull_stale","pull_reply_fallback","pull_reply_stale"}
def main():
    rows=[]
    for a,b in pairs:
        for s,l in product(("fine","broad"),LEVELS):
            for name in ("summary.csv",*sorted(names)):
                x=read_data(HERE/f"comparison_{s}_{l:03}_{a}"/name)
                y=read_data(HERE/f"comparison_{s}_{l:03}_{b}"/name)
                assert len(x)==len(y)
                assert all(u.keys()==v.keys() for u,v in zip(x,y))
                diff={k for u,v in zip(x,y) for k in u if u[k]!=v[k]}
                neutral=sum(all(u[k]==v[k] for k in u if k not in attribution|{"policy"}) for u,v in zip(x,y))
                exact=sum(all(u[k]==v[k] for k in u if k!="policy") for u,v in zip(x,y))
                rows.append(dict(policy=a,reference=b,scale=s,renewal=l,file=name,rows=len(x),exact_except_policy=exact,reason_neutral_match=neutral,difference_fields=";".join(sorted(diff))))
    with (HERE/"endpoint_equivalence.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
    for a,b in pairs:
        z=[r for r in rows if r["policy"]==a and r["reference"]==b]
        print(a,b,"summary runs",sum(r["rows"] for r in z if r["file"]=="summary.csv"),"rows",sum(r["rows"] for r in z),"exact except policy",sum(r["exact_except_policy"] for r in z),"reason-neutral",sum(r["reason_neutral_match"] for r in z),"fields",sorted(set(k for r in z for k in r["difference_fields"].split(";") if k)))
if __name__=="__main__":main()
