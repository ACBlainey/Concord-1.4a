import unittest
import numpy as np
import model078_reference as old
from model079 import *
class TestDial(unittest.TestCase):
    def test_micro_dial(self):
        hist=[0]*40
        r=filter_offers([1]*PAIRS,[.1]*PAIRS,list(range(PAIRS)),set(),1,16,0,hist,[.0009,.001]+[.8]*(PAIRS-2),'probe0.1')
        self.assertEqual(sum(r[0]),1)
        self.assertEqual(r[1][:2],[4,5])
    def test_extremes(self):
        a=run(5101,'early',0,0)
        b=old.trajectory(5101,'D16_recovery','truth','aid_only','s0_a0',breadth=30,gate='hard')
        for x,y in zip(a,b):np.testing.assert_array_equal(x,y)
        self.assertFalse(a[-1].any())
        a=run(5101,'early',0,100)
        b=old.trajectory(5101,'D16_recovery','truth','aid_only','s0_a0',breadth=30,gate='none')
        for i,(x,y) in enumerate(zip(a,b)):
            if i!=11:np.testing.assert_array_equal(x,y)
        np.testing.assert_array_equal(a[11][:,8],b[11][:,11])
    def test_consent(self):
        for paid in (0,1):
            for q in (.25,10,100):
                a=run(5102,'late',paid,q)
                self.assertFalse(a[7][:,5].any())
                self.assertFalse(np.any((a[13]>0)&(a[12]==0)))
    def test_future_independence(self):
        e=environment(5103);f=list(e);f[4]=e[4].copy();f[4][0]=1-e[4][0]
        a=run(5103,'early',0,.5,e);b=run(5103,'early',0,.5,f)
        np.testing.assert_array_equal(a[10][0],b[10][0]);np.testing.assert_array_equal(a[12][0],b[12][0])
    def test_replay(self):
        for a,b in zip(run(5104,'late',1,7.5),run(5104,'late',1,7.5)):np.testing.assert_array_equal(a,b)
if __name__=='__main__': unittest.main()
