"""V059 fallback interval amplitude; reuse exact V058 controls."""
from amplitude058 import CLASSES as OLD, ConditionalRetrieval, REASONS, ATTEMPT_KEYS, REPLY_KEYS, PULL_COUNTERS
THRESHOLDS=(12,21)
INTERVALS=(5,10,15,20,"off")
OFF_SENTINEL=10**9
def label(t,f):
    if f==10:return "S3" if t==12 else "S21"
    return f"T{t}F{f}"
CONTROLS=("L10",)
ARCHIVE_CONTROLS=("L10","S3","S21")
ADAPTIVE=tuple(label(t,f) for t in THRESHOLDS for f in INTERVALS)
POLICIES=CONTROLS+ADAPTIVE
AGES={label(t,f):t for t in THRESHOLDS for f in INTERVALS}
FALLBACKS={label(t,f):f for t in THRESHOLDS for f in INTERVALS}
BOUNDS={p:OFF_SENTINEL if f=="off" else f for p,f in FALLBACKS.items()}
PUB={p:5 for p in POLICIES}
RETENTION={p:10 for p in POLICIES}
POLL={"L10":5,**{p:None for p in ADAPTIVE}}
COOLDOWN={p:3 for p in ADAPTIVE}
TRIGGERS={p:("stale",) for p in ADAPTIVE}
CLASSES={p:OLD[p] for p in ARCHIVE_CONTROLS}
for p in ADAPTIVE:
    if p not in CLASSES:
        CLASSES[p]=type(p,(OLD[label(AGES[p],10)],),{"fallback":BOUNDS[p],"__module__":__name__})
