import unittest
from architecture062 import *
from compare060 import cadence_config
from model import simulate
class ArchitectureTests(unittest.TestCase):
    def test_reference_classes(self):
        self.assertIs(CLASSES["peer"],AddressedWorld)
        self.assertIs(CLASSES["board"],PREVIOUS[HEALTHY])
        self.assertIs(CLASSES["board_outage"],PREVIOUS[label(80,"lost")])
    def test_no_communication(self):
        r=simulate(cadence_config("fine",4,100,65),1701,180,verify=True,world_class=CLASSES["none"])
        z=r["history"][-1]
        self.assertEqual([z[k] for k in ("messages_sent","messages_received","covered_agent_ticks")],[0,0,0])
    def test_peer_boundary_and_recovery(self):
        cfg=cadence_config("fine",4,100,65)
        healthy=simulate(cfg,1701,200,verify=True,world_class=CLASSES["peer"])["history"]
        fault=simulate(cfg,1701,200,verify=True,world_class=CLASSES["peer_outage"])["history"]
        self.assertEqual(healthy[:80],fault[:80])
        self.assertEqual(fault[160]["messages_sent"],fault[79]["messages_sent"])
        self.assertEqual(fault[160]["messages_received"],fault[80]["messages_received"])
        self.assertEqual(fault[80]["population"],healthy[80]["population"])
        # Restoration enables transport, without assuming eligible surviving recipients.
        from unittest.mock import patch
        w=CLASSES["peer_outage"](cfg,1701); actor=next(iter(w.agents.values()))
        with patch.object(AddressedWorld,"_send") as dispatch:
            for t in (80,81,160):
                w.tick=t;w._send(actor,[])
            dispatch.assert_not_called()
            w.tick=161;w._send(actor,[])
            dispatch.assert_called_once_with(actor,[])
    def test_native_board_fault_boundary(self):
        cfg=cadence_config("broad",4,100,65)
        h=simulate(cfg,1701,180,verify=True,world_class=CLASSES["board"])["history"]
        f=simulate(cfg,1701,180,verify=True,world_class=CLASSES["board_outage"])["history"]
        from run062 import IGNORE
        self.assertEqual(h[:81],[{k:v for k,v in x.items() if k not in IGNORE} for x in f[:81]])
        self.assertEqual(f[160]["query_replies"],f[80]["query_replies"])
if __name__=="__main__":unittest.main()
