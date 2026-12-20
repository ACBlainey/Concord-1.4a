import unittest
from model import Config,simulate
from observe import ObservedWorld
from compare import config,f_signature,p_signature

class CooperationFactorialTests(unittest.TestCase):
    def test_personal_opportunity_allowed_and_no_remote_routes(self):
        r=simulate(config("fine","none",False,"A"),1,100,verify=True,world_class=ObservedWorld)
        h=r["history"][-1]
        for k in ("messages_sent","messages_received","region_reports_received","opportunity_reports_received","opportunity_reports_used","remote_plans_started","opportunity_remote_actions","remote_choices"):
            self.assertEqual(h[k],0,k)
        self.assertGreater(h["opportunity_input"],0)
        self.assertFalse(r["alerts"])
        self.assertFalse(r["joint_events"])
    def test_personal_mobilisation_and_sham_opportunity_disallowed(self):
        for kwargs in (dict(information_mode="personal",mobilisation="joint",opportunity_policy="shared"),dict(information_mode="sham"),dict(information_mode="personal",calibration="pooled",regional_learning=True,report_kind="region")):
            with self.assertRaises(ValueError):Config(opportunity_ecology="concentrated",**kwargs)
    def test_observer_is_passive(self):
        c=config("fine","expiry",False,"D")
        a=simulate(c,2,100,verify=True)
        b=simulate(c,2,100,verify=True,world_class=ObservedWorld)
        life=b.pop("lifetimes")
        self.assertEqual(a,b)
        h=a["history"][-1]
        self.assertEqual(len(life),c.initial_population+h["births"])
        self.assertEqual(sum(x["cause"]=="censored" for x in life),h["population"])
        self.assertEqual(sum(x["cause"]=="starvation" for x in life),h["starvation_deaths"])
    def test_matched_birth_founder_and_pulse_signatures(self):
        a=simulate(config("broad","expiry",True,"A"),3,80,verify=True,world_class=ObservedWorld)
        b=simulate(config("broad","none",True,"D"),3,80,verify=True,world_class=ObservedWorld)
        self.assertEqual(f_signature(a["founders"]),f_signature(b["founders"]))
        self.assertEqual(p_signature(a),p_signature(b))
        self.assertEqual(a["history"][-1]["transfer_count"],0)

if __name__=="__main__":unittest.main()
