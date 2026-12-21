import unittest
from model import Config,World,simulate
from test_seasonal_ecology import config

class VariableWinterTests(unittest.TestCase):
    def test_balanced_weather_and_input(self):
        for seed in (1,2,3):
            w=World(config("moderate",variable_winter=True),seed)
            weather=[];rates=[]
            for t in range(1,401):
                w.tick=t;w._opportunity_tick();rates.append(w.current_regrowth())
                if t%80==0:weather.append(w.winter_weather())
            self.assertEqual(weather[0],"regular")
            self.assertEqual(sorted(weather[1:]),["harsh","harsh","mild","mild"])
            self.assertAlmostEqual(sum(rates)/400,.08)
            self.assertEqual(w.opportunity_input,2000)
    def test_first_year_regression(self):
        a=simulate(config("moderate"),1,80,1,verify=True)["history"]
        b=simulate(config("moderate",variable_winter=True),1,80,1,verify=True)["history"]
        self.assertEqual(a,b)
    def test_consistent_exogenous_schedule(self):
        a=World(config("moderate",variable_winter=True),2)
        b=World(config("moderate",variable_winter=True,strategy="sharing"),2)
        for tick in range(1,401):
            a.tick=b.tick=tick
            self.assertEqual(a.winter_weather(),b.winter_weather())
            a._opportunity_tick();b._opportunity_tick()
        self.assertEqual(a.pulse_records,b.pulse_records)
    def test_invalid(self):
        with self.assertRaises(ValueError):config("severe",variable_winter=True)
