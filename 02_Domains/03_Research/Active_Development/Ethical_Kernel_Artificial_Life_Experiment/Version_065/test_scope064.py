import unittest
from scope064 import *
from run064 import config
from model import simulate
class ScopeTests(unittest.TestCase):
    def test_gradation(self):
        self.assertEqual([graded_target(a) for a in (0,5,6,12,13,20,21)],[1,1,2,2,4,4,4])
    def test_search(self):
        for target,expected in ((1,(4,1,1)),(2,(8,2,2)),(4,(12,5,3)),(9,(18,6,4))):
            self.assertEqual(select_scope({4:1,8:2,12:5,18:6}.__getitem__,target),expected)
    def test_no_contacts(self):
        self.assertEqual(select_scope(lambda r:0,2),(18,0,4))
    def test_fixed_control(self):
        c=config("fine",8,"peer12")
        a=simulate(c,123,40,1,verify=True,world_class=OLD["peer12"])
        b=simulate(c,123,40,1,verify=True,world_class=CLASSES["peer12"])
        self.assertEqual(a["founders"],b["founders"])
        for x,y in zip(a["history"],b["history"]):
            self.assertEqual(x,{k:y[k] for k in x})
    def test_adaptive(self):
        for p in ADAPTIVE:
            c=config("fine",8,p)
            a=simulate(c,123,40,1,verify=True,world_class=CLASSES[p])
            z=a["history"][-1]
            self.assertGreater(z["scope_slots"],0)
            self.assertGreaterEqual(z["scope_probes"],z["scope_slots"])
if __name__=="__main__":unittest.main()
