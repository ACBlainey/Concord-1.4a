import unittest
from amplitude058 import *
from compare058 import cadence_config
from model import simulate

class AmplitudeTests(unittest.TestCase):
    def test_exact_controls_and_single_parameter(self):
        self.assertEqual(len(CLASSES),10)
        for p in ARCHIVE_CONTROLS:self.assertIs(CLASSES[p],OLD[p])
        for t in LEVELS_AGE:
            p=label(t);cls=CLASSES[p]
            self.assertTrue(issubclass(cls,ConditionalRetrieval))
            self.assertEqual(cls.stale_age,t)
            self.assertEqual(cls.cooldown,3)
            self.assertEqual(cls.fallback,10)
            self.assertEqual(cls.triggers,("stale",))
            self.assertEqual(cls.retirement,10)
    def test_threshold_boundary_and_fallback(self):
        for t in LEVELS_AGE:
            p=label(t);w=CLASSES[p](cadence_config("fine",0,100,65),1301)
            a=next(iter(w.agents.values()));w.boards=None
            w.tick=30;w.last_query[a.id]=27
            a.region_reports[0]=(4,w.tick-t+1,1,999)
            self.assertFalse(w._should_poll(a,False),(p,t))
            w.tick+=1
            self.assertTrue(w._should_poll(a,False),(p,t))
            self.assertEqual(w.pull_counts["pull_stale"],1)
            w.tick=40;a.region_reports[0]=(4,40,1,999)
            self.assertFalse(w._should_poll(a,False))
            w.tick=41
            self.assertTrue(w._should_poll(a,False))
            self.assertEqual(w.pull_counts["pull_fallback"],1)
    def test_matched_verified_trials(self):
        cfg=cadence_config("broad",4,100,65)
        hs=[simulate(cfg,1301,100,verify=True,world_class=CLASSES[p])["history"] for p in POLICIES]
        for p,h in zip(POLICIES,hs):
            self.assertEqual([x["renewal_attempts"] for x in h],[x["renewal_attempts"] for x in hs[0]])
            self.assertEqual(h[-1]["message_energy"],0)
            if p in ADAPTIVE:
                self.assertEqual(sum(h[-1][k] for k in ATTEMPT_KEYS),h[-1]["query_attempts"])
                self.assertLessEqual(h[-1]["pull_max_gap"],10)
if __name__=="__main__":unittest.main()
