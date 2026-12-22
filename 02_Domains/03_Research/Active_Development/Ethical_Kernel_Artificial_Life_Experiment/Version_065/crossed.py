"""V055 factorial. Only polling cadence and board retirement vary."""
from publication import PublicationWorld,Transient5,Persistent5,Transient10,Persistent10
from retention import Retention3,Retention5,Retention10
DURATIONS=(1,3,5,10,20)
POLLS=(3,5,10)
CONTROLS=("T5","L03","L05","L10","B5")
def label(p,r):
    return CONTROLS[DURATIONS.index(r)] if p==5 else f"P{p:02}R{r:02}"
POLICIES=tuple(label(p,r) for p in POLLS for r in DURATIONS)
POLL={label(p,r):p for p in POLLS for r in DURATIONS}
RETENTION={label(p,r):r for p in POLLS for r in DURATIONS}
CLASSES=dict(zip(CONTROLS,(Transient5,Retention3,Retention5,Retention10,Persistent5)))
CLASSES.update({label(10,1):Transient10,label(10,20):Persistent10})
for policy in POLICIES:
    if policy not in CLASSES:
        CLASSES[policy]=type(policy,(PublicationWorld,),{"poll_period":POLL[policy],"retirement":RETENTION[policy],"__module__":__name__})
