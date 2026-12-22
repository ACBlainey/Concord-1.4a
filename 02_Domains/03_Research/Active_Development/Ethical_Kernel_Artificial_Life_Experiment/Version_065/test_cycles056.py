import unittest
from dataclasses import replace
from cycles056 import *
from compare056 import cadence_config
from model import simulate
from publication056 import PublicationWorld
class CyclesTests(unittest.TestCase):
    def test_design(self):
        self.assertEqual(len(CLASSES),12)
        self.assertEqual(set(zip(PUB.values(),POLL.values(),PHASE.values())),set(COMBOS))
        for p in CONTROLS:self.assertIs(CLASSES[p],OLD[p])
        for p,cls in CLASSES.items():
            self.assertEqual(cls.poll_period,POLL[p])
            self.assertEqual(getattr(cls,"poll_phase",0),PHASE[p])
            self.assertEqual(cls.retirement,10)
    def test_exact_phase_and_publication_slots(self):
        for p,cls in CLASSES.items():
            w=cls(replace(cadence_config("fine",0,100,65),message_period=PUB[p]),1101)
            a=next(iter(w.agents.values()))
            for tick in range(1,31):
                w.tick=tick
                count=w.board_counts["query_attempts"]
                w._receive(a)
                self.assertEqual(w.board_counts["query_attempts"]-count,int((tick+a.id-PHASE[p])%POLL[p]==0))
                slots=w.gate["slots"]
                w._send(a,[])
                self.assertEqual(w.gate["slots"]-slots,int((tick+a.id)%PUB[p]==0))
                w.pending.clear()
    def test_original_parity(self):
        cfg=cadence_config("fine",4,100,65)
        for p in CONTROLS:
            old=CLASSES[p]
            class Equivalent(PublicationWorld):
                retirement=10
                poll_period=POLL[p]
            a=simulate(cfg,1101,100,verify=True,world_class=old)
            b=simulate(cfg,1101,100,verify=True,world_class=Equivalent)
            for k in ("history","founders","opportunities","lifetimes","facilities"):
                self.assertEqual(a[k],b[k],(p,k))
    def test_matched_trial(self):
        hs=[simulate(replace(cadence_config("broad",4,100,65),message_period=PUB[p]),1101,100,verify=True,world_class=CLASSES[p])["history"] for p in (label(3,10),label(10,3),label(3,3,1))]
        for h in hs:
            self.assertEqual([x["renewal_attempts"] for x in h],[x["renewal_attempts"] for x in hs[0]])
            self.assertEqual(h[-1]["message_energy"],0)
            self.assertGreater(h[-1]["query_replies"],0)
if __name__=="__main__":unittest.main()
