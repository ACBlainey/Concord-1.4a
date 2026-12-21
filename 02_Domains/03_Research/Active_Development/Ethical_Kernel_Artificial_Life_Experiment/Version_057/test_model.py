import unittest
from model import Config, World, simulate
from legacy_compare import measures, cycles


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

    def test_shock_boundaries_and_recovery(self):
        c=Config(width=2,height=2,initial_population=0,food_capacity=10,
                 regrowth=1,shock_start=2,shock_duration=3,shock_regrowth=0)
        w=World(c,4)
        w.food=[0]*4
        w.initial_food=0
        expected=[("pre_shock",4),("pre_shock",8),("shock",8),
                  ("shock",8),("shock",8),("recovery",12)]
        for phase, food in expected:
            w.step(); w.check()
            self.assertEqual((w.phase(),sum(w.food)),(phase,food))

    def test_no_shock_equivalent_and_environment_matching(self):
        a=World(Config(shock_duration=0),3)
        b=World(Config(shock_start=5,shock_duration=10,shock_regrowth=.16),3)
        for _ in range(30):
            a.step();b.step()
            self.assertEqual(a.agents,b.agents)
            self.assertEqual(a.food,b.food)
            self.assertEqual(a.environment_rng.getstate(),b.environment_rng.getstate())

    def test_environment_matching_under_different_rates(self):
        a=World(Config(strategy="sharing",shock_duration=0),3)
        b=World(Config(strategy="sharing",shock_start=5,shock_duration=10,shock_regrowth=0),3)
        for t in range(30):
            a.step();b.step()
            self.assertEqual(a.environment_rng.getstate(),b.environment_rng.getstate())
            if t<5:
                self.assertEqual(a.agents,b.agents)
                self.assertEqual(a.food,b.food)
            a.check();b.check()

    def test_shock_does_not_destroy_existing_food(self):
        w=World(Config(width=2,height=2,initial_population=0,shock_start=0,
                       shock_duration=2,shock_regrowth=0),5)
        start=w.food.copy()
        w.step(); w.check()
        self.assertEqual(w.food,start)

    def test_recovery_metrics_exact(self):
        pops=[10,10,5,2,4,10,7]
        history=[dict(tick=i,population=n,starvation_deaths=i,food=100-i)
                 for i,n in enumerate(pops)]
        m=measures(history,1,2)
        self.assertEqual((m["minimum_population"],m["end_population"],m["recovered_ticks"]),(2,2,2))
        self.assertEqual(m["shock_starvation_deaths"],2)
        self.assertIsNone(measures(history[:5],1,2)["recovered_ticks"])
        h=[dict(tick=i,population=0,starvation_deaths=0,food=10) for i in range(5)]
        self.assertFalse(measures(h,1,2)["recovery_success"])

    def test_invalid_shock_parameters(self):
        for overrides in (dict(shock_duration=-1),dict(shock_start=-1),dict(shock_regrowth=1.1),dict(shock_duration=1.5)):
            with self.assertRaises(ValueError):
                Config(**overrides)

    def test_deposit_and_withdraw_conservation(self):
        w=World(Config(width=2,height=2,initial_population=1,initial_energy=30,
                       storage_capacity=40),7)
        a=next(iter(w.agents.values()))
        w._deposit(a)
        self.assertEqual((a.energy,a.reserve),(25,4))
        w.check()
        # Account for ordinary expenditure, then allow a costly withdrawal.
        w.energy_spent+=18; a.energy-=18
        w._withdraw(a)
        self.assertEqual((a.energy,a.reserve),(8,2))
        self.assertEqual((w.storage_deposited,w.storage_withdrawn,w.storage_cost),(4,1,2))
        w.check()

    def test_storage_bounds_and_costs(self):
        w=World(Config(width=2,height=2,initial_population=1,initial_energy=40,
                       storage_capacity=3),8)
        a=next(iter(w.agents.values()))
        w._deposit(a); w._deposit(a)
        self.assertEqual((a.energy,a.reserve,w.deposit_count),(36,3,1))
        w.energy_spent+=35; a.energy-=35
        w._withdraw(a)
        self.assertEqual((a.energy,a.reserve),(3,0))
        w.check()

    def test_reserve_prevents_immediate_starvation(self):
        c=Config(width=2,height=2,initial_population=1,initial_energy=30,storage_capacity=40,
                 food_capacity=0,regrowth=0,birth_probability=0)
        w=World(c,1); a=next(iter(w.agents.values()))
        w._deposit(a); w.energy_spent+=24; a.energy-=24
        w.step(); w.check()
        self.assertIn(a.id,w.agents)
        self.assertEqual((a.energy,a.reserve),(2,0))

    def test_no_inheritance_and_death_loss(self):
        c=Config(width=3,height=3,initial_population=1,initial_energy=40,storage_capacity=40,
                 birth_probability=1,food_capacity=0)
        w=World(c,2);a=next(iter(w.agents.values()))
        w._deposit(a); w.step()
        child=next(b for b in w.agents.values() if b.id!=a.id)
        self.assertEqual(child.reserve,0)
        self.assertEqual(a.reserve,4)
        w.check();w._die(a,False);w.check()
        self.assertEqual(w.storage_lost,4)

    def test_storage_does_not_change_environment_draws(self):
        a=World(Config(storage_capacity=0),5)
        b=World(Config(storage_capacity=40),5)
        for _ in range(100):
            a.step();b.step();a.check();b.check()
            self.assertEqual(a.environment_rng.getstate(),b.environment_rng.getstate())
        self.assertEqual(a.storage_deposited,0)
        self.assertGreater(b.storage_deposited,0)

    def test_storage_no_phase_knowledge(self):
        a=World(Config(storage_capacity=40,shock_start=0,shock_duration=1,shock_regrowth=.16),5)
        b=World(Config(storage_capacity=40),5)
        for _ in range(20):
            a.step();b.step()
            self.assertEqual(a.agents,b.agents)
            self.assertEqual(a.food,b.food)

    def test_invalid_storage_parameters(self):
        for kw in (dict(storage_capacity=-1),dict(storage_rate=0),
                   dict(storage_deposit_cost=-1),dict(storage_withdraw_cost=-1),
                   dict(storage_capacity=40,withdraw_threshold=30)):
            with self.assertRaises(ValueError):
                Config(**kw)

    def test_pooled_cross_individual_withdrawal_and_cost(self):
        c=Config(width=3,height=3,initial_population=2,initial_energy=30,storage_capacity=40,storage_mode="pooled")
        w=World(c,4); a,b=w.agents.values()
        w._deposit(a); self.assertEqual((a.energy,a.reserve,w.pool),(25,0,4))
        w.energy_spent+=29; b.energy-=29
        w._withdraw(b)
        self.assertEqual((b.energy,b.reserve,w.pool),(4,0,0))
        self.assertEqual(w.storage_cost,2)
        w.check()

    def test_pooled_donor_death_preserves_reserve(self):
        c=Config(width=3,height=3,initial_population=2,initial_energy=30,storage_capacity=40,storage_mode="pooled")
        w=World(c,1); a,b=w.agents.values()
        w._deposit(a); w._die(a,False)
        self.assertEqual(w.pool,4); self.assertEqual(w.storage_lost,0)
        w.check()
        w._die(b,False)
        self.assertEqual((w.pool,w.storage_lost,w.pool_overflow_lost),(0,4,4))
        w.check()

    def test_pooled_capacity_shrinks_with_population(self):
        c=Config(width=3,height=3,initial_population=2,initial_energy=40,storage_capacity=3,storage_mode="pooled")
        w=World(c,5); a,b=w.agents.values()
        w._deposit(a);w._deposit(b)
        self.assertEqual(w.pool,6);w.check()
        w._die(a,False)
        self.assertEqual((w.pool,w.pool_overflow_lost),(3,3))
        w.check()

    def test_inherited_private_store_bequest(self):
        c=Config(width=3,height=3,initial_population=1,initial_energy=40,
                 storage_capacity=40,storage_mode="inherited",birth_probability=1,food_capacity=0)
        w=World(c,2);a=next(iter(w.agents.values()))
        w._deposit(a);w.step()
        child=next(b for b in w.agents.values() if b.id!=a.id)
        self.assertEqual((child.parent_id,child.reserve),(a.id,0))
        w.check();w._die(a,False);w.check()
        self.assertEqual((child.reserve,w.bequeathed,w.storage_lost),(4,4,0))

    def test_private_inheritance_requires_living_child(self):
        c=Config(width=3,height=3,initial_population=2,initial_energy=30,storage_capacity=40,storage_mode="inherited")
        w=World(c,3);a,b=w.agents.values()
        w._deposit(a);w._die(a,False)
        self.assertEqual((b.reserve,w.bequeathed,w.storage_lost),(0,0,4))
        w.check()

    def test_inherited_capacity_overflow(self):
        c=Config(width=3,height=3,initial_population=2,initial_energy=40,storage_capacity=5,storage_mode="inherited")
        w=World(c,3);a,b=w.agents.values();b.parent_id=a.id
        w._deposit(a);w._deposit(b)
        w.check();w._die(a,False);w.check()
        self.assertEqual((b.reserve,w.bequeathed,w.storage_lost),(5,1,3))

    def test_mode_validation(self):
        with self.assertRaises(ValueError):
            Config(storage_mode="unrecognised")

    def test_season_boundaries_and_repeat(self):
        c=Config(width=2,height=2,initial_population=0,food_capacity=10,season_length=2,season_high=1,season_low=0)
        w=World(c,4);w.food=[0]*4;w.initial_food=0
        expected=[("summer",4),("summer",8),("winter",8),("winter",8),("summer",12),("summer",16),("winter",16)]
        for phase,food in expected:
            w.step();w.check();self.assertEqual((w.phase(),sum(w.food)),(phase,food))

    def test_season_offset(self):
        w=World(Config(season_length=2,season_offset=2),1)
        for phase in ("winter","winter","summer","summer","winter"):
            w.step();self.assertEqual(w.phase(),phase);w.check()

    def test_identical_rate_equivalence_and_matched_draws(self):
        a=World(Config(storage_capacity=40,storage_mode="pooled"),3)
        b=World(Config(storage_capacity=40,storage_mode="pooled",season_length=5,
                       season_high=.16,season_low=.16),3)
        for _ in range(30):
            a.step();b.step();a.check();b.check()
            self.assertEqual(a.agents,b.agents);self.assertEqual(a.pool,b.pool)
            self.assertEqual(a.food,b.food);self.assertEqual(a.environment_rng.getstate(),b.environment_rng.getstate())

    def test_seasonal_mean_and_rng_matching(self):
        for high,low in ((.28,.04),(.32,0)):
            a=World(Config(),3)
            b=World(Config(season_length=5,season_high=high,season_low=low),3)
            rates=[]
            for _ in range(30):
                a.step();b.step();a.check();b.check()
                self.assertEqual(a.environment_rng.getstate(),b.environment_rng.getstate())
                rates.append(b.current_regrowth())
            self.assertAlmostEqual(sum(rates)/len(rates),.16)

    def test_season_metrics_including_extinction_and_censoring(self):
        pops=[10,12,14,9,5,9,14,5,0]
        h=[dict(tick=i,population=n,stored_energy=i,energy_regrown=2*i,storage_withdrawn=i) for i,n in enumerate(pops)]
        a,b=cycles(h,2)
        self.assertEqual((a["pre_winter_population"],a["winter_minimum"],a["winter_end_population"]),(14,5,5))
        self.assertEqual(a["next_summer_recovery_ticks"],2)
        self.assertFalse(b["winter_survived"])
        self.assertIsNone(b["next_summer_recovered"])
        self.assertEqual(a["winter_withdrawals"],2)

    def test_invalid_season_configuration(self):
        for kwargs in (dict(season_length=-1),dict(season_length=1,season_offset=2),
                       dict(season_low=.5,season_high=.1),dict(season_length=1,shock_duration=2),
                       dict(season_offset=1)):
            with self.assertRaises(ValueError):Config(**kwargs)

    def test_fixed_floor_and_emergency_override(self):
        c=Config(width=3,height=3,initial_population=1,initial_energy=40,storage_capacity=40,reserve_policy="fixed")
        w=World(c,1);a=next(iter(w.agents.values()))
        w._deposit(a);w._deposit(a)
        self.assertEqual(a.reserve,8);w.check()
        w.energy_spent+=24;a.energy-=24 # 6
        w._withdraw(a);w.check()
        self.assertEqual((a.energy,w.protection_limited_requests,w.protection_withheld_energy),(6,1,2))
        w.energy_spent+=4;a.energy-=4 # 2
        w._withdraw(a);w.check()
        self.assertEqual((a.energy,a.reserve,w.emergency_release_count,w.emergency_release_energy),(6,3,1,4))

    def test_discretionary_draw_above_floor(self):
        c=Config(width=3,height=3,initial_population=1,initial_energy=40,storage_capacity=40,
                 reserve_policy="fixed",protected_per_person=3)
        w=World(c,1);a=next(iter(w.agents.values()))
        w._deposit(a);w._deposit(a);w.energy_spent+=25;a.energy-=25
        w._withdraw(a);w.check()
        self.assertEqual((a.energy,a.reserve),(8,4))

    def test_seasonal_floor_changes_at_boundaries(self):
        c=Config(width=3,height=3,initial_population=1,initial_energy=40,storage_capacity=40,
                 reserve_policy="seasonal",season_length=2)
        w=World(c,1);a=next(iter(w.agents.values()))
        w._deposit(a);w._deposit(a);w.energy_spent+=24;a.energy-=24
        for tick,floor in ((1,10),(2,10),(3,0),(4,0),(5,10)):
            w.tick=tick
            self.assertEqual(w.protected_floor(),floor)
        w.tick=1;w._withdraw(a);self.assertEqual(a.reserve,8)
        w.tick=3;w._withdraw(a);self.assertEqual((a.energy,a.reserve),(8,5));w.check()

    def test_pool_floor_scales_and_emergency_access(self):
        c=Config(width=3,height=3,initial_population=2,initial_energy=40,storage_capacity=40,
                 storage_mode="pooled",reserve_policy="fixed",protected_per_person=4)
        w=World(c,1);a,b=w.agents.values()
        w._deposit(a);w._deposit(b)
        self.assertEqual((w.pool,w.protected_floor()),(8,8))
        w.energy_spent+=30;b.energy-=30
        w._withdraw(b);self.assertEqual(b.energy,5)
        w.energy_spent+=3;b.energy-=3
        w._withdraw(b);self.assertEqual((b.energy,w.pool),(6,3));w.check()
        w._die(a,False);self.assertEqual(w.protected_floor(),4);w.check()

    def test_calendar_does_not_change_environment_stream(self):
        a=World(Config(storage_capacity=40,storage_mode="pooled",season_length=5),8)
        b=World(Config(storage_capacity=40,storage_mode="pooled",season_length=5,reserve_policy="seasonal"),8)
        for _ in range(100):
            a.step();b.step();a.check();b.check()
            self.assertEqual(a.environment_rng.getstate(),b.environment_rng.getstate())
        self.assertEqual(a.protection_limited_requests,0)

    def test_invalid_reserve_policy_config(self):
        for k in (dict(reserve_policy="bad"),dict(protected_per_person=-1),dict(reserve_policy="fixed"),
                  dict(reserve_policy="seasonal",storage_capacity=40),
                  dict(reserve_policy="fixed",storage_capacity=40,protected_per_person=41)):
            with self.assertRaises(ValueError):Config(**k)

    def test_hybrid_split_and_rounding(self):
        w=World(Config(width=3,height=3,initial_population=1,initial_energy=40,storage_capacity=40,deposit_threshold=10,
                       storage_mode="hybrid",contribution_pct=20),1)
        a=next(iter(w.agents.values()))
        for _ in range(5):
            w._deposit(a);w.check()
        self.assertEqual((a.reserve,w.pool,a.split_remainder),(16,4,0))
        self.assertEqual((w.private_capacity(),w.pool_capacity()),(32,8))

    def test_hybrid_private_first_and_shared_support(self):
        w=World(Config(width=3,height=3,initial_population=2,initial_energy=40,storage_capacity=40,
                       storage_mode="hybrid",contribution_pct=50),1)
        a,b=w.agents.values()
        w._deposit(a);w._deposit(a);w._deposit(b)
        w.energy_spent+=b.energy-2;b.energy=2
        w._withdraw(b);w.check()
        self.assertEqual((b.energy,b.reserve,b.collective_received,w.pool),(6,0,3,3))
        self.assertEqual(w.pool_withdrawn,3)

    def test_hybrid_death_retains_collective(self):
        w=World(Config(width=3,height=3,initial_population=2,initial_energy=40,storage_capacity=40,
                       storage_mode="hybrid",contribution_pct=50),1)
        a,b=w.agents.values()
        w._deposit(a);w._die(a,False);w.check()
        self.assertEqual((w.pool,w.storage_lost,w.pool_capacity()),(2,2,20))
        self.assertEqual(w.founder_records[a.id]["death_cause"],"age")

    def test_founder_classification_before_treatment(self):
        a=World(Config(storage_capacity=40,storage_mode="hybrid",contribution_pct=0),42)
        b=World(Config(storage_capacity=40,storage_mode="hybrid",contribution_pct=100),42)
        self.assertEqual(a.founder_records,b.founder_records)
        self.assertEqual(sum(x["low_opportunity"] for x in a.founder_records.values()),15)

    def test_hybrid_configuration_validation(self):
        for k in (dict(contribution_pct=20),dict(storage_mode="hybrid",storage_capacity=40,contribution_pct=101),
                  dict(storage_mode="hybrid",storage_capacity=3,contribution_pct=50),
                  dict(storage_mode="hybrid",storage_capacity=40,reserve_policy="seasonal")):
            with self.assertRaises(ValueError):Config(**k)

    def test_collective_floor_only_limits_collective(self):
        w=World(Config(width=3,height=3,initial_population=2,initial_energy=40,
                       storage_capacity=40,storage_mode="hybrid",contribution_pct=50,
                       reserve_policy="fixed",deposit_threshold=10),1)
        a,b=w.agents.values()
        for _ in range(2):w._deposit(a);w._deposit(b)
        self.assertEqual((a.reserve,w.pool,w.protected_floor()),(4,8,10))
        w.energy_spent+=a.energy-4;a.energy=4
        w._withdraw(a);w.check()
        self.assertEqual((a.energy,a.reserve,w.pool),(7,0,8))
        self.assertEqual(w.protection_withheld_energy,1)
        w.energy_spent+=a.energy-2;a.energy=2
        w._withdraw(a);w.check()
        self.assertEqual((a.energy,w.pool,w.emergency_release_energy),(6,3,4))

    def test_collective_floor_calendar_and_fraction(self):
        w=World(Config(storage_capacity=40,storage_mode="hybrid",contribution_pct=10,
                       reserve_policy="seasonal",season_length=2),1)
        self.assertEqual(w.protected_floor(),60)
        w.tick=3;self.assertEqual(w.protected_floor(),0)
        w.tick=5;self.assertEqual(w.protected_floor(),60)

    def test_hybrid_full_pool_matches_legacy_protected(self):
        for policy in ("fixed","seasonal"):
            a=World(Config(storage_capacity=40,storage_mode="pooled",reserve_policy=policy,season_length=5),8)
            b=World(Config(storage_capacity=40,storage_mode="hybrid",contribution_pct=100,
                           reserve_policy=policy,season_length=5),8)
            for _ in range(100):
                a.step();b.step();a.check();b.check()
                self.assertEqual(a.stats(),b.stats())

    def test_hybrid_zero_pool_remains_reactive(self):
        a=World(Config(storage_capacity=40,storage_mode="hybrid",contribution_pct=0,season_length=5),8)
        b=World(Config(storage_capacity=40,storage_mode="hybrid",contribution_pct=0,
                       reserve_policy="seasonal",season_length=5),8)
        for _ in range(100):
            a.step();b.step();a.check();b.check();self.assertEqual(a.stats(),b.stats())

    def test_information_modes_validate(self):
        for k in (dict(information_mode="unknown"),dict(message_cost=1),dict(memory_capacity=0),dict(message_range=0)):
            with self.assertRaises(ValueError):Config(**k)

    def test_local_observation_and_bounded_memory(self):
        w=World(Config(width=6,height=6,initial_population=0,information_mode="personal",memory_capacity=5),1)
        a=w._add(2,2,14)
        observed=w._observe(a)
        self.assertEqual({i for i,*_ in observed},{14,13,15,8,20})
        self.assertEqual(len(a.knowledge),5)
        w.tick=7;w._receive(a)
        self.assertEqual(a.knowledge,{})

    def test_truthful_report_delivered_next_tick_and_cost(self):
        c=Config(width=6,height=6,initial_population=0,information_mode="truthful",
                 message_cost=1,message_period=1)
        w=World(c,1);a=w._add(1,1,14);b=w._add(4,1,14)
        w.initial_body_energy=28;w.births=2;w.strategy_births["independent"]=2;w.food=[0]*36;w.food[6]=8;w.initial_food=8
        observation=w._observe(a);w._send(a,observation);w.check()
        self.assertEqual((a.energy,w.message_energy,w.messages_sent),(13,1,1))
        w._receive(b);self.assertEqual(b.knowledge,{})
        w.tick=1;w._receive(b)
        self.assertEqual(b.knowledge[6],(8,0,a.id));w.check()
        self.assertEqual((w.novel_reports,w.report_accuracy_checks,w.report_accuracy),(1,1,1))
        self.assertIn(6,a.knowledge)

    def test_sham_same_cost_no_knowledge(self):
        w=World(Config(width=6,height=6,initial_population=0,information_mode="sham",
                       message_cost=1,message_period=1),1)
        a=w._add(1,1,14);b=w._add(4,1,14);w.initial_body_energy=28;w.births=2;w.strategy_births["independent"]=2
        w._send(a,w._observe(a));w.tick=1;w._receive(b);w.check()
        self.assertEqual((a.energy,w.messages_received,b.knowledge),(13,1,{}))

    def test_remote_report_changes_movement_without_world_lookup(self):
        w=World(Config(width=7,height=7,initial_population=0,information_mode="truthful"),1)
        a=w._add(2,2,14);w.food=[0]*49
        # Report of food two steps east, now depleted. Move uses memory,
        # not telemetry's view of true food; the local-only decision is stay.
        w.tick=1;a.inbox=[(1,(18,8,0,99))]
        move,remote=w._guided_move(a)
        self.assertEqual((move,remote),((3,2),True))
        self.assertEqual((w.remote_target_food,w.remote_target_reported,w.remote_changed_choices),(0,8,1))

    def test_information_rng_environment_matched(self):
        a=World(Config(width=8,height=8,initial_population=10,information_mode="personal"),3)
        b=World(Config(width=8,height=8,initial_population=10,information_mode="truthful",message_cost=1),3)
        for _ in range(40):
            a.step();b.step();a.check();b.check()
            self.assertEqual(a.environment_rng.getstate(),b.environment_rng.getstate())

    def test_patch_geometry_and_rate_budget(self):
        w=World(Config(landscape="fixed"),1)
        self.assertEqual(sum(w.patch_base),560)
        self.assertEqual(len(w.patch_base),1120)
        self.assertAlmostEqual(sum(.16*(1.75 if p else .25) for p in w.patch_base)/1120,.16)
        self.assertTrue(w.patch_base[0]);self.assertFalse(w.patch_base[5])
        self.assertFalse(w.patch_base[7*40])

    def test_shifting_swaps_without_destroying_food(self):
        w=World(Config(width=10,height=14,landscape="shifting",patch_period=2,
                       initial_population=0,regrowth=0),2)
        food=w.food.copy();mask=w.patch_mask
        w.step();w.step();self.assertEqual(w.patch_mask,mask)
        w.step();self.assertEqual(w.patch_mask,tuple(not v for v in mask))
        self.assertEqual(w.food,food);w.check()
        w.step();w.step();self.assertEqual(w.patch_mask,mask);w.check()

    def test_spatial_regrowth_uses_matched_draws(self):
        a=World(Config(width=10,height=14,landscape="fixed"),3)
        b=World(Config(width=10,height=14,landscape="shifting"),3)
        c=World(Config(width=10,height=14),3)
        self.assertEqual(a.food,b.food);self.assertEqual(a.food,c.food)
        self.assertEqual(a.occupied,c.occupied)
        for _ in range(105):
            for w in (a,b,c):w.step();w.check()
            self.assertEqual(a.environment_rng.getstate(),b.environment_rng.getstate())
            self.assertEqual(a.environment_rng.getstate(),c.environment_rng.getstate())

    def test_spatial_mask_not_observed(self):
        a=World(Config(width=10,height=14,landscape="fixed",information_mode="personal"),4)
        b=World(Config(width=10,height=14,landscape="shifting",information_mode="personal"),4)
        aa=next(iter(a.agents.values()));bb=next(iter(b.agents.values()))
        b.patch_mask=tuple(not x for x in b.patch_base)
        self.assertEqual(a._guided_move(aa),b._guided_move(bb))
        self.assertEqual(aa.knowledge,bb.knowledge)

    def test_invalid_patch_configs(self):
        for k in (dict(landscape="bad"),dict(landscape="fixed",width=39),dict(landscape="fixed",regrowth=.9),
                  dict(landscape="fixed",width=5,height=7),dict(landscape="fixed",season_length=50),dict(patch_period=0)):
            with self.assertRaises(ValueError):Config(**k)

    def test_zero_population(self):
        r = simulate(Config(initial_population=0), 1, 2, verify=True)
        self.assertEqual(r["extinction_tick"], 0)
        self.assertFalse(r["survived_horizon"])


class RegionalTests(unittest.TestCase):
    def world(self, **kwargs):
        return World(Config(width=10,height=14,initial_population=2,
                            information_mode="truthful",regional_learning=True,**kwargs),8)

    def test_three_ticks_required_and_expiry(self):
        w=self.world();a=next(iter(w.agents.values()))
        for t in (1,2,3):
            w.tick=t;w._learn(a,[(0,t,t,a.id),(1,t,t,a.id)])
            self.assertEqual(bool(w._estimates(a)),t>=3)
        self.assertEqual(w._estimates(a)[0],(2,3,3,a.id))
        w.tick=24;w._learn(a,[])
        self.assertFalse(w._estimates(a))

    def test_bounded_per_region_samples(self):
        w=self.world();a=next(iter(w.agents.values()))
        for t in range(1,20):
            w.tick=t;w._learn(a,[(0,5,t,a.id)])
        self.assertEqual(len(a.region_samples[0]),12)
        w._learn(a,[(0,1,19,a.id)])
        self.assertEqual(len(a.region_samples[0]),12)
        self.assertEqual(w._estimates(a)[0][0],5)
        w.tick=20
        w._learn(a,[(i,1,20,a.id) for i in range(len(w.food))])
        self.assertEqual(len(a.region_samples),8)

    def test_received_not_relayed(self):
        w=self.world(report_kind="region",message_period=1,message_range=30)
        a,b=w.agents.values();w.tick=1
        a.inbox.append((1,("region",0,8.,1,3,b.id)))
        w.region_reports_sent=1
        w._receive(a)
        self.assertEqual(a.region_reports[0],(8.,1,3,b.id))
        self.assertFalse(w._estimates(a))
        w._send(a,w._observe(a))
        self.assertEqual(b.inbox[-1][1],None)
        w.tick=22;w._learn(a,[])
        self.assertFalse(a.region_reports)

    def test_report_matches_firsthand_mean(self):
        w=self.world(report_kind="region",message_period=1,message_range=30,message_cost=1)
        a,b=w.agents.values()
        for t,food in enumerate((3,5,7),1):
            w.tick=t;w._learn(a,[(0,food,t,a.id)])
        before=a.energy;w._send(a,w._observe(a))
        self.assertEqual(a.energy,before-1)
        self.assertEqual(b.inbox[-1],(4,("region",0,5.,3,3,a.id)))

    def test_learning_mask_independent(self):
        w=self.world(landscape="fixed");z=self.world(landscape="fixed")
        a=next(iter(w.agents.values()));b=next(iter(z.agents.values()))
        z.patch_mask=tuple(not x for x in z.patch_mask)
        for t in (1,2,3,4):
            w.tick=z.tick=t
            self.assertEqual(w._guided_move(a),z._guided_move(b))
            self.assertEqual(a.region_samples,b.region_samples)

    def test_regional_reproducible(self):
        c=Config(width=10,height=14,landscape="shifting",initial_population=10,
                 regional_learning=True,information_mode="truthful",report_kind="region",message_cost=1)
        a=simulate(c,4,100,verify=True);b=simulate(c,4,100,verify=True)
        self.assertEqual(a,b)
        self.assertGreater(a["history"][-1]["region_reports_sent"],0)

class ReachTests(unittest.TestCase):
    def test_broad_equal_area(self):
        w=World(Config(landscape="fixed",patch_width=20,patch_height=14),1)
        self.assertEqual(sum(w.patch_mask),560)
        self.assertEqual(w.patch_mask[0],w.patch_mask[19])
        self.assertNotEqual(w.patch_mask[0],w.patch_mask[20])
        self.assertNotEqual(w.patch_mask[0],w.patch_mask[14*40])

    def test_reach_does_not_affect_personal(self):
        a=simulate(Config(landscape="fixed",patch_width=20,patch_height=14,information_mode="personal",regional_learning=True,message_range=4),2,75,verify=True)
        b=simulate(Config(landscape="fixed",patch_width=20,patch_height=14,information_mode="personal",regional_learning=True,message_range=12),2,75,verify=True)
        self.assertEqual(a["history"],b["history"])
        self.assertEqual(a["founders"],b["founders"])

    def test_long_range_packet_and_distance(self):
        w=World(Config(width=20,height=14,initial_population=0,information_mode="truthful",message_period=1,message_range=12,message_cost=1),3)
        w._add(1,1,14,"independent");w._add(11,1,14,"independent");w._add(19,1,14,"independent")
        a,b,c=w.agents.values()
        w.tick=1
        w._send(a,[(1,7,1,a.id)])
        self.assertEqual(w.send_distance_sum,10)
        self.assertEqual(a.energy,13)
        self.assertFalse(c.inbox)
        self.assertEqual(len(b.inbox),1)
        w.tick=2;w._receive(b)
        self.assertEqual(w.raw_receive_distance_sum,11)
        self.assertEqual(w.raw_beyond_sensing,1)

    def test_long_range_candidate_order(self):
        w=World(Config(width=20,height=14,initial_population=0,information_mode="sham",message_period=1,message_range=12),3)
        for x,y in [(10,7),(12,6),(3,4),(2,12),(19,13),(10,8),(8,8)]:
            w._add(x,y,14,"independent")
        a=next(iter(w.agents.values()))
        candidates=[]
        for dx in range(-12,13):
            for dy in range(-(12-abs(dx)),12-abs(dx)+1):
                bid=w.occupied.get((a.x+dx,a.y+dy))
                if bid is not None and bid!=a.id:candidates.append(bid)
        import random
        rng=random.Random();rng.setstate(w.message_rng.getstate())
        expected=rng.choice(candidates)
        w._send(a,[])
        self.assertEqual([z.id for z in w.agents.values() if z.inbox],[expected])

    def test_regional_receipt_novelty(self):
        w=World(Config(width=20,height=14,initial_population=1,information_mode="truthful",regional_learning=True,report_kind="region"),3)
        a=next(iter(w.agents.values()));w.tick=5
        r=w._region(a.y*w.c.width+a.x)
        a.region_samples[r]=[(3,2),(4,3)]
        a.inbox=[(5,("region",r,4.,4,3,999)),(5,("region",0,5.,4,3,999))]
        w._receive(a)
        self.assertEqual(w.region_reports_received,2)
        self.assertEqual(w.region_novel_reports,int(r!=0))
        self.assertEqual(w.region_receive_distance_sum,sum(abs(w._region_target(k)%20-a.x)+abs(w._region_target(k)//20-a.y) for k in (r,0)))

class PlanningTests(unittest.TestCase):
    def world(self,planning=True):
        w=World(Config(width=10,height=10,initial_population=0,information_mode="personal",planning=planning,
                       regrowth=0,birth_probability=0),2)
        a=w._add(1,1,20,"independent");w.food[:]=[0]*100
        w.food[14]=8;a.knowledge[14]=(8,0,a.id)
        return w,a

    def test_commitment_and_arrival(self):
        w,a=self.world();w.step()
        self.assertEqual((a.x,a.y),(2,1))
        self.assertIsNotNone(a.plan)
        w.food[22]=8
        w.step()
        self.assertEqual((a.x,a.y),(3,1))
        self.assertEqual(w.plan_override_steps,1)
        w.step()
        self.assertEqual((a.x,a.y),(4,1))
        self.assertIsNone(a.plan)
        self.assertEqual(w.plans_arrived,1)
        self.assertEqual(w.plan_arrival_harvest,4)

    def test_reactive_control_takes_local_attraction(self):
        w,a=self.world(False);w.step()
        w.food[22]=8;w.step()
        self.assertEqual((a.x,a.y),(2,2))
        self.assertEqual(w.plans_started,0)

    def test_energy_abort(self):
        w,a=self.world();w.step();a.energy=9
        w.step()
        self.assertIsNone(a.plan)
        self.assertEqual(w.plan_aborts["energy"],1)

    def test_empty_observed_abort(self):
        w,a=self.world()
        w.step();w.step()
        self.assertEqual((a.x,a.y),(3,1))
        w.food[14]=0
        w.step()
        self.assertEqual(w.plan_aborts["empty"],1)
        self.assertIsNone(a.plan)

    def test_stale_knowledge_abort(self):
        w,a=self.world();w.step();w.tick=7
        w.step()
        self.assertEqual(w.plan_aborts["stale"],1)
        self.assertIsNone(a.plan)

    def test_blocked_abort(self):
        w,a=self.world();w.step();w._add(3,1,20,"independent")
        w.tick+=1;w._guided_move(a)
        self.assertEqual(w.plan_aborts["blocked"],1)
        self.assertIsNone(a.plan)

    def test_death_cancels_plan(self):
        w,a=self.world();w.step();a.energy=1
        w.step()
        self.assertEqual(w.plan_deaths,1)
        self.assertEqual(len(w.agents),0)

    def test_plan_accounting_reproducible(self):
        c=Config(width=10,height=14,landscape="fixed",initial_population=10,
                 planning=True,information_mode="truthful",regional_learning=True,message_range=12,report_kind="region",message_cost=1)
        a=simulate(c,7,150,verify=True);b=simulate(c,7,150,verify=True)
        self.assertEqual(a,b)
        self.assertGreater(a["history"][-1]["plans_started"],0)

class ForwardEvaluationTests(unittest.TestCase):
    def world(self):
        w=World(Config(width=12,height=12,initial_population=0,information_mode="truthful",
                       planning=True,forward_evaluation=True,regional_learning=True),2)
        a=w._add(1,1,24,"independent");w.food[:]=[0]*144;w.tick=10
        return w,a

    def choice(self,w,a,own=None):
        obs=w._observe(a);choices=w._empty_neighbours(a)+[(a.x,a.y)]
        return w._forward_choice(a,obs,choices,own or {},0.5)

    def test_profitable_distant_region(self):
        w,a=self.world()
        a.region_reports[1]=(8.,10,3,99)
        result=self.choice(w,a)
        self.assertIsNotNone(result)
        target,record,regional,move,d,local,expected=result
        self.assertEqual((target,record[2],regional,d),(30,99,True,6))
        self.assertEqual(local,0)
        self.assertAlmostEqual(expected,3*4*(1-5/21))
        self.assertLess(abs(6-move[0])+abs(2-move[1]),6)

    def test_rich_local_rejects_journey(self):
        w,a=self.world()
        w.food[:]=[8]*144;a.region_reports[1]=(8.,10,3,99)
        self.assertIsNone(self.choice(w,a))

    def test_aged_report_and_energy_rejected(self):
        w,a=self.world();a.region_reports[1]=(8.,0,3,99);a.energy=15
        self.assertIsNone(self.choice(w,a))
        a.energy=24;a.region_reports[1]=(8.,-6,3,99)
        self.assertIsNone(self.choice(w,a))

    def test_raw_arrival_not_repeated(self):
        w,a=self.world();a.knowledge[15]=(8,10,99)
        result=self.choice(w,a)
        self.assertIsNotNone(result)
        self.assertFalse(result[2]);self.assertAlmostEqual(result[-1],4*(1-1/7))
        a.knowledge[15]=(8,5,99)
        self.assertIsNone(self.choice(w,a))

    def test_unobserved_world_stock_never_used(self):
        w,a=self.world();a.region_reports[1]=(8.,10,3,99)
        first=self.choice(w,a)
        local={i for i,_,_,_ in w._observe(a)}
        for i in range(len(w.food)):
            if i not in local:w.food[i]=8
        w.patch_mask=tuple(not v for v in w.patch_mask)
        self.assertEqual(self.choice(w,a),first)

    def test_forward_needs_planning(self):
        with self.assertRaises(ValueError):Config(forward_evaluation=True)

    def test_reproducible_and_accounting(self):
        c=Config(width=10,height=14,initial_population=10,landscape="fixed",planning=True,
                 forward_evaluation=True,regional_learning=True,information_mode="truthful",report_kind="region",message_range=12)
        a=simulate(c,7,150,verify=True);b=simulate(c,7,150,verify=True)
        self.assertEqual(a,b)
        self.assertGreater(a["history"][-1]["forward_selected"],0)

class RegionalObjectiveTests(unittest.TestCase):
    def world(self,x=3,y=2):
        c=Config(width=12,height=12,initial_population=0,information_mode="truthful",
                 planning=True,forward_evaluation=True,regional_objectives=True,regional_learning=True,
                 regrowth=0,birth_probability=0,max_energy=40)
        w=World(c,2);a=w._add(x,y,30,"independent");w.food[:]=[0]*144
        w.tick=10
        a.plan=(30,(8.,10,99),True,11) # centre 6,2, bin x4..7 y0..3
        w.plans_started=w.forward_selected=w.forward_candidates=w.forward_evaluations=1
        w.forward_distance_sum=3;w.forward_return_sum=3
        w.remote_plans_started=w.region_objectives_started=w.region_objectives_remote=1
        return w,a

    def test_entry_not_centre(self):
        w,a=self.world();w.food[28]=8
        w.step()
        self.assertEqual((a.x,a.y),(4,2))
        self.assertEqual(w.region_entries,1);self.assertEqual(w.region_exploit_harvest,4)
        self.assertEqual(w.region_completions,0);self.assertIsNotNone(a.plan)
        self.assertEqual(w.food[30],0)

    def test_empty_centre_not_abort(self):
        w,a=self.world(5,2);w.food[17]=8
        w.step()
        self.assertEqual((a.x,a.y),(5,1))
        self.assertEqual(w.plan_aborts["empty"],0);self.assertEqual(w.region_entries,1)

    def test_depletion(self):
        w,a=self.world(5,2)
        w.step();w.step()
        self.assertEqual(a.region_low_streak,2)
        w.step()
        self.assertEqual(w.plan_aborts["depleted"],1);self.assertIsNone(a.plan)
        self.assertEqual(w.region_terminated,1)

    def test_completion_and_boundary(self):
        w,a=self.world()
        for y in range(4):
            for x in range(4,8):w.food[y*12+x]=8
        w.food[30]=0
        for _ in range(8):
            w.step()
            self.assertEqual(w._bin_distance(a.x,a.y,30),0)
        self.assertIsNone(a.plan);self.assertEqual(w.region_completions,1)
        self.assertEqual(w.region_entries,1);self.assertEqual(w.region_exploit_steps,8)
        self.assertEqual(w.region_terminated,1)

    def test_unobserved_food_irrelevant(self):
        w,a=self.world()
        obs=w._observe(a);choices=w._empty_neighbours(a)+[(a.x,a.y)]
        before=w._region_step(a,30,obs,choices,0.5)
        for i in range(len(w.food)):
            if i not in {r[0] for r in obs}:w.food[i]=8
        self.assertEqual(w._region_step(a,30,w._observe(a),choices,0.5),before)

    def test_raw_objective_unchanged(self):
        w,a=self.world(4,2);a.plan=(30,(8.,10,99),False,11)
        w.region_objectives_started=w.region_objectives_remote=0
        w.food[30]=8
        w.step();w.step()
        self.assertEqual(w.plans_arrived,1);self.assertEqual(w.region_entries,0)
        self.assertIsNone(a.plan)

    def test_reproducibility_and_accounting(self):
        c=Config(width=10,height=14,landscape="fixed",initial_population=10,
                 planning=True,forward_evaluation=True,regional_objectives=True,regional_learning=True,
                 information_mode="truthful",report_kind="region",message_range=12)
        a=simulate(c,2,150,verify=True);b=simulate(c,2,150,verify=True)
        self.assertEqual(a,b);self.assertGreater(a["history"][-1]["region_entries"],0)

class IntegrityTests(unittest.TestCase):
    def world(self,error="none",kind="cell"):
        return World(Config(width=12,height=12,initial_population=0,information_mode="truthful",
                            report_distortion=error,report_kind=kind,regional_learning=kind=="region"),3)

    def test_unchanged_payload_and_rng(self):
        w=self.world();state=w.distortion_rng.getstate()
        r=(3,5,2,1)
        self.assertEqual(w._distort(r),r)
        self.assertEqual(w.distortion_rng.getstate(),state)
        self.assertEqual((w.semantic_sent,w.semantic_modified,w.semantic_abs_error),(1,0,0))

    def test_systematic_signed_and_clipped(self):
        a=self.world("inflate");b=self.world("deflate")
        for payload,up,down in [((3,4,2,1),6,2),((3,8,2,1),8,6),((3,0,2,1),2,0)]:
            self.assertEqual(a._distort(payload),(payload[0],up,*payload[2:]))
            self.assertEqual(b._distort(payload),(payload[0],down,*payload[2:]))
        self.assertEqual((a.semantic_sent,a.semantic_modified,a.semantic_signed_error,a.semantic_abs_error),(3,2,4,4))
        self.assertEqual((b.semantic_sent,b.semantic_modified,b.semantic_signed_error,b.semantic_abs_error),(3,2,-4,4))

    def test_noise_separate_reproducible_stream(self):
        a=self.world("noise");b=self.world("noise")
        state=a.rng.getstate();msg=a.message_rng.getstate()
        seq=[a._distort((0,4,1,2))[1] for _ in range(100)]
        self.assertEqual(seq,[b._distort((0,4,1,2))[1] for _ in range(100)])
        self.assertEqual(set(seq),{2,6})
        self.assertEqual(a.rng.getstate(),state);self.assertEqual(a.message_rng.getstate(),msg)

    def test_region_only_stock_changes(self):
        w=self.world("inflate","region")
        self.assertEqual(w._distort(("region",1,2.5,3,4,9)),("region",1,4.5,3,4,9))

    def test_send_does_not_alter_own_or_mark_payload(self):
        w=self.world("deflate")
        a=w._add(1,1,20,"independent");b=w._add(2,1,20,"independent")
        w.tick=5;w.food[13]=6
        a.knowledge[13]=(6,5,a.id);w._send(a,[(13,6,5,a.id)])
        self.assertEqual(a.knowledge[13],(6,5,a.id))
        self.assertEqual(b.inbox[0][1],(13,4,5,a.id))
        w.tick=6;w._receive(b)
        self.assertEqual(b.knowledge[13],(4,5,a.id))
        self.assertEqual(w.raw_receipt_abs_error,2)

    def test_region_telemetry_not_oracle(self):
        w=self.world("inflate","region");a=w._add(1,1,20,"independent")
        w.food[:]=[3]*144
        a.inbox=[(4,("region",1,5.,3,3,99))]
        w.tick=4;w._receive(a)
        self.assertEqual(w.region_receipt_abs_error,2)
        self.assertEqual(a.region_reports[1],(5.,3,3,99))

    def test_invalid_config(self):
        for mode,dist in (("personal","noise"),("sham","inflate"),("truthful","other")):
            with self.assertRaises(ValueError):Config(information_mode=mode,report_distortion=dist)

    def test_error_simulation_reproducible(self):
        c=Config(width=10,height=14,landscape="fixed",initial_population=10,
                 planning=True,forward_evaluation=True,regional_objectives=True,regional_learning=True,
                 information_mode="truthful",report_kind="region",report_distortion="noise",message_range=12)
        a=simulate(c,3,150,verify=True);b=simulate(c,3,150,verify=True)
        self.assertEqual(a,b);self.assertGreater(a["history"][-1]["semantic_modified"],0)

class CalibrationTests(unittest.TestCase):
    def world(self,mode="source",error="mixed"):
        w=World(Config(width=12,height=12,initial_population=0,information_mode="truthful",
            regional_learning=True,report_kind="region",calibration=mode,report_distortion=error),7)
        a=w._add(1,1,20);b=w._add(2,1,20);w.tick=5
        return w,a,b

    def test_no_evidence_no_correction(self):
        w,a,b=self.world()
        self.assertEqual(w._calibrated_food(a,5,b.id),5)
        self.assertEqual(w._calibrated_food(a,5,a.id),5)
        self.assertEqual(w.calibration_with_evidence,0)

    def test_local_only_once_and_raw_unchanged(self):
        w,a,b=self.world()
        a.inbox=[(5,("region",0,7,4,3,b.id))]
        w.food[:]=[2]*144
        w._receive(a);obs=w._observe(a)
        w._verify_reports(a,obs);w._verify_reports(a,obs)
        self.assertEqual(w.verification_checks,1)
        self.assertEqual(a.region_reports[0],(7,4,3,b.id))
        self.assertEqual(a.source_residuals[b.id],[(5,5)])
        self.assertEqual(a.knowledge[13],(2,5,a.id))
        self.assertLess(w._calibrated_food(a,7,b.id),7)
        w.food[:]=[8]*144
        self.assertEqual(w.verification_checks,1)

    def test_no_overlap_and_expiry(self):
        w,a,b=self.world();a.verification[(b.id,1,4)]=(7,False)
        w._verify_reports(a,w._observe(a))
        self.assertEqual(w.verification_checks,0)
        w.tick=12;w._verify_reports(a,w._observe(a));self.assertFalse(a.verification)

    def test_source_and_pooled_separation(self):
        w,a,b=self.world()
        a.pooled_residuals=[(5,2),(5,-2)]
        a.source_residuals={b.id:[(5,2)]}
        self.assertEqual(w._calibrated_food(a,5,b.id),4.5)
        self.assertEqual(w._calibrated_food(a,5,99),5)
        w2,a2,b2=self.world("pooled")
        a2.pooled_residuals=a.pooled_residuals;a2.source_residuals=a.source_residuals
        self.assertEqual(w2._calibrated_food(a2,5,b2.id),5)

    def test_mixed_assignment_and_payload(self):
        w,a,b=self.world()
        for agent in (a,b): 
            report=("region",0,3.,5,3,agent.id)
            actual=w._distort(report)
            self.assertEqual(actual[2],3 if w.reporter_modes[agent.id]=="none" else 5)
            self.assertEqual(actual[:2]+actual[3:],report[:2]+report[3:])
        self.assertEqual(w.reporter_modes,self.world()[0].reporter_modes)

    def test_aging_and_bounded(self):
        w,a,b=self.world();a.source_residuals={b.id:[(1,2)]};a.pooled_residuals=[(1,2)]
        w.tick=22;w._verify_reports(a,[])
        self.assertFalse(a.pooled_residuals);self.assertFalse(a.source_residuals)

    def test_reproducible(self):
        c=Config(width=10,height=14,landscape="fixed",initial_population=10,planning=True,
            forward_evaluation=True,regional_objectives=True,regional_learning=True,
            information_mode="truthful",report_kind="region",report_distortion="mixed",calibration="source",message_range=12)
        r=simulate(c,3,150,verify=True)
        self.assertEqual(r,simulate(c,3,150,verify=True))
        self.assertGreater(r["history"][-1]["verification_checks"],0)

class CoordinationTests(unittest.TestCase):
    def world(self,mode="sectors"):
        w=World(Config(width=12,height=12,initial_population=0,information_mode="truthful",
            regional_learning=True,report_kind="region",planning=True,forward_evaluation=True,
            regional_objectives=True,coordination=mode),7)
        a=w._add(1,1,20);b=w._add(2,1,20);w.food[:]=[4]*144;w.tick=1
        return w,a,b

    def test_mutual_formation_and_cost(self):
        w,a,b=self.world();w._coordinate()
        self.assertEqual((a.partner,b.partner),(b.id,a.id))
        self.assertEqual((a.energy,b.energy),(19,19))
        self.assertEqual(w.coordination_energy,2)
        self.assertEqual(w.agreements[a.agreement]["sides"],{a.id:0,b.id:1})
        w._coordinate();self.assertEqual(w.group_formed,1)

    def test_low_energy_and_conflicting_plan_decline(self):
        w,a,b=self.world();b.energy=9;w._coordinate();self.assertIsNone(a.partner)
        b.energy=20;b.plan=(30,(4,1,b.id),True,1);w._coordinate();self.assertIsNone(a.partner)

    def test_unrelated_terrain_never_affects_consent(self):
        w,a,b=self.world()
        before=w._agreement_consent(a,0)
        for i in range(144):
            if abs(i%12-a.x)+abs(i//12-a.y)>1:w.food[i]=0
        self.assertEqual(w._agreement_consent(a,0),before)

    def test_sector_choice_without_bonus(self):
        w,a,b=self.world();w._coordinate()
        w.food[14]=4;w.food[13]=3
        # Use the right participant, initially already on the right.
        obs=w._observe(b);choices=w._empty_neighbours(b)+[(b.x,b.y)]
        # Move on left is a counterfactual legal choice after freeing the left cell.
        choices=[(2,1),(1,1),(3,1)]
        self.assertEqual(w._sector_preference(b,(1,1),choices,obs),(2,1))
        self.assertEqual(w.food[14],4)
        self.assertEqual(w.group_overrides,1)

    def test_handshake_no_preference(self):
        w,a,b=self.world("handshake");w._coordinate()
        self.assertEqual(w._sector_preference(b,(1,1),[(2,1)],w._observe(b)),(1,1))
        self.assertEqual(w.group_overrides,0)

    def test_expiry_and_death_release(self):
        w,a,b=self.world();w._coordinate();gid=a.agreement
        w.tick=5;w._coordinate()
        self.assertNotEqual(a.agreement,gid);self.assertEqual(w.group_ended,1)
        w._end_agreement(a.agreement);self.assertIsNone(a.partner);self.assertIsNone(b.partner)

    def test_reproducibility_accounting(self):
        c=Config(width=10,height=14,landscape="fixed",initial_population=16,planning=True,
                 forward_evaluation=True,regional_objectives=True,regional_learning=True,
                 information_mode="truthful",report_kind="region",coordination="sectors",message_range=12)
        r=simulate(c,3,150,verify=True)
        self.assertEqual(r,simulate(c,3,150,verify=True))
        self.assertGreater(r["history"][-1]["group_formed"],0)

class CostPersistenceTests(unittest.TestCase):
    def world(self,interval=10,cost=1,persistent=False,negotiation=1):
        w=World(Config(width=12,height=12,initial_population=0,information_mode="truthful",
            planning=True,forward_evaluation=True,regional_objectives=True,regional_learning=True,
            report_kind="region",coordination="sectors",persistent_agreements=persistent,
            coordination_cost=negotiation,message_cost=cost,message_cost_interval=interval,message_period=1),7)
        a=w._add(1,1,20);b=w._add(2,1,20);w.food[:]=[4]*144;w.tick=1
        return w,a,b

    def test_amortized_payments(self):
        w,a,b=self.world()
        for i in range(23):
            w.tick=i+1;w._send(a,w._observe(a));b.inbox.clear()
        self.assertEqual((a.messages_sent,a.message_energy,a.energy),(23,2,18))
        self.assertEqual(w.message_billing_events,2)

    def test_free_and_paid(self):
        for price,want in ((0,0),(1,3)):
            w,a,b=self.world(interval=1,cost=price)
            for i in range(3):w.tick=i+1;w._send(a,w._observe(a))
            self.assertEqual(a.message_energy,want)

    def test_low_energy_guard_and_death_remainder(self):
        w,a,b=self.world();a.energy=3
        for i in range(9):w.tick=i+1;w._send(a,w._observe(a))
        w.tick=10;w._send(a,w._observe(a))
        self.assertEqual(a.messages_sent,9)
        w._die(a,True);self.assertEqual(w.message_dead_remainders,9)

    def test_renew_keeps_roles_and_no_cost(self):
        w,a,b=self.world(persistent=True);w._coordinate();gid=a.agreement
        g=w.agreements[gid];g["visited"][a.id].add(13)
        w.tick=5;w._coordinate()
        self.assertEqual(a.agreement,gid);self.assertEqual(w.group_renewals,1)
        self.assertEqual(w.coordination_energy,2);self.assertEqual(g["start"],1)
        self.assertEqual(g["review"],5);self.assertEqual(g["visited"][a.id],{13})

    def test_renew_declined(self):
        w,a,b=self.world(persistent=True);w._coordinate();w.food[:]=[0]*144
        w.tick=5;w._coordinate()
        self.assertIsNone(a.agreement);self.assertEqual(w.group_renewals,0)

    def test_zero_negotiation(self):
        w,a,b=self.world(persistent=True,negotiation=0);w._coordinate()
        self.assertIsNotNone(a.agreement)
        self.assertEqual((a.energy,b.energy,w.coordination_energy),(20,20,0))

    def test_reproducibility_and_accounting(self):
        c=Config(width=10,height=14,landscape="fixed",initial_population=16,planning=True,
                 forward_evaluation=True,regional_objectives=True,regional_learning=True,
                 information_mode="truthful",report_kind="region",coordination="sectors",
                 persistent_agreements=True,message_cost=1,message_cost_interval=10,message_range=12)
        r=simulate(c,4,150,verify=True)
        self.assertEqual(r,simulate(c,4,150,verify=True))
        self.assertGreater(r["history"][-1]["message_energy"],0)

class OpportunityTests(unittest.TestCase):
    def world(self,ecology="concentrated",policy="shared"):
        return World(Config(width=12,height=12,initial_population=0,information_mode="truthful",
            opportunity_ecology=ecology,opportunity_policy=policy,message_period=1),7)

    def test_matched_energy_and_centers(self):
        a=self.world();b=self.world("dispersed")
        for tick in range(1,20):
            a.tick=b.tick=tick;a._opportunity_tick();b._opportunity_tick()
            self.assertEqual(a.opportunity_input,b.opportunity_input)
            self.assertEqual(a.opportunity_expired,b.opportunity_expired)
            self.assertEqual([(r["x"],r["y"]) for r in a.pulse_records],[(r["x"],r["y"]) for r in b.pulse_records])
        self.assertEqual(a.opportunity_input,120);self.assertEqual(a.opportunity_expired,80)

    def test_same_harvest_limit_and_access(self):
        w=self.world();w.tick=1;w._opportunity_tick()
        r=w.opportunities[0];a=w._add(r["x"],r["y"],20);a.opportunity_target=0
        self.assertEqual(w._opportunity_harvest(a),4);self.assertEqual(r["stock"],36)
        a.energy=39;self.assertEqual(w._opportunity_harvest(a),1)
        a.x=(a.x+5)%12;self.assertEqual(w._opportunity_harvest(a),0)

    def test_local_sensing_and_firsthand_packet(self):
        w=self.world();w.tick=1;w._opportunity_tick();r=w.opportunities[0]
        a=w._add(r["x"],r["y"],20)
        b=w._add((r["x"]+3)%12,r["y"],20)
        self.assertEqual(len(w._opportunity_observations(a)),1)
        self.assertFalse(w._opportunity_observations(b))
        w._send(a,w._observe(a));self.assertEqual(len(b.opportunity_inbox),1)
        w.tick=2;w._opportunity_move(b,w._observe(b),w._empty_neighbours(b)+[(b.x,b.y)])
        self.assertEqual(w.opportunity_reports_used,1)
        self.assertIn(0,b.opportunity_memory)
        a.opportunity_inbox.clear();w._send(b,w._observe(b))
        self.assertFalse(a.opportunity_inbox)

    def test_local_ignores_remote_records(self):
        w=self.world(policy="local");w.tick=1;w._opportunity_tick();r=w.opportunities[0]
        a=w._add((r["x"]+5)%12,r["y"],20)
        a.opportunity_inbox=[(1,(0,r["x"],r["y"],40,0,7,99))]
        w._opportunity_move(a,w._observe(a),w._empty_neighbours(a)+[(a.x,a.y)])
        self.assertFalse(a.opportunity_memory);self.assertEqual(w.opportunity_reports_used,0)

    def test_commitment_expiry(self):
        w=self.world(policy="committed");w.tick=1;w._opportunity_tick();r=w.opportunities[0]
        a=w._add(r["x"],r["y"],20);w.food[:]=[0]*144
        w._opportunity_move(a,w._observe(a),w._empty_neighbours(a)+[(a.x,a.y)])
        self.assertEqual(a.opportunity_commitment,0)
        w.tick=7;w._opportunity_tick()
        w._opportunity_move(a,w._observe(a),w._empty_neighbours(a)+[(a.x,a.y)])
        self.assertIsNone(a.opportunity_commitment);self.assertEqual(w.opportunity_commitment_ends,1)

    def test_reproducibility_and_energy(self):
        for ecology in ("concentrated","dispersed"):
            for policy in ("local","shared","committed"):
                c=Config(width=10,height=14,landscape="fixed",initial_population=18,planning=True,
                    forward_evaluation=True,regional_objectives=True,regional_learning=True,information_mode="truthful",
                    report_kind="region",opportunity_ecology=ecology,opportunity_policy=policy,message_range=12)
                r=simulate(c,3,100,verify=True)
                self.assertEqual(r,simulate(c,3,100,verify=True))
                self.assertEqual(r["history"][-1]["opportunity_input"],520)
                self.assertGreater(r["history"][-1]["opportunity_recovered"],0)

if __name__ == "__main__":
    unittest.main()

