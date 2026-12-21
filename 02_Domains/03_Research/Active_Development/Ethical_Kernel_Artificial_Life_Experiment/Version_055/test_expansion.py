import unittest
from model import World,simulate,Config
from test_ordinary import cfg
def config(mode):
    return cfg(reserve_target_allocation=True,reserve_aware_breeding=True,expansion_reserve=mode,reserve_rotation="expiry",seasonal_breeding=True)
class ExpansionTests(unittest.TestCase):
    def setup_world(self,mode):
        w=World(config(mode),1);w.tick=10
        for a in w.agents.values():a.food_lots=[[6,1,7,71,"ordinary"]]
        return w
    def test_fixed_one_slot(self):
        w=self.setup_world("fixed")
        self.assertEqual(w._target_net_deposit(2),2)
        a=next(iter(w.agents.values()));a.food_lots[0][0]+=6
        self.assertEqual(w._target_net_deposit(2),0)
        self.assertTrue(w._reserve_birth_permitted())
        self.assertEqual(w.expansion_extra_net_units,2)
    def test_requested_only_after_block(self):
        w=self.setup_world("requested")
        self.assertEqual(w._target_net_deposit(2),0)
        self.assertFalse(w._reserve_birth_permitted())
        self.assertFalse(w._reserve_birth_permitted())
        self.assertEqual(w.expansion_requests,1)
        self.assertEqual(w._target_net_deposit(2),2)
        self.assertEqual(w.expansion_extra_net_units,2)
    def test_end_of_window(self):
        w=World(config("requested"),1);w.tick=20
        self.assertFalse(w._reserve_birth_permitted())
        w.step()
        self.assertEqual((w.expansion_pending,w.expansion_lapsed),(False,1))
    def test_conservation(self):
        for mode in ("fixed","requested"):
            h=simulate(config(mode),2,160,1,verify=True)["history"][-1]
            self.assertEqual(h["expansion_requests"],h["expansion_fulfilled"]+h["expansion_lapsed"]+h["expansion_pending"])
    def test_invalid(self):
        with self.assertRaises(ValueError):Config(expansion_reserve="fixed")
