"""Passive all-organism life history observer. No random draws or decision inputs."""
from model import World

class ObservedWorld(World):
    def __init__(self,config,seed):
        self.life_records={}
        super().__init__(config,seed)
    def _add(self,x,y,energy,strategy="independent",parent_id=None):
        a=super()._add(x,y,energy,strategy,parent_id)
        self.life_records[a.id]=dict(id=a.id,parent_id=parent_id,birth_tick=self.tick,age=None,end_tick=None,cause=None)
        return a
    def _die(self,a,starvation):
        r=self.life_records[a.id]
        assert r["end_tick"] is None and a.age==self.tick-r["birth_tick"]
        r.update(age=a.age,end_tick=self.tick,cause="starvation" if starvation else "age")
        super()._die(a,starvation)
    def lifetime_outcomes(self):
        for a in self.agents.values():
            r=self.life_records[a.id]
            assert a.age==self.tick-r["birth_tick"]
            r.update(age=a.age,end_tick=self.tick,cause="censored")
        assert len(self.life_records)==self.c.initial_population+self.births
        assert sum(r["cause"]=="starvation" for r in self.life_records.values())==self.starved
        assert sum(r["cause"]=="age" for r in self.life_records.values())==self.aged
        assert sum(r["cause"]=="censored" for r in self.life_records.values())==len(self.agents)
        return list(self.life_records.values())
