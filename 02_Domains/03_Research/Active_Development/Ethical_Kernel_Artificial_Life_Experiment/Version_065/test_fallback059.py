import unittest
from fallback059 import *
from compare059 import cadence_config
from model import simulate

class FallbackTests(unittest.TestCase):
    def test_controls_and_fallback_only(self):
        self.assertEqual(len(CLASSES),11)
        for p in ARCHIVE_CONTROLS:self.assertIs(CLASSES[p],OLD[p])
        for t in THRESHOLDS:
            for f in INTERVALS:
                p=label(t,f);cls=CLASSES[p]
                self.assertTrue(issubclass(cls,OLD[label(t,10)]))
                self.assertEqual(cls.stale_age,t)
                self.assertEqual(cls.cooldown,3)
                self.assertEqual(cls.fallback,BOUNDS[p])
                self.assertEqual(cls.triggers,("stale",))
                self.assertEqual(cls.retirement,10)
    def test_priority_and_threshold_boundaries(self):
        for t in THRESHOLDS:
            for f in INTERVALS:
                p=label(t,f)
                w=CLASSES[p](cadence_config("fine",0,100,65),1401)
                a=next(iter(w.agents.values()))
                w.tick=40
                self.assertTrue(w._should_poll(a,False))
                self.assertEqual(w.pull_counts["pull_first"],1)
                w.tick=42
                self.assertFalse(w._should_poll(a,False))
                self.assertEqual(w.pull_counts["pull_skip_cooldown"],1)
                w.tick=43
                a.region_reports[0]=(4,43-t+1,1,999)
                self.assertFalse(w._should_poll(a,False))
                w.tick=44
                self.assertTrue(w._should_poll(a,False))
                self.assertEqual(w.pull_counts["pull_stale"],1)
                if f=="off":
                    # Even after whole trial duration, valid report prevents query.
                    w.tick=400;a.region_reports[0]=(4,400,1,999)
                    self.assertFalse(w._should_poll(a,False))
                    self.assertEqual(w.pull_counts["pull_fallback"],0)
                    a.region_reports.clear()
                    self.assertTrue(w._should_poll(a,False))
                    self.assertEqual(w.pull_counts["pull_stale"],2)
                else:
                    w.tick=44+f-1;a.region_reports[0]=(4,w.tick,1,999)
                    self.assertFalse(w._should_poll(a,False))
                    w.tick+=1
                    self.assertTrue(w._should_poll(a,False))
                    self.assertEqual(w.pull_counts["pull_fallback"],1)
    def test_matched_verified_trials(self):
        cfg=cadence_config("broad",4,100,65)
        hs=[simulate(cfg,1401,100,verify=True,world_class=CLASSES[p])["history"] for p in POLICIES]
        for p,h in zip(POLICIES,hs):
            self.assertEqual([x["renewal_attempts"] for x in h],[x["renewal_attempts"] for x in hs[0]])
            self.assertEqual(h[-1]["message_energy"],0)
            if p in ADAPTIVE:
                self.assertEqual(sum(h[-1][k] for k in ATTEMPT_KEYS),h[-1]["query_attempts"])
                self.assertLessEqual(h[-1]["pull_max_gap"],BOUNDS[p])
                if FALLBACKS[p]=="off":self.assertEqual(h[-1]["pull_fallback"],0)
if __name__=="__main__":unittest.main()
