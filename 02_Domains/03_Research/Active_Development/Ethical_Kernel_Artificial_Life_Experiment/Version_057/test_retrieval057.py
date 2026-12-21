import unittest
from retrieval057 import *
from compare057 import cadence_config
from publication057 import PublicationWorld
from model import simulate

class RetrievalTests(unittest.TestCase):
    def make(self,p):
        w=CLASSES[p](cadence_config("fine",0,100,65),1201)
        a=next(iter(w.agents.values()))
        return w,a
    def test_controls_and_parity(self):
        cfg=cadence_config("fine",4,100,65)
        for p in CONTROLS:
            self.assertIs(CLASSES[p],OLD[p])
            class Equivalent(PublicationWorld):
                retirement=10
                poll_period=POLL[p]
            a=simulate(cfg,1201,100,verify=True,world_class=CLASSES[p])
            b=simulate(cfg,1201,100,verify=True,world_class=Equivalent)
            for k in ("history","founders","opportunities","lifetimes","facilities"):
                self.assertEqual(a[k],b[k],(p,k))
    def test_entry_latch_cooldown_and_fallback(self):
        w,a=self.make("E3")
        w.boards=None # Decision must be independent of board contents.
        w.tick=1;self.assertTrue(w._should_poll(a,True))
        w.tick=2;self.assertFalse(w._should_poll(a,True))
        self.assertIn(a.id,w.pending_entry)
        w.tick=3;self.assertFalse(w._should_poll(a,False))
        w.tick=4;self.assertTrue(w._should_poll(a,False))
        self.assertNotIn(a.id,w.pending_entry)
        for tick in range(5,14):
            w.tick=tick;self.assertFalse(w._should_poll(a,False))
        w.tick=14;self.assertTrue(w._should_poll(a,False))
        self.assertEqual([w.pull_counts["pull_"+r] for r in REASONS],[1,1,1,0,0])
    def test_stale_threshold_and_plan_need(self):
        w,a=self.make("S3");w.boards=None
        w.tick=1;self.assertTrue(w._should_poll(a,True))
        a.region_reports[0]=(4,1,1,999)
        # Keep stored report <12 ticks old; fallback overrides stale if due.
        w.tick=6;self.assertFalse(w._should_poll(a,False))
        w.last_query[a.id]=7;w.tick=12;self.assertFalse(w._should_poll(a,False))
        w.tick=13;self.assertTrue(w._should_poll(a,False));self.assertEqual(w.pull_counts["pull_stale"],1)
        w,a=self.make("ESP5");w.boards=None
        w.tick=1;self.assertTrue(w._should_poll(a,True))
        a.region_reports[0]=(4,1,1,999);a.plan=None;a.opportunity_commitment=None;a.energy=9
        w.tick=5;self.assertFalse(w._should_poll(a,False))
        w.tick=6;self.assertTrue(w._should_poll(a,False))
        self.assertEqual(w.pull_counts["pull_plan"],1)
    def test_matched_verified_runs(self):
        hs=[simulate(cadence_config("broad",4,100,65),1201,100,verify=True,world_class=CLASSES[p])["history"] for p in POLICIES]
        for p,h in zip(POLICIES,hs):
            self.assertEqual([x["renewal_attempts"] for x in h],[x["renewal_attempts"] for x in hs[0]])
            self.assertEqual(h[-1]["message_energy"],0)
            if p in ADAPTIVE:
                self.assertEqual(sum(h[-1][k] for k in ATTEMPT_KEYS),h[-1]["query_attempts"])
                self.assertLessEqual(h[-1]["pull_max_gap"],10)
if __name__=="__main__":unittest.main()
