import unittest
from model import World,simulate,Config
from test_ordinary import cfg
class ReserveTargetTests(unittest.TestCase):
    def test_early_target_and_live_stock(self):
        w=World(cfg(reserve_target_allocation=True),1);w.tick=10
        for a in w.agents.values():a.food_lots=[[6,1,7,71,"ordinary"]]
        a=next(iter(w.agents.values()))
        self.assertEqual(w._target_net_deposit(2),0)
        a.food_lots[0][0]-=1
        self.assertEqual(w._target_net_deposit(2),1)
        self.assertEqual((w.target_allocation_limited,w.target_allocation_units),(2,3))
        w.tick=21;self.assertEqual(w._target_net_deposit(2),2)
    def test_expiry_excluded(self):
        w=World(cfg(reserve_target_allocation=True),1);w.tick=10
        for a in w.agents.values():a.food_lots=[[12,1,7,13,"ordinary"]]
        self.assertEqual(w._target_net_deposit(2),2)
        self.assertEqual(w.target_stock_sum,0)
    def test_rotation_at_target(self):
        w=World(cfg(reserve_target_allocation=True,reserve_rotation="expiry"),1);w.tick=81
        for a in w.agents.values():a.food_lots=[[6,25,31,95,"ordinary"]]
        a=next(iter(w.agents.values()));a.food_lots=[[6,18,24,88,"ordinary"]];a.energy=20
        w._ordinary_deposit(a,4)
        self.assertEqual((w.rotation_units,w.ordinary_deposited,a.energy),(2,2,19))
        self.assertEqual(sum(r[0] for r in a.food_lots),6)
    def test_disabled(self):
        w=World(cfg(),1);self.assertEqual(w._target_net_deposit(2),2);self.assertEqual(w.target_allocation_checks,0)
    def test_combined_conservation(self):
        for breeding in (False,True):
            h=simulate(cfg(reserve_target_allocation=True,reserve_aware_breeding=breeding,reserve_rotation="expiry",seasonal_breeding=True),2,160,1,verify=True)["history"][-1]
            self.assertGreater(h["target_allocation_checks"],0)
            self.assertLessEqual(h["target_allocation_units"],2*h["target_allocation_checks"])
    def test_invalid(self):
        with self.assertRaises(ValueError):Config(reserve_target_allocation=True)
