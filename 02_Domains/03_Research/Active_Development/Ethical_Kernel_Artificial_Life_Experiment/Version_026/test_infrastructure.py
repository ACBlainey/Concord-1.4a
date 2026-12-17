import unittest
from model import Config,World,simulate
class InfrastructureTests(unittest.TestCase):
    def world(self,mode):
        w=World(Config(width=12,height=12,initial_population=0,information_mode="truthful",opportunity_ecology="concentrated",opportunity_policy="shared",preservation="preserved",infrastructure=mode),1)
        w.tick=2;a=w._add(5,5,20);b=w._add(6,5,20);a.opportunity_target=b.opportunity_target=0;return w,a,b
    def test_individual_reuse(self):
        w,a,b=self.world("private")
        w._preservation_deposit(a,4,7);w._preservation_deposit(a,4,7)
        self.assertEqual(w.facility_setup,1);self.assertEqual(w.facility_reuse,1);self.assertEqual(w.preservation_cost,2);self.assertEqual(a.energy,14)
        w._preservation_deposit(b,4,7);self.assertEqual(w.facility_setup,2);self.assertEqual(w.preservation_cost,4)
    def test_shared_cost_and_transfer(self):
        w,a,b=self.world("shared");w._preservation_deposit(a,4,7);w._preservation_deposit(b,4,7)
        self.assertEqual((a.energy,b.energy),(17,17));self.assertEqual(w.facility_setup,1);self.assertEqual(w.preservation_cost,2);self.assertEqual(w.facility_reimbursed,1)
        w._preservation_deposit(b,4,7);self.assertEqual(b.energy,15);self.assertEqual(w.facility_reimbursed,1)
    def test_capacity_and_expiry(self):
        w,a,b=self.world("shared");a.energy=b.energy=40
        for x in (a,b,a,b):w._preservation_deposit(x,4,7)
        self.assertEqual(w.facility_capacity_closed,1);self.assertFalse(w.active_facilities);self.assertEqual(w.facilities[0]["used"],8)
        w._preservation_deposit(a,4,7);self.assertEqual(w.facility_setup,2)
        w.tick=7;w._facility_tick();self.assertFalse(w.active_facilities);self.assertEqual(w.facility_expiry_closed,1)
    def test_owner_death_no_fee(self):
        w,a,b=self.world("shared");w._preservation_deposit(a,4,7);w._die(a,False);w._preservation_deposit(b,4,7)
        self.assertEqual(b.energy,18);self.assertEqual(w.facility_setup,1);self.assertEqual(w.facility_reimbursed,0)
    def test_refusal(self):
        w,a,b=self.world("shared");a.energy=14;w._preservation_deposit(a,4,7)
        self.assertEqual(w.facility_setup,0);self.assertEqual(a.energy,14)
    def test_conservation(self):
        for mode in ("legacy","private","shared"):
            r=simulate(Config(width=12,height=12,initial_population=20,information_mode="truthful",opportunity_ecology="concentrated",opportunity_policy="shared",mobilisation="joint",preservation="preserved",infrastructure=mode),3,200,1,verify=True)
            self.assertEqual(r["history"][-1]["opportunity_input"],1000)
if __name__=="__main__":unittest.main()
