import unittest
from model import World,simulate
from test_ordinary import cfg
class RotationTests(unittest.TestCase):
    def test_full_rotation(self):
        w=World(cfg(reserve_rotation="continuous"),1);a=next(iter(w.agents.values()))
        w.tick=20;a.energy=20;a.food_lots=[[12,1,7,71,"ordinary"]]
        w._ordinary_deposit(a,4)
        self.assertEqual(a.food_lots,[[10,1,7,71,"ordinary"],[2,20,26,90,"ordinary"]])
        self.assertEqual((a.energy,w.rotation_units,w.ordinary_consumed,w.ordinary_cost,w.rotation_only_cost),(19,2,2,1,1))
    def test_growth_precedes_rotation(self):
        w=World(cfg(reserve_rotation="continuous"),1);a=next(iter(w.agents.values()))
        w.tick=20;a.energy=20;a.food_lots=[[11,1,7,71]]
        w._ordinary_deposit(a,4)
        self.assertEqual(a.food_lots,[[10,1,7,71],[2,20,26,90,"ordinary"]])
        self.assertEqual((a.energy,w.rotation_units,w.preservation_consumed,w.ordinary_consumed,w.rotation_only_cost),(18,1,1,0,0))
    def test_selective_boundaries(self):
        w=World(cfg(reserve_rotation="expiry"),1);a=next(iter(w.agents.values()))
        w.tick=61;a.energy=20;a.food_lots=[[10,2,8,72,"ordinary"],[2,1,7,71,"ordinary"]]
        w._ordinary_deposit(a,4)
        self.assertEqual(w.rotation_units,2);self.assertEqual(w.rotation_remaining_life,20)
        self.assertEqual(a.food_lots,[[10,2,8,72,"ordinary"],[2,61,67,131,"ordinary"]])
        w._ordinary_deposit(a,4);self.assertEqual(w.rotation_units,2)
    def test_no_unaffordable_or_small(self):
        w=World(cfg(reserve_rotation="continuous"),1);a=next(iter(w.agents.values()))
        w.tick=20;a.energy=12;a.food_lots=[[12,1,7,71,"ordinary"]]
        w._ordinary_deposit(a,4);a.energy=30;w._ordinary_deposit(a,1)
        self.assertEqual(w.rotation_units,0);self.assertEqual(w.ordinary_cost,0)
    def test_conservation(self):
        for arm in ("continuous","expiry"):
            h=simulate(cfg(reserve_rotation=arm,seasonal_breeding=True),3,160,1,verify=True)["history"][-1]
            self.assertLessEqual(h["rotation_units"],h["ordinary_deposited"])
    def test_invalid(self):
        with self.assertRaises(ValueError):cfg(reserve_rotation="unknown")
