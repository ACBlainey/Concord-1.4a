import unittest
from model import Config, World, simulate


class BaselineTests(unittest.TestCase):
    def test_reproducibility(self):
        c = Config(width=8, height=8, initial_population=5)
        self.assertEqual(simulate(c, 17, 50, frames=True, verify=True),
                         simulate(c, 17, 50, frames=True, verify=True))
        self.assertNotEqual(simulate(c, 17, 50, frames=True)["frames"][0],
                            simulate(c, 18, 50, frames=True)["frames"][0])

    def test_accounting(self):
        for seed in range(5):
            w = World(Config(), seed)
            w.check()
            for _ in range(100):
                w.step()
                w.check()

    def test_starvation(self):
        c = Config(width=2, height=2, initial_population=1, initial_energy=4,
                   metabolism=2, food_capacity=0, regrowth=0)
        r = simulate(c, 1, 10, verify=True)
        self.assertEqual(r["extinction_tick"], 2)
        self.assertEqual(r["history"][-1]["starvation_deaths"], 1)
        self.assertEqual(r["history"][-1]["population"], 0)

    def test_aging(self):
        c = Config(width=2, height=2, initial_population=1, max_age=1)
        r = simulate(c, 1, 2, verify=True)
        self.assertEqual(r["extinction_tick"], 1)
        self.assertEqual(r["history"][-1]["age_deaths"], 1)

    def test_birth_conserves_energy_and_newborn_waits(self):
        c = Config(width=3, height=3, initial_population=1, initial_energy=40,
                   intake=0, birth_probability=1, food_capacity=0)
        w = World(c, 1)
        w.step()
        self.assertEqual(w.births, 1)
        self.assertEqual(sorted(a.age for a in w.agents.values()), [0, 1])
        self.assertEqual(sum(a.energy for a in w.agents.values()), 38)
        w.check()

    def test_full_grid_no_overcrowding(self):
        c = Config(width=2, height=2, initial_population=4, initial_energy=40,
                   birth_probability=1)
        w = World(c, 2)
        w.step()
        self.assertEqual(len(w.agents), 4)
        self.assertEqual(w.births, 0)
        w.check()

    def test_sampling_no_effect_on_model(self):
        c = Config()
        a = simulate(c, 1, 51, sample_every=1)
        b = simulate(c, 1, 51, sample_every=20, frames=True)
        self.assertEqual(a["history"][-1], b["history"][-1])
        self.assertEqual(a["extinction_tick"], b["extinction_tick"])
        self.assertEqual([s["tick"] for s in b["history"]], [0, 20, 40, 51])

    def test_invalid_parameters(self):
        for kwargs in (dict(width=1), dict(initial_population=10000),
                       dict(regrowth=-1), dict(birth_threshold=41)):
            with self.assertRaises(ValueError):
                Config(**kwargs)

    def test_sharing_cost_conservation(self):
        c = Config(width=2, height=2, initial_population=0, strategy="mixed")
        w = World(c, 1)
        a = w._add(0,0,25,"sharing")
        b = w._add(1,0,6,"independent")
        w.initial_body_energy = 31
        w._share(a)
        self.assertEqual((a.energy,b.energy),(20,10))
        self.assertEqual((w.transfer_count,w.energy_transferred,w.transfer_cost,w.received["independent"]),(1,4,1,4))
        self.assertEqual(a.energy+b.energy+w.transfer_cost,31)
        w._share(a)  # recipient no longer needs help
        self.assertEqual(w.transfer_count,1)

    def test_independent_does_not_share(self):
        w = World(Config(width=2,height=2,initial_population=0),7)
        a = w._add(0,0,25,"independent")
        b = w._add(1,0,2,"sharing")
        w._share(a)
        self.assertEqual((a.energy,b.energy,w.transfer_count),(25,2,0))

    def test_donor_reserve(self):
        w = World(Config(width=2,height=2,initial_population=0),7)
        a = w._add(0,0,20,"sharing")
        b = w._add(1,0,2,"sharing")
        w._share(a)
        self.assertEqual((a.energy,b.energy,w.transfer_cost),(18,3,1))

    def test_matched_initial_state_and_environment_draws(self):
        a=World(Config(strategy="independent"),3)
        b=World(Config(strategy="sharing"),3)
        self.assertEqual(a.food,b.food)
        self.assertEqual(a.occupied,b.occupied)
        self.assertEqual(a.environment_rng.getstate(),b.environment_rng.getstate())
        for _ in range(30):
            a.step(); b.step()
            self.assertEqual(a.environment_rng.getstate(),b.environment_rng.getstate())
            a.check(); b.check()

    def test_mixed_inheritance_and_accounting(self):
        for seed in range(4):
            w=World(Config(strategy="mixed"),seed)
            self.assertEqual(sum(a.strategy == "sharing" for a in w.agents.values()),30)
            for _ in range(200):
                w.step()
                w.check()
            self.assertGreater(w.transfer_count,0)

    def test_sharing_births_inherit(self):
        w=World(Config(width=3,height=3,initial_population=1,initial_energy=40,
                       food_capacity=0,birth_probability=1,strategy="sharing"),2)
        w.step()
        self.assertTrue(all(a.strategy == "sharing" for a in w.agents.values()))
        self.assertEqual(w.strategy_births["sharing"],1)
        w.check()

    def test_reciprocity_first_offer_and_block(self):
        w = World(Config(width=3,height=3,initial_population=0),1)
        a = w._add(0,0,25,"reciprocal")
        b = w._add(1,0,2,"independent")
        w._share(a)
        self.assertEqual((a.energy,b.energy,a.balance[b.id]),(20,6,4))
        w._share(a)
        self.assertEqual((w.transfer_count,w.blocked_turns,w.blocked_candidates),(1,1,1))
        self.assertEqual(b.balance,{})

    def test_actual_repayment_reopens_credit(self):
        w = World(Config(width=3,height=3,initial_population=0),1)
        a = w._add(0,0,25,"reciprocal")
        b = w._add(1,0,2,"reciprocal")
        w._share(a)
        self.assertEqual((a.balance[b.id], b.balance[a.id]),(4,-4))
        a.energy,b.energy=2,23
        w._share(b)
        self.assertEqual((a.balance[b.id], b.balance[a.id]),(0,0))
        self.assertEqual(w.repaid_energy,4)
        a.energy,b.energy=25,2
        w._share(a)
        self.assertEqual(w.transfer_count,3)

    def test_partial_repayment_and_death_cleanup(self):
        w = World(Config(width=3,height=3,initial_population=0),1)
        a = w._add(0,0,25,"reciprocal")
        b = w._add(1,0,2,"reciprocal")
        w._share(a)
        a.energy,b.energy=3,20
        w._share(b)
        self.assertEqual((a.balance[b.id],b.balance[a.id]),(3,-3))
        a.energy,b.energy=25,2
        w._share(a)
        self.assertEqual(w.transfer_count,2)
        w._die(b,False)
        self.assertEqual(a.balance,{})
        c=w._add(1,0,2,"reciprocal")
        self.assertNotEqual(c.id,b.id)
        w._share(a)
        self.assertEqual(w.transfer_count,3)

    def test_reciprocal_inheritance_without_debt(self):
        w=World(Config(width=3,height=3,initial_population=1,initial_energy=40,
                       food_capacity=0,birth_probability=1,strategy="reciprocal"),2)
        w.step()
        self.assertEqual(w.strategy_births["reciprocal"],1)
        self.assertEqual(len(w.agents),2)
        self.assertTrue(all(a.strategy=="reciprocal" and not a.balance for a in w.agents.values()))
        w.check()

    def test_mixed_reciprocal_matching(self):
        a=World(Config(strategy="mixed"),9)
        b=World(Config(strategy="mixed_reciprocal"),9)
        self.assertEqual(a.occupied,b.occupied)
        self.assertEqual([i for i,v in a.agents.items() if v.strategy=="sharing"],
                         [i for i,v in b.agents.items() if v.strategy=="reciprocal"])
        for _ in range(200):
            a.step(); b.step(); a.check(); b.check()
        self.assertEqual(a.environment_rng.getstate(),b.environment_rng.getstate())
        self.assertGreater(b.reciprocal_transfers,0)

    def test_zero_population(self):
        r = simulate(Config(initial_population=0), 1, 2, verify=True)
        self.assertEqual(r["extinction_tick"], 0)
        self.assertFalse(r["survived_horizon"])


if __name__ == "__main__":
    unittest.main()
