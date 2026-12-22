"""Local directed contact-scope controllers and passive slot instrumentation."""
from dataclasses import replace
from scope063 import CLASSES as OLD,ReachMixin,PEER_RANGES
from addressed import AddressedWorld
FIXED=tuple(f"peer{n}" for n in PEER_RANGES)
ADAPTIVE=("contact2","contact4","graded")
POLICIES=FIXED+ADAPTIVE
NEW_SLOT=("scope_slots","scope_radius_sum","scope_probes","scope_target_sum","scope_target_met","scope_contacts_sum",*(f"scope_r{r}" for r in PEER_RANGES),*(f"scope_target{r}" for r in (1,2,4)))
def graded_target(age):
    return 1 if age<=5 else 2 if age<=12 else 4
def select_scope(count,target):
    for i,r in enumerate(PEER_RANGES,1):
        n=count(r)
        if n>=target or r==PEER_RANGES[-1]:return r,n,i
class SlotMixin:
    adaptive=False
    def __init__(self,config,seed):
        self.scope_by_id={}
        self.slot={k:0 for k in NEW_SLOT}
        super().__init__(config,seed)
        self._range_configs={r:replace(config,message_range=r) for r in PEER_RANGES}
    def _die(self,a,starvation):
        self.scope_by_id.pop(a.id,None)
        super()._die(a,starvation)
    def _count(self,a,r):
        return sum(bid!=a.id and abs(x-a.x)+abs(y-a.y)<=r for (x,y),bid in self.occupied.items())
    def _choose(self,a):
        if not self.adaptive:return self.c.message_range,0,0,0
        target=self.target
        if target==0:
            age=min((self.tick-r[1] for r in a.region_reports.values() if 0<=self.tick-r[1]<=20),default=21)
            target=graded_target(age)
        r,n,probes=select_scope(lambda rad:self._count(a,rad),target)
        return r,n,probes,target
    def _send(self,a,observed):
        if (self.tick+a.id)%self.c.message_period:return super()._send(a,observed)
        r,n,probes,target=self._choose(a)
        z=self.slot;z["scope_slots"]+=1;z["scope_radius_sum"]+=r;z[f"scope_r{r}"]+=1
        if self.adaptive:
            self.scope_by_id[a.id]=r
            z["scope_probes"]+=probes;z["scope_target_sum"]+=target;z["scope_contacts_sum"]+=n
            z["scope_target_met"]+=int(n>=target);z[f"scope_target{target}"]+=1
        original=self.c
        try:
            if self.adaptive:self.c=self._range_configs[r]
            return super()._send(a,observed)
        finally:self.c=original
    def stats(self):
        return dict(super().stats(),**self.slot)
    def check(self):
        super().check()
        z=self.slot;s=z["scope_slots"]
        assert s==self.gate["slots"]==sum(z[f"scope_r{r}"] for r in PEER_RANGES)
        assert z["scope_radius_sum"]==sum(r*z[f"scope_r{r}"] for r in PEER_RANGES)
        if self.adaptive:
            assert s<=z["scope_probes"]<=4*s
            assert s==sum(z[f"scope_target{r}"] for r in (1,2,4))
            assert z["scope_target_sum"]==sum(r*z[f"scope_target{r}"] for r in (1,2,4))
            assert z["scope_target_met"]<=s
            assert self.scope_by_id.keys()<=self.agents.keys()
        else:assert not any(z[k] for k in ("scope_probes","scope_target_sum","scope_target_met"))
class DirectedReach(ReachMixin):
    directed_scope=True
    def _reach_counts(self):
        return [(a,self._count(a,self.scope_by_id.get(a.id,4))) for a in self.agents.values()]
class Adaptive(SlotMixin,DirectedReach,AddressedWorld):
    kind="peer"
    adaptive=True
CLASSES={p:type(p,(SlotMixin,OLD[p]),{"__module__":__name__}) for p in FIXED}
CLASSES.update({p:type(p,(Adaptive,),{"target":target,"__module__":__name__}) for p,target in zip(ADAPTIVE,(2,4,0))})
