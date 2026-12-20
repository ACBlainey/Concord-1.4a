import unittest
from model import Config,World,simulate
from test_seasonal_ecology import config
class LongevityTests(unittest.TestCase):
    def test_expiry_and_cost(self):
        for infrastructure in ("legacy","shared","private"):
            for extension in (24,64):
                for surcharge in (0,1):
                    w=World(config("moderate",preservation="preserved",infrastructure=infrastructure,preservation_extension=extension,preservation_surcharge=surcharge),1)
                    a=next(iter(w.agents.values()));a.energy=20;a.opportunity_target=0;w.tick=2
                    w._preservation_deposit(a,4,7)
                    self.assertEqual(a.food_lots,[[2,2,7,7+extension]])
                    self.assertEqual(a.energy,20-2-(1 if infrastructure=="legacy" else 2)-surcharge)
                    self.assertEqual(w.preservation_cost,(1 if infrastructure=="legacy" else 2)+surcharge)
                    w.tick=7+extension-1;a.energy=5;w._preservation_draw(a);self.assertEqual(a.food_draw,2)
    def test_expired_at_boundary(self):
        w=World(config("moderate",preservation="preserved",preservation_extension=64),1)
        a=next(iter(w.agents.values()));w.tick=2;a.energy=20;w._preservation_deposit(a,4,7)
        w.tick=71;a.energy=5;w._preservation_draw(a)
        self.assertEqual(a.food_draw,0);self.assertEqual(w.preservation_expired,2)
    def test_cost_and_capacity(self):
        w=World(config("moderate",preservation="preserved",infrastructure="shared",preservation_extension=64,preservation_surcharge=1),1)
        a=next(iter(w.agents.values()));w.tick=2;a.energy=15;a.opportunity_target=0
        w._preservation_deposit(a,4,7);self.assertFalse(a.food_lots)
        a.energy=40
        for _ in range(7):a.energy=40;w._preservation_deposit(a,4,7)
        self.assertEqual(sum(x[0] for x in a.food_lots),12);self.assertEqual(w.preservation_cost,10)
    def test_conservation(self):
        for ext,cost in ((24,0),(64,0),(64,1)):
            for breeding in (False,True):
                simulate(config("severe",preservation="preserved",infrastructure="shared",mobilisation="joint",seasonal_breeding=breeding,preservation_extension=ext,preservation_surcharge=cost),3,160,1,verify=True)
    def test_invalid(self):
        with self.assertRaises(ValueError):config("moderate",preservation_extension=64)
        with self.assertRaises(ValueError):config("moderate",preservation="preserved",preservation_surcharge=-1)
