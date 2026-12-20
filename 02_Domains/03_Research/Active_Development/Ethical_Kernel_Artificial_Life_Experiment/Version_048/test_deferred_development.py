import unittest
from model import World,Config,simulate
from test_feasible_expansion import cfg as feasible_cfg

def cfg(**kw):
    d=dict(deferred_development=True);d.update(kw)
    return feasible_cfg(**d)

class DeferredTests(unittest.TestCase):
    def test_requires_feasibility_filter(self):
        with self.assertRaises(ValueError): Config(deferred_development=True)
        with self.assertRaises(ValueError): cfg(feasible_expansion_requests=False)

    def test_coalescing_then_boundary_activation(self):
        w=World(cfg(),1);w.tick=21
        self.assertFalse(w._reserve_birth_permitted())
        self.assertFalse(w._reserve_birth_permitted())
        self.assertEqual((w.deferred_created,w.deferred_coalesced),(1,1))
        self.assertTrue(w.deferred_pending)
        self.assertFalse(w.expansion_pending)
        w.tick=22;w._review_deferred(False)
        self.assertTrue(w.deferred_pending)
        self.assertFalse(w.expansion_pending)
        w.tick=81;w._review_deferred(True)
        self.assertFalse(w.deferred_pending)
        self.assertTrue(w.expansion_pending and w.expansion_from_deferred)
        self.assertEqual((w.deferred_activated,w.expansion_requests),(1,1))

    def test_activation_not_new_resources(self):
        w=World(cfg(initial_population=2),1);w.tick=21
        self.assertFalse(w._reserve_birth_permitted())
        for a in w.agents.values():a.food_lots=[[6,1,7,200,"ordinary"]]
        w.tick=81;w._review_deferred(True)
        self.assertEqual(sum(r[0] for a in w.agents.values() for r in a.food_lots),12)
        self.assertEqual(w._target_net_deposit(2),2)
        self.assertEqual((w.deferred_request_active_checks,w.deferred_request_extra_units),(1,2))

    def test_stock_ready_closure(self):
        w=World(cfg(initial_population=2),1);w.tick=21
        self.assertFalse(w._reserve_birth_permitted())
        for a in w.agents.values():a.food_lots=[[9,1,7,200,"ordinary"]]
        w.tick=81;w._review_deferred(True)
        self.assertEqual(w.deferred_ready,1)
        self.assertFalse(w.deferred_pending or w.expansion_pending)

    def test_extinction_and_expiry(self):
        w=World(cfg(),1);w.tick=21;w._reserve_birth_permitted()
        w.agents.clear();w.tick=22;w._review_deferred(False)
        self.assertEqual(w.deferred_extinct,1);self.assertFalse(w.deferred_pending)
        w=World(cfg(),1);w.tick=20;w._remember_deferred()
        w.tick=21;w._review_deferred(True)
        self.assertEqual(w.deferred_expired,1);self.assertFalse(w.deferred_pending)

    def test_fresh_request_merges(self):
        w=World(cfg(),1);w.tick=21;w._reserve_birth_permitted()
        w.tick=81 # direct call before tick-start review, representing a fresh valid request
        self.assertFalse(w._reserve_birth_permitted())
        self.assertEqual((w.deferred_merged,w.expansion_requests),(1,1))
        self.assertTrue(w.expansion_pending)
        self.assertFalse(w.deferred_pending or w.expansion_from_deferred)

    def test_lapse_converted_request(self):
        w=World(cfg(),1);w.tick=21;w._reserve_birth_permitted()
        w.tick=81;w._review_deferred(True)
        w.tick=100;w.agents.clear();w.step()
        self.assertEqual((w.deferred_request_lapsed,w.expansion_lapsed),(1,1))
        self.assertFalse(w.expansion_pending or w.expansion_from_deferred)

    def test_unrestricted_lifecycle_conservation(self):
        r=simulate(cfg(),2,320,1,verify=True)["history"][-1]
        self.assertEqual(r["deferred_created"],r["deferred_activated"]+r["deferred_ready"]+r["deferred_merged"]+r["deferred_birth_closed"]+r["deferred_expired"]+r["deferred_extinct"]+r["deferred_pending"])
        self.assertEqual(r["deferred_activated"],r["deferred_request_fulfilled"]+r["deferred_request_lapsed"]+r["deferred_request_pending"])

    def test_seasonal_negative_control(self):
        for x,y in ((False,False),(True,False),(True,True)):
            d=dict(seasonal_breeding=True,experiential_forecast=x,risk_sensitive_forecast=y)
            a=simulate(cfg(**d),2,180,1,verify=True)["history"]
            b=simulate(cfg(deferred_development=False,**d),2,180,1,verify=True)["history"]
            self.assertEqual(a,b)
