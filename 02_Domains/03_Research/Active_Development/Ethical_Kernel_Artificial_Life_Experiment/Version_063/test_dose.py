import unittest
from dataclasses import asdict
from compare import config,dose_config,arm_for,INFO,DOSES
from model import simulate
from observe import ObservedWorld
from analyse import shapes

class DoseTests(unittest.TestCase):
    def test_endpoints_exact_configs(self):
        for s in ("fine","broad"):
            for info in INFO:
                for e in (55,65,75,100):
                    for d in (0,4):
                        self.assertEqual(dose_config(s,info,d,e),config(s,"expiry",False,arm_for(info,d),e))
    def test_caps_only_change_limit(self):
        for info in INFO:
            full=asdict(dose_config("fine",info,4,65))
            for d in (1,2,3,6,8):
                self.assertEqual(asdict(dose_config("fine",info,d,65)),dict(full,share_amount=d))
    def test_transfer_cost_cap_and_exogenous_matching(self):
        rs=[simulate(dose_config("fine","personal",d,65),301,80,verify=True,world_class=ObservedWorld) for d in DOSES]
        for d,r in zip(DOSES,rs):
            h=r["history"][-1];n=h["transfer_count"];self.assertEqual(n,h["transfer_cost"])
            self.assertLessEqual(n,h["energy_transferred"]);self.assertLessEqual(h["energy_transferred"],d*n)
            self.assertEqual([h["renewal_attempts"] for h in r["history"]],[h["renewal_attempts"] for h in rs[0]["history"]])
        self.assertEqual(rs[0]["history"][-1]["energy_transferred"],0)
    def test_extended_dose_labels(self):
        r=shapes([.6,.8,.7,.65,.5],"survival")
        self.assertEqual(r["hormetic_candidates"],"2;4;6")
        self.assertEqual(r["best_doses"],"2")
    def test_shapes(self):
        self.assertEqual(shapes([.6,.7,.7,.7,.7],"survival",(0,1,2,3,4))["plateau_candidates"],"1;2;3")
        self.assertEqual(shapes([.6,.7,.8,.7,.65],"survival",(0,1,2,3,4))["hormetic_candidates"],"")
        self.assertEqual(shapes([.6,.7,.8,.7,.5],"survival",(0,1,2,3,4))["hormetic_candidates"],"1;2;3")
        self.assertEqual(shapes([.6,.7,.8,.7,.65],"survival",(0,1,2,3,4))["interior_peak_candidates"],"1;2;3")
if __name__=="__main__":unittest.main()
