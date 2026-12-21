import unittest
from dataclasses import asdict
from compare import cadence_config,dose_config,FREQS,PERIODS,AID_CAPS,f_signature,p_signature
from model import simulate
from observe import ObservedWorld
class CadenceTests(unittest.TestCase):
    def test_exact_endpoints(self):
        for scale in ("fine","broad"):
            for aid in AID_CAPS:
                for e in (55,65,75,100):
                    self.assertEqual(cadence_config(scale,aid,0,e),dose_config(scale,"personal",aid,e))
                    self.assertEqual(cadence_config(scale,aid,100,e),dose_config(scale,"truthful",aid,e))
    def test_only_period_varies(self):
        for aid in AID_CAPS:
            base=asdict(cadence_config("fine",aid,100,65))
            for f in FREQS[1:]:
                self.assertEqual(asdict(cadence_config("fine",aid,f,65)),dict(base,message_period=PERIODS[f]))
    def test_renewal_opportunities_and_cost(self):
        rs=[simulate(cadence_config("fine",0,f,65),501,60,verify=True,world_class=ObservedWorld) for f in FREQS]
        for f,r in zip(FREQS,rs):
            self.assertEqual(f_signature(r["founders"]),f_signature(rs[0]["founders"]))
            self.assertEqual(p_signature(r),p_signature(rs[0]))
            self.assertEqual([h["renewal_attempts"] for h in r["history"]],[h["renewal_attempts"] for h in rs[0]["history"]])
            h=r["history"][-1];self.assertEqual(h["message_energy"],0);self.assertEqual(h["transfer_count"],0)
            self.assertLessEqual(h["messages_received"]+h["messages_dropped"],h["messages_sent"])
            if f==0:self.assertEqual(h["messages_sent"],0)
            else:self.assertGreater(h["messages_sent"],0)
if __name__=="__main__":unittest.main()
