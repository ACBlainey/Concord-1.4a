"""Post-trial tick-level timing from complete deterministic V041 checkpoints.
Rerun compare.py to regenerate checkpoints if not present in the archive.
"""
import csv,gzip,json
from pathlib import Path
from collections import Counter
from compare import write

EVENTS=("deferred_created","deferred_coalesced","deferred_activated","deferred_ready","deferred_merged","deferred_birth_closed","deferred_expired","deferred_extinct","deferred_request_fulfilled","deferred_request_lapsed")
def main():
    rows=[];timing=Counter();n=0
    for d in sorted(Path(".").glob("comparison_*")):
        scale,mode=d.name.split("_")[1:]
        for p in sorted((d/"checkpoints").glob("*_deferred_*.json.gz")):
            breeding,*parts,seed=p.name.removesuffix(".json.gz").split("_")
            arm="_".join(parts)
            with gzip.open(p,"rt") as f:r=json.load(f)
            n+=1;h=r["history"]
            assert len(h)==401 and r["config"]["deferred_development"]
            for before,after in zip(h,h[1:]):
                delta={k:after[k]-before[k] for k in EVENTS}
                if not any(delta.values()):continue
                tick=after["tick"];position=(tick-1)%80
                rows.append(dict(scale=scale,mode=mode,breeding=breeding,arm=arm,seed=seed,tick=tick,regime_position=position,**delta,deferred_pending_at_tick_end=after["deferred_pending"],converted_request_pending_at_tick_end=after["deferred_request_pending"]))
                for k,v in delta.items():
                    if v:timing[breeding,arm,position,k]+=v
    assert n==240, f"Need 240 treatment checkpoints, found {n}"
    write(Path("deferred_transitions.csv.gz"),rows)
    write(Path("deferred_event_timing.csv"),[dict(breeding=b,arm=a,regime_position=p,event=k,count=v) for (b,a,p,k),v in sorted(timing.items())])
    print(n,"treatment checkpoints;",len(rows),"tick-level transition rows")
if __name__=="__main__":main()
