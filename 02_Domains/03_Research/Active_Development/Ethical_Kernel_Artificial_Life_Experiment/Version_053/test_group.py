import unittest
from compare051 import cadence_config
from addressed import ScheduledWorld
from group import GroupWorld,Group2World,Group4World
from model import simulate

class GroupTests(unittest.TestCase):
    def test_fanout_one_is_scheduled_world(self):
        cfg=cadence_config("fine",4,100,65)
        a=simulate(cfg,801,120,verify=True,world_class=ScheduledWorld)
        b=simulate(cfg,801,120,verify=True,world_class=GroupWorld)
        for k in a:
            if k=="history":
                self.assertEqual(a[k],[{key:row[key] for key in a[k][i]} for i,row in enumerate(b[k])])
            else:self.assertEqual(a[k],b[k])
        self.assertEqual(b["history"][-1]["group_events"],a["history"][-1]["messages_sent"])
    def test_group_distinct_and_local(self):
        cfg=cadence_config("fine",0,100,65)
        a=ScheduledWorld(cfg,801);b=Group4World(cfg,801)
        for ident,x in b.agents.items():
            before=b.message_rng.getstate()
            peers=b._select_group(x)
            self.assertEqual(len(peers),len(set(peers)));self.assertLessEqual(len(peers),4)
            possible=[bid for (u,v),bid in sorted(a.occupied.items()) if bid!=ident and abs(u-x.x)+abs(v-x.y)<=cfg.message_range]
            self.assertEqual(len(peers),min(4,len(possible)))
            if peers:
                a.message_rng.setstate(before)
                self.assertEqual(peers[0],a.message_rng.choice(possible))
            self.assertTrue(set(peers)<=set(possible))
    def test_partial_and_total_drop_ledger(self):
        cfg=cadence_config("fine",0,500,65)
        for nblock in (0,1,2):
            world=Group2World(cfg,801)
            for a in world.agents.values():
                peers=world._select_group(a)
                if len(peers)==2:break
            self.assertEqual(len(peers),2)
            world._select_group=lambda x:peers
            world._estimates=lambda x:{0:(7,0,3,x.id)}
            world._opportunity_observations=lambda x:[]
            for i in peers[:nblock]:world.agents[i].inbox=[(world.tick+1,None)]*4
            world._send(a,[])
            self.assertEqual(world.group_events,1)
            self.assertEqual(world.messages_sent,2)
            self.assertEqual(world.messages_dropped,nblock)
            self.assertEqual(world.gate["admitted"],2-nblock)
            self.assertEqual((world.group_all_admitted,world.group_some_admitted,world.group_none_admitted),(int(nblock==0),int(nblock==1),int(nblock==2)))
            self.assertEqual(bool(world.sent_ledger[a.id][0]),nblock<2)
            for i in peers[nblock:]:self.assertEqual(world.agents[i].inbox[-1],(world.tick+1,("region",0,7,0,3,a.id)))
    def test_matched_group_trace_and_copy_bounds(self):
        cfg=cadence_config("broad",4,50,55)
        for cls in (Group2World,Group4World):
            r=simulate(cfg,801,80,verify=True,world_class=cls);h=r["history"][-1]
            self.assertGreater(h["group_events"],0)
            self.assertLessEqual(h["messages_sent"],cls.fanout*h["group_events"])
            self.assertGreater(h["messages_sent"],h["group_events"])
            self.assertEqual(h["message_energy"],0)
if __name__=="__main__":unittest.main()
