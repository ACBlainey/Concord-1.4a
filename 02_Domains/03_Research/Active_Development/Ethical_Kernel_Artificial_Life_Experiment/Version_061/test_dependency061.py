import unittest
from compare060 import cadence_config
from dependency061 import *
from model import simulate
class DependencyTests(unittest.TestCase):
    def test_schedule(self):
        for d in DURATIONS:
            for t in TIERS:
                w=CLASSES[label(d,t)](cadence_config("fine",0,100,65),1601)
                a=next(iter(w.agents.values()))
                for tick in (80,81,85,86,105,106,80+d,81+d):
                    w.tick=tick
                    fail=81<=tick<=80+d
                    self.assertEqual(w.failed(),fail)
                    self.assertEqual(w.peer_active(),LATENCY[t] is not None and 81+(LATENCY[t] or 0)<=tick<=80+d)
                    if fail:self.assertEqual(w._query(a,w._sector(a)),(None,None))
    def test_preoutage_and_transport(self):
        cfg=cadence_config("broad",4,100,65)
        h=simulate(cfg,1601,180,verify=True,world_class=CLASSES[HEALTHY])["history"]
        for p in POLICIES[1:]:
            d,t=DESIGN[p]
            g=simulate(cfg,1601,180,verify=True,world_class=CLASSES[p])["history"]
            self.assertEqual([{k:v for k,v in a.items() if k not in ("pull_fallback","pull_reply_fallback","pull_stale","pull_reply_stale")} for a in h[:81]],[{k:v for k,v in a.items() if k not in ("pull_fallback","pull_reply_fallback","pull_stale","pull_reply_stale","board_failed","peer_active",*PEER_COUNTERS)} for a in g[:81]])
            end=80+d
            self.assertEqual(g[end]["query_replies"],g[80]["query_replies"])
            self.assertEqual(g[end]["publication_attempts"],g[80]["publication_attempts"])
            self.assertEqual(g[end]["board_current_records"],0)
            self.assertEqual(g[end]["peer_received"],g[-1]["peer_received"])
            if t in ("lost","timer"):self.assertEqual(g[end]["peer_received"],0)
    def test_peer_dedicated_ledger(self):
        w=CLASSES[label(80,"peer_ready")](cadence_config("fine",4,100,65),1601)
        for _ in range(80):w.step()
        board=w.sent_ledger
        for _ in range(40):w.step();w.check()
        self.assertIs(w.sent_ledger,board)
        self.assertIsNot(w.peer_ledger,board)
        self.assertGreater(w.peer_counts["peer_received"],0)
    def test_timer_is_not_a_service(self):
        w=CLASSES[label(80,"timer")](cadence_config("fine",0,100,65),1601)
        a=next(iter(w.agents.values()))
        w.tick=100;w.last_query[a.id]=80
        self.assertTrue(w._should_poll(a,False))
        self.assertEqual(w._query(a,w._sector(a)),(None,None))
if __name__=="__main__":unittest.main()
