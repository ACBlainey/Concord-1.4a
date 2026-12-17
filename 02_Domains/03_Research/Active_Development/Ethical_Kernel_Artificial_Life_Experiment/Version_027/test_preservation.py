import unittest
from model import Config,World,simulate
class PreservationTests(unittest.TestCase):
    def world(self,mode):
        w=World(Config(width=12,height=12,initial_population=0,information_mode="truthful",opportunity_ecology="concentrated",opportunity_policy="shared",preservation=mode),1)
        w.tick=2;a=w._add(5,5,20);return w,a
    def test_expiry_and_cost(self):
        for mode in ("raw","preserved"):
            w,a=self.world(mode);w._preservation_deposit(a,4,7)
            self.assertEqual(a.energy,17);self.assertEqual(w.preservation_cost,1);self.assertEqual(a.food_lots,[[2,2,7,7+(24 if mode=="preserved" else 0)]])
            w.tick=7;a.energy=4;w._preservation_draw(a)
            self.assertEqual(a.energy,4 if mode=="raw" else 6);self.assertEqual(w.preservation_aged_consumed,0 if mode=="raw" else 2)
    def test_no_unusable_deposit(self):
        w,a=self.world("raw");w._preservation_deposit(a,4,3);self.assertEqual(a.energy,20);self.assertFalse(a.food_lots)
    def test_capacity_and_affordability(self):
        w,a=self.world("preserved")
        a.energy=40
        for _ in range(7):w._preservation_deposit(a,4,7)
        self.assertEqual(sum(r[0] for r in a.food_lots),12);self.assertEqual(w.preservation_cost,6)
        a.energy=13;a.food_lots.clear();w._preservation_deposit(a,4,7);self.assertFalse(a.food_lots)
    def test_combined_intake_cap(self):
        w,a=self.world("preserved");w.opportunities[0]=dict(stock=40,x=5,y=5,expiry=7,pulse=0)
        w.pulse_records.append(dict(recovered=0,harvesters=set()))
        a.energy=4;a.food_lots=[[3,1,7,31]];w._preservation_draw(a);a.opportunity_target=0
        self.assertEqual(a.food_draw,3);self.assertEqual(w._opportunity_harvest(a),1)
    def test_death_loss(self):
        w,a=self.world("preserved");w._preservation_deposit(a,4,7);w._die(a,False);self.assertEqual(w.preservation_lost,2)
    def test_simulation_conservation(self):
        for mode in ("none","raw","preserved"):
            r=simulate(Config(width=12,height=12,initial_population=20,information_mode="truthful",opportunity_ecology="concentrated",opportunity_policy="shared",mobilisation="joint",preservation=mode),3,200,1,verify=True)
            self.assertEqual(r["history"][-1]["opportunity_input"],1000)
if __name__=="__main__":unittest.main()
