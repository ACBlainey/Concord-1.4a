import unittest
from compare052 import cadence_config
from model import simulate
from publication import Transient5,Persistent5,Transient10,Persistent10

class PublicationTests(unittest.TestCase):
    def world(self,cls):return cls(cadence_config("fine",0,100,65),901)
    def test_scope_and_persistence(self):
        for cls in (Transient5,Persistent5):
            w=self.world(cls);a=next(iter(w.agents.values()))
            sector=w._sector(a);other=((sector[0]+1)%6,sector[1])
            w.tick=3;report=("region",0,7,3,3,999)
            w.pending.append((sector,report,None,3))
            self.assertEqual(w._query(a,sector),(None,None)) # not committed
            w._publish_commit()
            self.assertEqual(w._query(a,sector),(None,None)) # same tick
            w.tick=4;self.assertEqual(w._query(a,sector)[0],(report,3))
            self.assertEqual(w._query(a,other),(None,None))
            w.tick=5
            self.assertEqual(w._query(a,sector)[0] is not None,cls.retirement>1)
            w._prune(24);self.assertNotIn(sector,w.boards)
    def test_rank_capacity_and_replacement(self):
        w=self.world(Persistent5);s=(0,0);w.tick=10
        for k in range(9):
            w.pending.append((s,("region",k,7,9,3,999),None,10))
        w._publish_commit()
        self.assertEqual(len(w.boards[s][0]),8)
        self.assertNotIn(0,w.boards[s][0])
        self.assertEqual(w.board_counts["board_evictions"],1)
        w.pending.extend([(s,("region",1,6,8,3,999),None,10),(s,("region",1,8,10,3,999),None,10)])
        w._publish_commit()
        self.assertEqual(w.boards[s][0][1][0][2],8)
        self.assertEqual(w.board_replacements,1)
        self.assertEqual(w.board_counts["publication_no_update"],1)
    def test_filter_against_reader_state_and_author(self):
        w=self.world(Persistent5);a=next(iter(w.agents.values()));s=w._sector(a)
        w.tick=5;w.pending.extend([(s,("region",0,8,5,3,a.id),None,5),(s,("region",1,7,5,3,999),None,5),
                                  (s,("region",2,6,5,3,998),(1,1,1,8,5,9,997),5)])
        w._publish_commit();w.tick=6
        self.assertEqual(w._query(a,s)[0][0][1],1) # skip own top
        a.region_reports[1]=(7,5,3,999)
        self.assertEqual(w._query(a,s)[0][0][1],2)
        a.region_reports[2]=(6,5,3,998)
        self.assertIsNone(w._query(a,s)[0])
        self.assertIsNotNone(w._query(a,s)[1]);w.tick=9;self.assertIsNone(w._query(a,s)[1])
    def test_preentry_absent_author_read(self):
        w=self.world(Persistent5);a=next(iter(w.agents.values()));s=w._sector(a)
        w.tick=5;w.pending.append((s,("region",0,7,5,3,9999),None,5));w._publish_commit()
        w.tick=10-a.id%5 # scheduled poll at tick >=6
        self.assertGreaterEqual(w.tick,6)
        w._receive(a)
        self.assertEqual(w.board_counts["query_replies"],1)
        self.assertEqual(w.board_counts["reply_late"],int(w.tick>6))
        self.assertEqual(w.board_counts["reply_preentry"],1)
        self.assertEqual(w.board_counts["reply_absent_author"],1)
        self.assertEqual(a.region_reports[0][3],9999)
        self.assertEqual(w.messages_sent,w.messages_received)
    def test_full_matched_runs(self):
        cfg=cadence_config("broad",4,100,65)
        sims=[simulate(cfg,901,100,verify=True,world_class=x) for x in (Transient5,Persistent5,Transient10,Persistent10)]
        for i,r in enumerate(sims):
            h=r["history"][-1]
            self.assertEqual(h["query_replies"],h["messages_sent"])
            self.assertEqual(h["message_energy"],0)
            self.assertEqual([x["renewal_attempts"] for x in r["history"]],[x["renewal_attempts"] for x in sims[0]["history"]])
            self.assertGreater(h["query_replies"],0)
            if i%2==0:self.assertEqual(h["reply_late"],0)
            else:self.assertGreater(h["reply_late"],0)
if __name__=="__main__":unittest.main()
