import unittest
from compare054 import cadence_config,CLASSES,RETENTION,POLL
from publication import PublicationWorld,Transient5,Persistent5
from model import simulate
class RetentionTests(unittest.TestCase):
    def test_endpoints_and_cadence(self):
        self.assertIs(CLASSES["T5"],Transient5)
        self.assertIs(CLASSES["B5"],Persistent5)
        for p,cls in CLASSES.items():
            self.assertTrue(issubclass(cls,PublicationWorld))
            self.assertEqual(cls.poll_period,POLL[p])
            self.assertEqual(cls.retirement,RETENTION[p])
    def test_retention_and_semantic_expiry(self):
        for p,cls in CLASSES.items():
            w=cls(cadence_config("fine",0,100,65),901)
            a=next(iter(w.agents.values()));s=w._sector(a)
            w.tick=3;r=("region",0,7,3,3,9999)
            w.pending.append((s,r,(1,1,1,8,3,5,9999),3))
            w._publish_commit()
            self.assertEqual(w._query(a,s),(None,None))
            w.tick=4;self.assertEqual(w._query(a,s)[0],(r,3))
            w.tick=3+RETENTION[p]
            # Semantic expiry at 20 ticks may pre-empt retention.
            self.assertIsNotNone(w._query(a,s)[0])
            w.tick+=1;self.assertIsNone(w._query(a,s)[0])
            w.tick=5;self.assertIsNone(w._query(a,s)[1])
            self.assertFalse(w._valid((("region",0,7,-17,3,9999),3),0,4))
    def test_matched_runs(self):
        histories=[simulate(cadence_config("broad",4,100,65),901,100,verify=True,world_class=c)["history"] for c in CLASSES.values()]
        for h in histories:
            self.assertEqual([r["renewal_attempts"] for r in h],[r["renewal_attempts"] for r in histories[0]])
            self.assertEqual(h[-1]["message_energy"],0)
            self.assertGreater(h[-1]["query_replies"],0)
if __name__=="__main__":unittest.main()
