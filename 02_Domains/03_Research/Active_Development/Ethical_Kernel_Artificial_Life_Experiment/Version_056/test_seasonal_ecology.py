import unittest
from model import Config,World,simulate
def config(mode,**kw):
    d=dict(width=12,height=12,patch_width=6,patch_height=6,landscape="fixed",initial_population=20,regrowth=.08,information_mode="truthful",opportunity_ecology="concentrated",opportunity_policy="shared")
    if mode!="none":d.update(seasonal_ecology=mode,season_length=40,season_high=.12 if mode=="moderate" else .16,season_low=.04 if mode=="moderate" else 0)
    d.update(kw);return Config(**d)
class SeasonalEcologyTests(unittest.TestCase):
    def test_equal_year_budget_and_centres(self):
        sets=[]
        for mode,high in (("none",40),("moderate",60),("severe",80)):
            w=World(config(mode),3)
            for t in range(1,81):w.tick=t;w._opportunity_tick()
            self.assertEqual(w.opportunity_input,400);self.assertEqual([r["input"] for r in w.pulse_records],[high]*5+[80-high]*5)
            sets.append([(r["tick"],r["x"],r["y"]) for r in w.pulse_records])
        self.assertEqual(sets[0],sets[1]);self.assertEqual(sets[1],sets[2])
    def test_exact_nominal_renewal(self):
        for mode in ("none","moderate","severe"):
            w=World(config(mode),3);rates=[]
            for t in range(1,81):w.tick=t;rates.append(w.current_regrowth())
            self.assertAlmostEqual(sum(rates)/80,.08)
    def test_zero_winter(self):
        r=simulate(config("severe"),1,80,1,verify=True);h=r["history"]
        for k in ("opportunity_input","renewal_attempts","energy_regrown"):self.assertEqual(h[40][k],h[80][k])
        self.assertEqual(h[80]["opportunity_input"],400)
    def test_conservation_with_infrastructure(self):
        for mode in ("moderate","severe"):
            r=simulate(config(mode,preservation="preserved",infrastructure="shared",mobilisation="joint"),1,160,1,verify=True)
            self.assertEqual(r["history"][-1]["opportunity_input"],800)
    def test_invalid_mismatch(self):
        with self.assertRaises(ValueError):config("moderate",season_low=.01)
if __name__=="__main__":unittest.main()
