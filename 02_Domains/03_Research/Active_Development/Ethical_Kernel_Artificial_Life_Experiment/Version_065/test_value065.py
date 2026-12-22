import unittest
from value065 import *
from run065 import config
from model import simulate
class Tests(unittest.TestCase):
    def test_select(self):
        es={1:(3,9,3,1),2:(2,9,3,1),3:(1,0,3,1),4:(1.5,8,3,1)}
        self.assertEqual(pick_low(es,10)[0],4)
        self.assertIsNone(pick_low(es,30))
    def test_decay(self):
        self.assertGreater(penalty(1,0,0),penalty(1,4,4));self.assertGreater(penalty(0,2,2),penalty(2,2,2))
    def test_bins(self):
        self.assertEqual(receipt_bin(5,3,"low"),("young","near","low"))
        self.assertEqual(receipt_bin(6,4,"mid"),("mid","middle","mid"))
        self.assertEqual(receipt_bin(13,8,"high"),("old","far","high"))
    def test_fixed(self):
        c=config("fine",8,"peer12")
        a=simulate(c,123,40,1,verify=True,world_class=OLD["peer12"])
        b=simulate(c,123,40,1,verify=True,world_class=CLASSES["peer12"])
        for x,y in zip(a["history"],b["history"]):self.assertEqual(x,{k:y[k] for k in x})
    def test_active(self):
        for p in POLICIES[1:]:
            c=config("fine",24,p)
            z=simulate(c,123,100,1,verify=True,world_class=CLASSES[p])["history"][-1]
            self.assertEqual(z["region_reports_received"],sum(z[k] for k in BIN_FIELDS if k.endswith("_n")))
            if p in ("low_send","low_both"):self.assertGreater(z["low_selected_slots"],0)
if __name__=="__main__":unittest.main()
