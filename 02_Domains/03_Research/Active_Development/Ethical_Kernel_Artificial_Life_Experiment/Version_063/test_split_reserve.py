import unittest
from model import Config, World, simulate
from test_ordinary import cfg

def configuration(**kw):
    d=dict(reserve_target_allocation=True,reserve_aware_breeding=True,expansion_reserve="requested",split_reserve_accounting=True)
    d.update(kw)
    return cfg(**d)

class SplitReserveTests(unittest.TestCase):
    def world(self, **kw):
        return World(configuration(**kw),1)

    def test_fixed_late_capacity_conflict(self):
        w=self.world()
        w.tick=21
        for a in w.agents.values():a.food_lots=[[12,1,7,200,"ordinary"]]
        self.assertFalse(w._reserve_birth_permitted())
        self.assertEqual((w.continuity_shortfalls,w.development_only_shortfalls,w.physical_capacity_conflicts),(0,1,1))
        self.assertTrue(w.expansion_pending)
        self.assertEqual(w._target_net_deposit(2),2) # logical deficit; actual inventory still cannot exceed capacity

    def test_strict_qualifying_lot_and_distinct_shortfall(self):
        w=self.world()
        w.tick=21
        for a in w.agents.values():a.food_lots=[[12,1,7,27,"ordinary"]]
        self.assertFalse(w._reserve_birth_permitted())
        self.assertEqual(w.reserve_birth_stock_sum,0)
        self.assertEqual((w.continuity_shortfalls,w.development_only_shortfalls),(1,0))

    def test_adaptive_target_matches_planner(self):
        w=self.world(experiential_forecast=True)
        w.tick=101;w.forecast_observations=1;w.forecast_gap=7
        for a in w.agents.values():a.food_lots=[[7,1,7,300,"ordinary"]]
        self.assertEqual(w._target_net_deposit(2),0)
        self.assertFalse(w._reserve_birth_permitted())
        self.assertEqual(w._target_net_deposit(2),2)
        self.assertEqual(w.target_requirement_sum,2*len(w.agents)*7+7)
        self.assertEqual(w.development_only_shortfalls,1)
        self.assertEqual(w.physical_capacity_conflicts,0)

    def test_risk_raised_requirement(self):
        w=self.world(experiential_forecast=True,risk_sensitive_forecast=True)
        w.tick=181;w.forecast_observations=2;w.forecast_gap=6;w.risk_previous_gap=10
        for a in w.agents.values():a.food_lots=[[10,1,7,300,"ordinary"]]
        self.assertFalse(w._reserve_birth_permitted())
        self.assertEqual(w.development_required_sum,10)
        self.assertEqual(w._target_net_deposit(2),2)
        self.assertEqual(w.target_requirement_sum,(len(w.agents)+1)*10)

    def test_request_regime_boundaries(self):
        for tick in (20,80):
            w=self.world();w.tick=tick
            self.assertFalse(w._reserve_birth_permitted())
            # no live agents can issue a new request in this boundary step
            w.agents.clear();w.step()
            self.assertEqual((w.expansion_pending,w.expansion_lapsed),(False,1))
        w=self.world();w.tick=30
        self.assertFalse(w._reserve_birth_permitted())
        w.agents.clear();w.step()
        self.assertTrue(w.expansion_pending)

    def test_seasonal_negative_control(self):
        for experiential,risk in ((False,False),(True,False),(True,True)):
            d=dict(seasonal_breeding=True,experiential_forecast=experiential,risk_sensitive_forecast=risk)
            a=simulate(configuration(**d),2,180,1,verify=True)["history"]
            b=simulate(configuration(split_reserve_accounting=False,**d),2,180,1,verify=True)["history"]
            new={"continuity_shortfalls","development_only_shortfalls","physical_capacity_conflicts","continuity_required_sum","development_required_sum","development_surplus_sum"}
            self.assertEqual([{k:v for k,v in t.items() if k not in new} for t in a],[{k:v for k,v in t.items() if k not in new} for t in b])
