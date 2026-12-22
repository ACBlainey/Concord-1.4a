import unittest
from model import World, Config, simulate
from test_split_reserve import configuration

def cfg(**kw):
    d=dict(feasible_expansion_requests=True);d.update(kw)
    return configuration(**d)

class FeasibilityTests(unittest.TestCase):
    def test_invalid_without_split(self):
        with self.assertRaises(ValueError): Config(feasible_expansion_requests=True)

    def test_infeasible_issuance_suppressed_not_birth_rule(self):
        a=World(cfg(),1);b=World(cfg(feasible_expansion_requests=False),1)
        for w in (a,b):
            w.tick=21
            self.assertFalse(w._reserve_birth_permitted())
            self.assertFalse(w._reserve_birth_permitted())
            self.assertEqual(w.physical_capacity_conflicts,2)
        self.assertTrue(b.expansion_pending)
        self.assertFalse(a.expansion_pending)
        self.assertEqual((b.infeasible_issuance_candidates,b.infeasible_requests_issued,b.infeasible_requests_suppressed),(1,1,0))
        self.assertEqual((a.infeasible_issuance_candidates,a.infeasible_requests_issued,a.infeasible_requests_suppressed),(2,0,2))

    def test_feasible_boundary_request(self):
        w=World(cfg(initial_population=1),1);w.tick=1
        self.assertFalse(w._reserve_birth_permitted())
        self.assertEqual(w.physical_capacity_conflicts,0) # (1+1)*6==1*12
        self.assertTrue(w.expansion_pending)
        self.assertEqual((w.infeasible_issuance_candidates,w.expansion_requests),(0,1))

    def test_feasible_late_adaptive(self):
        w=World(cfg(experiential_forecast=True),1);w.tick=101
        w.forecast_observations=1;w.forecast_gap=7
        self.assertFalse(w._reserve_birth_permitted())
        self.assertTrue(w.expansion_pending)
        self.assertEqual(w.infeasible_requests_suppressed,0)

    def test_existing_pending_not_cancelled_if_now_infeasible(self):
        w=World(cfg(initial_population=2,experiential_forecast=True),1)
        w.tick=101;w.forecast_observations=1;w.forecast_gap=8
        self.assertFalse(w._reserve_birth_permitted()) # (2+1)*8==2*12
        self.assertTrue(w.expansion_pending)
        w.agents.pop(next(iter(w.agents)))
        a=next(iter(w.agents.values()));a.food_lots=[[8,1,7,300,"ordinary"]]
        self.assertFalse(w._reserve_birth_permitted()) # 2*8>1*12
        self.assertTrue(w.expansion_pending)
        self.assertEqual(w.infeasible_requests_suppressed,0)
        self.assertEqual(w._target_net_deposit(2),2)
        self.assertEqual((w.infeasible_active_checks,w.infeasible_active_extra_units),(1,2))

    def test_seasonal_exact_behavior(self):
        for x,r in ((False,False),(True,False),(True,True)):
            d=dict(seasonal_breeding=True,experiential_forecast=x,risk_sensitive_forecast=r)
            a=simulate(cfg(**d),2,180,1,verify=True)["history"]
            b=simulate(cfg(feasible_expansion_requests=False,**d),2,180,1,verify=True)["history"]
            self.assertEqual(a,b)

    def test_fixed_unrestricted_population_equivalence(self):
        a=simulate(cfg(),2,180,1,verify=True)["history"]
        b=simulate(cfg(feasible_expansion_requests=False),2,180,1,verify=True)["history"]
        self.assertEqual([r["population"] for r in a],[r["population"] for r in b])
        self.assertEqual([r["preservation_cost"] for r in a],[r["preservation_cost"] for r in b])
