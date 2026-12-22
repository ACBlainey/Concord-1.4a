"""V063 Passive reach observer and configured communication scopes."""
import hashlib,json
from collections import Counter
from architecture062 import CLASSES as OLD
PEER_RANGES=(4,8,12,18); BOARD_SIDES=(4,7,12,18)
POLICIES=tuple(f"peer{n}" for n in PEER_RANGES)+tuple(f"board{n}" for n in BOARD_SIDES)
NEW=("contact_actor_ticks","contact_incidence_ticks","contact_covered_ticks","isolated_covered_ticks","food_map_sha256")
class ReachMixin:
    def __init__(self,config,seed):
        self.contact_actor_ticks=self.contact_incidence_ticks=self.contact_covered_ticks=self.isolated_covered_ticks=0
        super().__init__(config,seed)
        self.food_map_sha256=hashlib.sha256(json.dumps([self.food,self.patch_mask],separators=(",",":")).encode()).hexdigest()
    def _reach_counts(self):
        actors=list(self.agents.values())
        if self.kind=="board":
            sizes=Counter(self._sector(a) for a in actors)
            return [(a,sizes[self._sector(a)]-1) for a in actors]
        n=len(actors);counts=[0]*n
        coords=[(a.x,a.y) for a in actors];radius=self.c.message_range
        for i,(x,y) in enumerate(coords):
            for j in range(i+1,n):
                xx,yy=coords[j]
                if abs(x-xx)+abs(y-yy)<=radius:
                    counts[i]+=1;counts[j]+=1
        return list(zip(actors,counts))
    def step(self):
        super().step()
        for a,count in self._reach_counts():
            covered=any(0<=self.tick-r[1]<=20 for r in a.region_reports.values())
            self.contact_actor_ticks+=int(count>0)
            self.contact_incidence_ticks+=count
            self.contact_covered_ticks+=int(covered and count>0)
            self.isolated_covered_ticks+=int(covered and not count)
    def check(self):
        super().check()
        assert self.contact_covered_ticks+self.isolated_covered_ticks==self.covered_agent_ticks
        assert 0<=self.contact_covered_ticks<=self.contact_actor_ticks<=self.contact_incidence_ticks
        assert self.contact_actor_ticks<=self.coverage_population_ticks
        assert self.isolated_covered_ticks<=self.coverage_population_ticks-self.contact_actor_ticks
        if not getattr(self,"directed_scope",False):assert self.contact_incidence_ticks%2==0
    def stats(self):
        return dict(super().stats(),**{k:getattr(self,k) for k in NEW})
CLASSES={}
for n in PEER_RANGES:CLASSES[f"peer{n}"]=type(f"peer{n}",(ReachMixin,OLD["peer"]),{"kind":"peer","__module__":__name__})
for n in BOARD_SIDES:CLASSES[f"board{n}"]=type(f"board{n}",(ReachMixin,OLD["board"]),{"kind":"board","sector_size":n,"__module__":__name__})
