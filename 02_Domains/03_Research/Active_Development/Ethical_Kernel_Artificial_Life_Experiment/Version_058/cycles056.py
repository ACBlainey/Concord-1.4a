"""V056: cross publication and polling cadence; retention fixed at ten."""
from crossed import CLASSES as OLD
from publication056 import PublicationWorld
PERIODS56=(3,5,10)
CONTROLS=("P03R10","L10","P10R10")
def label(pub,poll,phase=0):
    return CONTROLS[PERIODS56.index(poll)] if pub==5 and phase==0 else f"S{pub:02}P{poll:02}H{phase}"
COMBOS=tuple((s,p,0) for s in PERIODS56 for p in PERIODS56)+tuple((s,s,1) for s in PERIODS56)
POLICIES=tuple(label(*c) for c in COMBOS)
PUB={label(*c):c[0] for c in COMBOS}
POLL={label(*c):c[1] for c in COMBOS}
PHASE={label(*c):c[2] for c in COMBOS}
RETENTION={p:10 for p in POLICIES}
CLASSES={p:OLD[p] for p in CONTROLS}
for p in POLICIES:
    if p not in CLASSES:
        CLASSES[p]=type(p,(PublicationWorld,),{"poll_period":POLL[p],"poll_phase":PHASE[p],"retirement":10,"__module__":__name__})
