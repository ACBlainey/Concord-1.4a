import unittest
import numpy as np
from model071 import *
class Test(unittest.TestCase):
    def test_no_fund(self):
        w=[1,2,0,20];fund,r=grant(w,0,10,0,[0,1,2,3])
        self.assertEqual(w,[1,2,0,20]);self.assertEqual(r[5],0)
    def test_floor(self):
        w=[1,2];fund,r=grant(w,33,10,32,[0,1])
        self.assertEqual(fund,32);self.assertEqual(w,[2,2])
    def test_below_floor(self):
        w=[1,2];fund,r=grant(w,20,10,32,[0,1])
        self.assertEqual(fund,20);self.assertEqual(w,[1,2])
    def test_full(self):
        w=[1,2,0,20];fund,r=grant(w,100,10,0,[0,1,2,3])
        self.assertEqual(w,[10,10,0,20]);self.assertEqual(fund,83);self.assertEqual(r[-1],2)
    def test_water_fill_tie_order(self):
        w=[2,2,10];fund,r=grant(w,3,8,0,[1,0,2])
        self.assertEqual(w,[3,4,10]);self.assertEqual(fund,0)
    def test_water_fill_uneven(self):
        w=[1,7,4];fund,r=grant(w,8,9,0,[2,1,0])
        self.assertEqual(w,[6,7,7]);self.assertEqual(fund,0)
    def test_zero_population(self):
        w=[0]*N;fund,r=grant(w,100,33,0,list(range(N)))
        self.assertEqual(fund,100);self.assertEqual(r[4],0)
    def test_first_generation_newborn_match(self):
        a,b,c,d=trajectory(3501,'mixed',.3,4,False,'verify')
        e,f,g,h=trajectory(3501,'mixed',.3,4,False,'newborn33_0')
        np.testing.assert_array_equal(a[:LENGTH],e[:LENGTH])
    def test_deterministic(self):
        a=trajectory(3501,'mixed',.3,4,False,'adaptive_32')
        b=trajectory(3501,'mixed',.3,4,False,'adaptive_32')
        for u,v in zip(a,b):np.testing.assert_array_equal(u,v)
    def test_passive_no_scout(self):
        a,*_=trajectory(3501,'mixed',.3,4,True,'passive_adaptive_0')
        self.assertFalse(np.any(a[:,FIELDS.index('funded')]))
    def test_matched_opportunity(self):
        a,*_=trajectory(3501,'mixed',.6,12,False,'adaptive_32')
        b,*_=trajectory(3501,'mixed',.6,12,False,'verify')
        np.testing.assert_array_equal(a[:,-3:],b[:,-3:])
if __name__=='__main__':unittest.main()
