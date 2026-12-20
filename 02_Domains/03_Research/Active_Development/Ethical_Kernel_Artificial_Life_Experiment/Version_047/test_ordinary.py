import unittest
from model import World,simulate
from test_seasonal_ecology import config
def cfg(**kw):
    return config("severe",preservation="preserved",infrastructure="shared",preservation_extension=64,ordinary_preservation=True,**kw)
class OrdinaryTests(unittest.TestCase):
    def test_allocation_and_cost(self):
        w=World(cfg(),1);a=next(iter(w.agents.values()));w.tick=4;a.energy=15
        w._ordinary_deposit(a,4)
        self.assertEqual(a.food_lots,[[2,4,10,74,"ordinary"]])
        self.assertEqual((a.energy,w.ordinary_deposited,w.preservation_deposited,w.ordinary_cost,w.facility_processed),(12,2,2,1,0))
    def test_floor_small_and_capacity(self):
        w=World(cfg(),1);a=next(iter(w.agents.values()));w.tick=4;a.energy=13
        w._ordinary_deposit(a,4);self.assertEqual(w.ordinary_deposited,0)
        a.energy=40;w._ordinary_deposit(a,1);self.assertEqual(w.ordinary_deposited,0)
        a.food_lots=[[11,1,7,71]];w._ordinary_deposit(a,4)
        self.assertEqual(w.ordinary_deposited,1);self.assertEqual(sum(r[0] for r in a.food_lots),12)
    def test_draw_and_expiry(self):
        w=World(cfg(),1);a=next(iter(w.agents.values()));w.tick=4;a.energy=30;w._ordinary_deposit(a,4)
        w.tick=12;a.energy=7;w._preservation_draw(a)
        self.assertEqual((w.ordinary_consumed,w.preservation_aged_consumed),(1,1))
        w.tick=74;w._preservation_draw(a);self.assertEqual(w.ordinary_expired,1)
    def test_death(self):
        w=World(cfg(),1);a=next(iter(w.agents.values()));w.tick=4;a.energy=30;w._ordinary_deposit(a,4);w._die(a,False)
        self.assertEqual((w.ordinary_lost,w.preservation_lost),(2,2))
    def test_conservation(self):
        h=simulate(cfg(seasonal_breeding=True),1,160,1,verify=True)["history"][-1]
        self.assertGreater(h["ordinary_deposited"],0)
        self.assertEqual(h["ordinary_deposited"],sum(h[k] for k in ("ordinary_consumed","ordinary_expired","ordinary_lost","ordinary_stock")))
    def test_disabled(self):
        w=World(config("moderate",preservation="preserved",infrastructure="shared"),1);a=next(iter(w.agents.values()));a.energy=40;w._ordinary_deposit(a,4)
        self.assertFalse(a.food_lots)
