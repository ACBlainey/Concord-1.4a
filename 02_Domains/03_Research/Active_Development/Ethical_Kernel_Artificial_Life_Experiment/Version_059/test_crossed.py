import unittest
from crossed import *
from compare055 import cadence_config
from model import simulate
from publication import PublicationWorld,Transient5,Persistent5,Transient10,Persistent10
from retention import Retention3,Retention5,Retention10
class CrossedTests(unittest.TestCase):
    def test_factorial(self):
        self.assertEqual(len(CLASSES),15)
        self.assertEqual(set(zip(POLL.values(),RETENTION.values())),{(p,r) for p in POLLS for r in DURATIONS})
        for p,r in zip(CONTROLS,(Transient5,Retention3,Retention5,Retention10,Persistent5)):
            self.assertIs(CLASSES[p],r)
        self.assertIs(CLASSES[label(10,1)],Transient10)
        self.assertIs(CLASSES[label(10,20)],Persistent10)
        for p,c in CLASSES.items():
            self.assertTrue(issubclass(c,PublicationWorld))
            self.assertEqual(c.poll_period,POLL[p])
            self.assertEqual(c.retirement,RETENTION[p])
    def test_retention_with_poll(self):
        for p,c in CLASSES.items():
            w=c(cadence_config("fine",0,100,65),1001)
            self.assertEqual(w.c.message_period,5)
            a=next(iter(w.agents.values()))
            s=w._sector(a)
            w.tick=3;report=("region",0,7,3,3,9999)
            w.pending.append((s,report,None,3));w._publish_commit()
            self.assertEqual(w._query(a,s),(None,None))
            w.tick=3+RETENTION[p];self.assertIsNotNone(w._query(a,s)[0])
            w.tick+=1;self.assertIsNone(w._query(a,s)[0])
    def test_full_matched_sample(self):
        cfg=cadence_config("broad",4,100,65)
        hs=[simulate(cfg,1001,100,verify=True,world_class=CLASSES[label(p,r)])["history"] for p,r in ((3,3),(5,5),(10,10))]
        for h in hs:
            self.assertEqual([x["renewal_attempts"] for x in h],[x["renewal_attempts"] for x in hs[0]])
            self.assertEqual(h[-1]["message_energy"],0)
            self.assertGreater(h[-1]["query_replies"],0)
if __name__=="__main__":unittest.main()
