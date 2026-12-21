import unittest
from model import World,simulate
from test_seasonal_ecology import config
class CapacityTests(unittest.TestCase):
    def test_capacity(self):
        for cap in (12,24):
            w=World(config("moderate",preservation="preserved",preservation_capacity=cap),1)
            a=next(iter(w.agents.values()));w.tick=2
            for _ in range(13):
                a.energy=40;w._preservation_deposit(a,4,7)
            self.assertEqual(sum(x[0] for x in a.food_lots),cap)
            self.assertEqual(w.preservation_peak_inventory,cap)
            self.assertEqual(w.preservation_capacity_bound,13-cap//2)
            self.assertEqual(w.preservation_capacity_lost_units,26-cap)
    def test_constraints(self):
        w=World(config("moderate",preservation="preserved"),1)
        a=next(iter(w.agents.values()));w.tick=2;a.energy=13
        w._preservation_deposit(a,1,7);w._preservation_deposit(a,2,7)
        self.assertEqual(w.preservation_small_harvest,1)
        self.assertEqual(w.preservation_eligible,1)
        self.assertEqual(w.preservation_affordability_bound,1)
        self.assertEqual(w.preservation_affordability_lost_units,2)
        self.assertEqual(w.preservation_capacity_lost_units,0)
    def test_ties(self):
        w=World(config("moderate",preservation="preserved"),1)
        a=next(iter(w.agents.values()));a.food_lots=[[12,1,7,71]]
        self.assertEqual(w._deposit_limits(a,2,0,2),0)
        self.assertEqual((w.preservation_capacity_bound,w.preservation_affordability_bound),(1,1))
        self.assertEqual((w.preservation_capacity_lost_units,w.preservation_affordability_lost_units),(0,0))
    def test_conservation(self):
        for cap in (12,24):
            r=simulate(config("severe",preservation="preserved",infrastructure="shared",mobilisation="joint",seasonal_breeding=True,preservation_extension=64,preservation_capacity=cap),3,160,1,verify=True)
            h=r["history"][-1]
            self.assertEqual(h["preservation_opportunity_turns"],h["preservation_eligible"]+h["preservation_small_harvest"])
            self.assertLessEqual(h["preservation_opportunity_turns"],h["preservation_turns"])
    def test_invalid(self):
        with self.assertRaises(ValueError):config("moderate",preservation_capacity=24)
