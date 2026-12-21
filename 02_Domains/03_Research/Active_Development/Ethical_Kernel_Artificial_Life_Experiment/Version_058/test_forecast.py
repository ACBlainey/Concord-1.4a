import unittest
from model import World,Config,simulate
from test_ordinary import cfg

class ForecastTests(unittest.TestCase):
    def make(self):
        return World(cfg(reserve_target_allocation=True,experiential_forecast=True),1)
    def test_complete_winter(self):
        w=self.make()
        for tick in range(41,81):
            w.tick=tick;w._observe_winter(19,10)
            self.assertEqual(w.forecast_observations,int(tick==80))
        self.assertEqual((w.forecast_harvest,w.forecast_exposure,w.forecast_gap),(760,400,4))
    def test_incomplete_winter(self):
        w=self.make()
        for tick in range(45,81):
            w.tick=tick;w._observe_winter(19,10)
        self.assertEqual(w.forecast_observations,0)
    def test_cap_floor_and_early(self):
        w=self.make()
        for a in w.agents.values():a.food_lots=[[6,1,7,200,"ordinary"]]
        w.tick=101
        self.assertEqual(w._target_net_deposit(2),2)
        w.forecast_observations=1;w.forecast_gap=4
        self.assertEqual(w._target_net_deposit(2),0)
        self.assertEqual(w.forecast_avoided_units,2)
        w.forecast_gap=20
        self.assertEqual(w._target_net_deposit(2),2)
        w.tick=81
        self.assertEqual(w._target_net_deposit(2),0)
    def test_no_future_leak(self):
        base=cfg(reserve_target_allocation=True)
        adaptive=cfg(reserve_target_allocation=True,experiential_forecast=True)
        a=simulate(base,2,80,1,verify=True)["history"]
        b=simulate(adaptive,2,80,1,verify=True)["history"]
        self.assertEqual([{k:v for k,v in t.items() if not k.startswith("forecast_")} for t in a],[{k:v for k,v in t.items() if not k.startswith("forecast_")} for t in b])
    def test_invalid(self):
        with self.assertRaises(ValueError):Config(experiential_forecast=True)
