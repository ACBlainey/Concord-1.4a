import unittest
from model import World,simulate
from test_ordinary import cfg
from test_seasonal_ecology import config
class SeasonalOrdinary(unittest.TestCase):
    def test_calendar(self):
        w=World(cfg(seasonal_ordinary_preservation=True),1);a=next(iter(w.agents.values()))
        for tick in range(1,161):
            a.food_lots=[];a.energy=30;w.tick=tick;before=w.ordinary_deposits
            w._ordinary_deposit(a,4)
            self.assertEqual(w.ordinary_deposits-before,int(20<=(tick-1)%80<40))
        self.assertEqual(w.ordinary_policy_blocked,120)
    def test_existing_inventory_draw_outside_window(self):
        w=World(cfg(seasonal_ordinary_preservation=True),1);a=next(iter(w.agents.values()))
        w.tick=40;a.energy=30;w._ordinary_deposit(a,4)
        w.tick=41;a.energy=6;w._preservation_draw(a)
        self.assertEqual(w.ordinary_consumed,2)
    def test_opportunity_unaffected(self):
        w=World(cfg(seasonal_ordinary_preservation=True),1);a=next(iter(w.agents.values()))
        w.tick=1;a.energy=30;a.opportunity_target=0
        w._preservation_deposit(a,4,8)
        self.assertEqual(w.facility_processed,2);self.assertEqual(w.ordinary_policy_blocked,0)
    def test_invalid(self):
        for kwargs in (dict(seasonal_ordinary_preservation=True),dict(seasonal_ordinary_preservation=1)):
            with self.assertRaises(ValueError):config("moderate",**kwargs)
    def test_conservation(self):
        for climate in ("moderate","severe"):
            for breeding in (False,True):
                c=config(climate,preservation="preserved",infrastructure="shared",ordinary_preservation=True,seasonal_ordinary_preservation=True,seasonal_breeding=breeding,preservation_extension=64)
                h=simulate(c,2,160,1,verify=True)["history"]
                for i in range(1,len(h)):
                    if not 20<=(i-1)%80<40:self.assertEqual(h[i]["ordinary_deposited"],h[i-1]["ordinary_deposited"])
                self.assertGreater(h[-1]["ordinary_policy_blocked"],0)
