"""Freshness threshold only; exact V057 conditional retrieval mechanism."""
from retrieval057 import ConditionalRetrieval,CLASSES as OLD,FALLBACK,REASONS,ATTEMPT_KEYS,REPLY_KEYS,PULL_COUNTERS
LEVELS_AGE=(3,6,9,12,15,18,21)
def label(age):return "S3" if age==12 else f"S{age:02}"
CONTROLS=("P03R10","L10","P10R10")
ARCHIVE_CONTROLS=CONTROLS+("S3",)
ADAPTIVE=tuple(label(a) for a in LEVELS_AGE)
POLICIES=CONTROLS+ADAPTIVE
AGES={label(a):a for a in LEVELS_AGE}
PUB={p:5 for p in POLICIES}
RETENTION={p:10 for p in POLICIES}
POLL={"P03R10":3,"L10":5,"P10R10":10,**{p:None for p in ADAPTIVE}}
TRIGGERS={p:("stale",) for p in ADAPTIVE}
COOLDOWN={p:3 for p in ADAPTIVE}
CLASSES={p:OLD[p] for p in ARCHIVE_CONTROLS}
for p in ADAPTIVE:
    if p not in CLASSES:
        CLASSES[p]=type(p,(ConditionalRetrieval,),{"triggers":TRIGGERS[p],"cooldown":3,"stale_age":AGES[p],"__module__":__name__})
