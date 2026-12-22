import unittest
from legacy060 import *
from compare060 import cadence_config
from model import simulate
class LegacyTests(unittest.TestCase):
    def test_states(self):
        for d in DURATIONS:
            for t in TIERS:
                w=CLASSES[label(d,t)](cadence_config("fine",0,100,65),1501)
                for tick in range(0,180):
                    w.tick=tick
                    fail=START<=tick<START+d
                    self.assertEqual(w.failed(),fail)
                    delay=LATENCY[t]
                    self.assertEqual(w.timer_active(),t=="hot" or (fail and delay is not None and tick>=START+delay))
    def test_first_and_failed_stale_and_activation(self):
        for t in TIERS:
            w=CLASSES[label(80,t)](cadence_config("fine",0,100,65),1501)
            a=next(iter(w.agents.values()))
            a.region_reports.clear()
            w.tick=80
            self.assertTrue(w._should_poll(a,False))
            w.tick=83
            self.assertFalse(w._should_poll(a,False)) # age trigger failed, timer not due
            self.assertEqual(w.legacy_blocked_stale,1)
            w.tick=100
            self.assertEqual(w._should_poll(a,False),t in ("hot","dormant"))
            if t=="archive":
                w.tick=105
                self.assertFalse(w._should_poll(a,False))
                w.tick=106
                self.assertTrue(w._should_poll(a,False))
            if t=="lost":
                w.tick=160
                self.assertFalse(w._should_poll(a,False))
                w.tick=161
                self.assertTrue(w._should_poll(a,False))
    def test_exact_pre_outage_and_conservation(self):
        cfg=cadence_config("broad",4,100,65)
        base=simulate(cfg,1501,100,verify=True,world_class=CLASSES[HEALTHY])["history"]
        for p in POLICIES[1:]:
            h=simulate(cfg,1501,100,verify=True,world_class=CLASSES[p])["history"]
            for a,b in zip(base[:81],h[:81]):
                allowed={"pull_fallback","pull_reply_fallback","pull_stale","pull_reply_stale"}
                self.assertEqual({k:v for k,v in a.items() if k not in allowed},{k:v for k,v in b.items() if k not in allowed and not k.startswith("legacy_")},p)
            self.assertEqual([x["renewal_attempts"] for x in h],[x["renewal_attempts"] for x in base])
            self.assertEqual(h[-1]["message_energy"],0)
            self.assertEqual(h[-1]["pull_stale"],h[80]["pull_stale"])
if __name__=="__main__":unittest.main()
