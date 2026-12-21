import unittest
from conditional import ConditionalWorld,reason,remember
from compare import cadence_config,f_signature,p_signature
from model import simulate
from observe import ObservedWorld

class ConditionalTests(unittest.TestCase):
    def test_reason_and_stale_refresh(self):
        ledger={}
        self.assertEqual(reason(ledger,1,3,2,2,1,10),"new")
        remember(ledger,1,3,2,3)
        self.assertIsNone(reason(ledger,1,3.9,4,5,1,10))
        self.assertEqual(reason(ledger,1,4,4,4,1,10),"change")
        self.assertIsNone(reason(ledger,1,3,2,20,1,10))
        self.assertEqual(reason(ledger,1,3,4,13,1,10),"refresh")
        self.assertIsNone(reason(ledger,1,3,4,12,1,10))
    def test_bounded_ledger_and_deterministic_eviction(self):
        ledger={}
        for k in range(9):remember(ledger,k,3,1,2)
        self.assertEqual(len(ledger),8)
        self.assertNotIn(0,ledger)
        remember(ledger,1,6,3,4);remember(ledger,10,5,5,5)
        self.assertIn(1,ledger);self.assertNotIn(2,ledger)
    def test_matched_conditional_runs_and_accounting(self):
        for f in (100,500):
            cfg=cadence_config("fine",0,f,65)
            p=simulate(cfg,601,80,verify=True,world_class=ObservedWorld)
            c=simulate(cfg,601,80,verify=True,world_class=ConditionalWorld)
            self.assertEqual(p["config"],c["config"])
            self.assertEqual(f_signature(p["founders"]),f_signature(c["founders"]))
            self.assertEqual(p_signature(p),p_signature(c))
            self.assertEqual([h["renewal_attempts"] for h in p["history"]],[h["renewal_attempts"] for h in c["history"]])
            h=c["history"][-1];self.assertGreater(h["gate_no_change"],0)
            self.assertGreater(h["gate_admitted"],0)
            self.assertEqual(h["gate_attempted"],h["messages_sent"])
            self.assertEqual(h["message_energy"],0)
            self.assertEqual(h["transfer_count"],0)
            self.assertLessEqual(h["max_region_ledger"],8)
if __name__=="__main__":unittest.main()
