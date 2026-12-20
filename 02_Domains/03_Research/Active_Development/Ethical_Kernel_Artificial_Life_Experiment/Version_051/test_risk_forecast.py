import unittest
from model import World,Config,simulate
from test_ordinary import cfg

class RiskForecastTests(unittest.TestCase):
    def make(self):
        return World(cfg(reserve_target_allocation=True,experiential_forecast=True,risk_sensitive_forecast=True),1)
    def test_rolling_memory(self):
        w=self.make()
        for year,harvest in enumerate((16,20,19)):
            for tick in range(41+80*year,81+80*year):
                w.tick=tick;w._observe_winter(harvest,10)
            self.assertEqual(w.forecast_gap,(16,0,4)[year])
            self.assertEqual(w.risk_previous_gap,(0,16,0)[year])
    def test_raised_only_after_two_observations(self):
        w=self.make()
        for a in w.agents.values():a.food_lots=[[6,1,7,300,"ordinary"]]
        w.tick=181;w.forecast_observations=1;w.forecast_gap=0;w.risk_previous_gap=20
        self.assertEqual(w._target_net_deposit(2),0)
        w.forecast_observations=2
        self.assertEqual(w._target_net_deposit(2),2)
        self.assertEqual((w.risk_checks,w.risk_raised,w.risk_extra_units),(1,1,2))
        w.tick=161;self.assertEqual(w._target_net_deposit(2),0)
        self.assertEqual(w.risk_checks,1)
    def test_not_below_latest(self):
        w=self.make();w.tick=181;w.forecast_observations=2;w.forecast_gap=16;w.risk_previous_gap=0
        self.assertEqual(w._target_net_deposit(2),2)
        self.assertEqual(w.risk_raised,0)
    def test_no_effect_until_two_winters_complete(self):
        b=cfg(reserve_target_allocation=True,experiential_forecast=True)
        a=cfg(reserve_target_allocation=True,experiential_forecast=True,risk_sensitive_forecast=True)
        x=simulate(b,2,160,1,verify=True)["history"];y=simulate(a,2,160,1,verify=True)["history"]
        self.assertEqual([{k:v for k,v in t.items() if not k.startswith("risk_")} for t in x],[{k:v for k,v in t.items() if not k.startswith("risk_")} for t in y])
    def test_invalid(self):
        with self.assertRaises(ValueError):Config(risk_sensitive_forecast=True)
