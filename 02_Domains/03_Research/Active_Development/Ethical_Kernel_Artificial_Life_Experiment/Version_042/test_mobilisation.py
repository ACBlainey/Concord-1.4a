import unittest
from model import Config, World, simulate
class MobilisationTests(unittest.TestCase):
    def world(self,mode):
        return World(Config(width=12,height=12,initial_population=0,information_mode="truthful",opportunity_ecology="concentrated",opportunity_policy="shared",mobilisation=mode,message_range=8),1)
    def setup_world(self,mode):
        w=self.world(mode);w.tick=1;w._opportunity_tick();r=w.opportunities[0];r.update(x=5,y=5)
        w.food=[0]*144
        a=w._add(5,4,20);b=w._add(7,5,20);c=w._add(9,5,7)
        return w,a,b,c
    def test_delivery_and_consent(self):
        for mode in ("alert","joint"):
            w,a,b,c=self.setup_world(mode);w._mobilisation_tick()
            self.assertEqual(w.alert_sent,2);self.assertEqual(w.alert_received,0);self.assertFalse(b.opportunity_memory)
            w.tick=2;w._mobilisation_tick()
            self.assertEqual(w.alert_received,2);self.assertEqual(w.alert_accepted,1);self.assertEqual(w.alert_rejected,1);self.assertIn(0,b.opportunity_memory);self.assertNotIn(0,c.opportunity_memory)
            self.assertEqual(w.joint_formed,int(mode=="joint"))
            if mode=="joint":
                g=w.groups[0];self.assertEqual(set(g["slots"]),{a.id,b.id});self.assertEqual(len(set(g["slots"].values())),2)
                w._leave_joint(b.id,"test");self.assertFalse(w.groups);self.assertFalse(w.mobilised)
    def test_no_relay_or_duplicate(self):
        w,*_=self.setup_world("alert");w._mobilisation_tick();w._mobilisation_tick();self.assertEqual(w.alert_sent,2)
    def test_expiry_and_overlap(self):
        w=World(Config(width=12,height=12,initial_population=0,information_mode="truthful",opportunity_ecology="concentrated",opportunity_policy="shared",opportunity_lifetime=12),1)
        for t in range(1,14):w.tick=t;w._opportunity_tick()
        self.assertEqual(w.opportunity_input,80);self.assertEqual(w.opportunity_expired,40);self.assertEqual(len(w.opportunities),1)
    def test_regression_and_conservation(self):
        for mode in ("none","alert","joint"):
            r=simulate(Config(width=12,height=12,initial_population=20,information_mode="truthful",opportunity_ecology="concentrated",opportunity_policy="shared",mobilisation=mode,opportunity_lifetime=12),3,80,1,verify=True)
            h=r["history"][-1];self.assertEqual(h["opportunity_input"],400);self.assertLessEqual(h["joint_harvest"],h["opportunity_recovered"])
if __name__=="__main__":unittest.main()
