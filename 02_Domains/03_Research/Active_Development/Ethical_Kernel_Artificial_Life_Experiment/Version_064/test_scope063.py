import unittest
from scope063 import *
from run063 import config
from architecture062 import CLASSES as OLD
from model import simulate
class ScopeTests(unittest.TestCase):
    def test_geometry_boundary(self):
        for p,expect in [("peer4",[2,1,1]),("peer8",[2,2,2]),("board4",[1,1,0]),("board7",[2,2,2])]:
            w=CLASSES[p](config("fine",8,p),1801)
            # Probe three actor positions only; no physical simulation/check on this synthetic state.
            actors=list(w.agents.values())[:3]
            w.agents={a.id:a for a in actors}
            for a,(x,y) in zip(actors,[(3,1),(3,3),(5,0)]):a.x=x;a.y=y
            self.assertEqual([n for _,n in w._reach_counts()],expect,p)
    def test_reference_telemetry(self):
        for p,base in [("peer12","peer"),("board7","board")]:
            cfg=config("fine",60,p)
            old=simulate(cfg,1801,80,verify=True,world_class=OLD[base])["history"]
            new=simulate(cfg,1801,80,verify=True,world_class=CLASSES[p])["history"]
            self.assertEqual(old,[{k:v for k,v in t.items() if k not in NEW} for t in new])
    def test_all_scopes(self):
        for p in POLICIES:
            w=CLASSES[p](config("broad",8,p),1801)
            for _ in range(80):w.step();w.check()
            self.assertEqual(w.contact_covered_ticks+w.isolated_covered_ticks,w.covered_agent_ticks)
    def test_board_capacity_bound_is_configured(self):
        for p in ["board4","board7","board12","board18"]:
            w=CLASSES[p](config("fine",8,p),1901)
            for _ in range(40):w.step();w.check()
            n=w.sector_size
            self.assertLessEqual(w.max_total_board_records,2*w.board_cap*((w.c.width+n-1)//n)*((w.c.height+n-1)//n))
if __name__=="__main__":unittest.main()
