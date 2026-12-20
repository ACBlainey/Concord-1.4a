import unittest
from test_seasonal_ecology import config
from model import World,simulate

class PlanningTests(unittest.TestCase):
    def test_breeding_calendar(self):
        w=World(config("moderate",seasonal_breeding=True),1)
        for tick in range(1,161):
            w.tick=tick
            self.assertEqual(w._birth_permitted(),(tick-1)%80<20)
    def test_anticipation_calendar(self):
        w=World(config("moderate",preservation="preserved",anticipatory_preservation=True),1)
        for tick in range(1,161):
            w.tick=tick
            self.assertEqual(w._anticipating_winter(),20<=(tick-1)%80<40)
    def test_draw_protects_but_not_starves(self):
        w=World(config("moderate",preservation="preserved",anticipatory_preservation=True),1)
        a=next(iter(w.agents.values()));w.tick=21;a.energy=5;a.food_lots=[[4,20,24,48]]
        w._preservation_draw(a);self.assertEqual(a.food_draw,0)
        a.energy=2;w._preservation_draw(a);self.assertEqual(a.food_draw,1)
        w.tick=41;a.energy=5;w._preservation_draw(a);self.assertEqual(a.food_draw,3)
    def test_late_deposit(self):
        w=World(config("moderate",preservation="preserved",anticipatory_preservation=True),1)
        a=next(iter(w.agents.values()));a.energy=11;w.tick=20
        w._preservation_deposit(a,2,25);self.assertEqual(len(a.food_lots),0)
        w.tick=21;w._preservation_deposit(a,2,26)
        self.assertEqual(a.food_lots,[[2,21,26,50]]);self.assertEqual(a.energy,8)
    def test_no_births_outside_window(self):
        r=simulate(config("moderate",seasonal_breeding=True),1,160,1,verify=True)
        h=r["history"]
        for i in range(1,len(h)):
            if (i-1)%80>=20:self.assertEqual(h[i]["births"],h[i-1]["births"])
        self.assertGreater(h[-1]["breeding_eligible"],0)
    def test_invalid_policies(self):
        for d in (dict(seasonal_breeding=True),dict(anticipatory_preservation=True,preservation="preserved")):
            with self.assertRaises(ValueError):config("none",**d)
        with self.assertRaises(ValueError):config("moderate",anticipatory_preservation=True)
    def test_combined_conservation(self):
        for climate in ("moderate","severe"):
            for breeding in (False,True):
                for plan in (False,True):
                    simulate(config(climate,preservation="preserved",infrastructure="shared",mobilisation="joint",seasonal_breeding=breeding,anticipatory_preservation=plan),3,80,1,verify=True)
