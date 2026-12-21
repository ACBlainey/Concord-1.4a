import unittest
from compare import cadence_config, f_signature, p_signature
from model import simulate
from observe import ObservedWorld
from conditional import ConditionalWorld, reason, remember
from addressed import CoveragePeriodic,CoverageConditional,ScheduledWorld,AddressedWorld

class AddressedTests(unittest.TestCase):
    def test_coverage_is_passive(self):
        cfg=cadence_config("fine",4,500,65)
        for old,new in ((ObservedWorld,CoveragePeriodic),(ConditionalWorld,CoverageConditional)):
            a=simulate(cfg,701,80,verify=True,world_class=old)
            b=simulate(cfg,701,80,verify=True,world_class=new)
            self.assertEqual(a.keys(),b.keys())
            for k in a:
                if k=="history":
                    self.assertEqual(a[k],[{key:row[key] for key in a[k][i]} for i,row in enumerate(b[k])])
                else:self.assertEqual(a[k],b[k])
            self.assertGreater(b["history"][-1]["covered_agent_ticks"],0)
    def test_addressing_keys_and_bounded_ledger(self):
        cfg=cadence_config("fine",0,500,65)
        s=ScheduledWorld(cfg,701);r=AddressedWorld(cfg,701)
        for world in (s,r):
            ledger={}
            first=world._key(101,3);second=world._key(102,3)
            remember(ledger,first,7,2,2)
            self.assertEqual(reason(ledger,second,7,2,3,1,10),"new" if world.addressed else None)
            for i in range(10):world._remember_admission(ledger,world._key(100+i,20+i),6,3)
            self.assertEqual(len(ledger),8)
            self.assertEqual(world.ledger_evictions,3)
    def test_first_admission_equivalence(self):
        cfg=cadence_config("fine",4,500,65)
        a=ScheduledWorld(cfg,701); b=AddressedWorld(cfg,701); c=CoveragePeriodic(cfg,701)
        for world in (a,b,c):
            world._estimates=lambda x: {0:(7,0,1,x.id)}
        # Invoke first sender directly, same observed state and original recipient draw.
        sent=False
        for i in tuple(a.agents):
            # First admitted packet must match the baseline, with no prior ledger entries for this sender.
            for world in (a,b,c):
                x=world.agents[i]
                world._send(x,world._observe(x))
            for world in (b,c):
                self.assertEqual(a.messages_sent,world.messages_sent)
                self.assertEqual([(id,x.inbox,x.opportunity_inbox) for id,x in a.agents.items()],
                                 [(id,x.inbox,x.opportunity_inbox) for id,x in world.agents.items()])
            if a.messages_sent:
                sent=True;break
        self.assertTrue(sent)
    def test_matched_runs(self):
        for f in (100,500):
            cfg=cadence_config("broad",0,f,65)
            s=simulate(cfg,701,80,verify=True,world_class=ScheduledWorld)
            r=simulate(cfg,701,80,verify=True,world_class=AddressedWorld)
            self.assertEqual(f_signature(s["founders"]),f_signature(r["founders"]))
            self.assertEqual(p_signature(s),p_signature(r))
            self.assertEqual([h["renewal_attempts"] for h in s["history"]],[h["renewal_attempts"] for h in r["history"]])
            for x in (s,r):
                h=x["history"][-1]
                self.assertEqual(h["gate_attempted"],h["messages_sent"])
                self.assertEqual(h["message_energy"],0)
                self.assertGreater(h["gate_admitted"],0)
                self.assertLessEqual(h["max_region_ledger"],8)
if __name__=="__main__":unittest.main()
