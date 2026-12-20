import unittest
from model import World,simulate
from test_ordinary import cfg
class ReserveBirthTests(unittest.TestCase):
    def test_exact_threshold_and_live_census(self):
        w=World(cfg(reserve_aware_breeding=True),1);w.tick=10
        for a in w.agents.values():a.food_lots=[[6,1,7,71,"ordinary"]]
        a=next(iter(w.agents.values()))
        self.assertFalse(w._reserve_birth_permitted())
        a.food_lots[0][0]=12
        self.assertTrue(w._reserve_birth_permitted())
        self.assertEqual(w.reserve_birth_blocked,1)
    def test_expiry_exclusion(self):
        w=World(cfg(reserve_aware_breeding=True),1);w.tick=10
        for a in w.agents.values():a.food_lots=[[12,1,7,13,"ordinary"]]
        self.assertFalse(w._reserve_birth_permitted());self.assertEqual(w.reserve_birth_stock_sum,0)
        for a in w.agents.values():a.food_lots[0][3]=14
        self.assertTrue(w._reserve_birth_permitted())
    def test_observe_without_enforcement(self):
        w=World(cfg(),1)
        self.assertTrue(w._reserve_birth_permitted())
        self.assertEqual((w.reserve_birth_shortfalls,w.reserve_birth_blocked),(1,0))
    def test_combined_conservation(self):
        for breeding in (False,True):
            h=simulate(cfg(reserve_aware_breeding=True,reserve_rotation="expiry",seasonal_breeding=breeding,birth_threshold=14,birth_probability=1),1,160,1,verify=True)["history"][-1]
            self.assertEqual(h["reserve_birth_attempts"],h["births"]+h["reserve_birth_blocked"])
            self.assertGreater(h["reserve_birth_blocked"],0)
    def test_invalid(self):
        from model import Config
        with self.assertRaises(ValueError):Config(reserve_aware_breeding=True)
