import unittest
import numpy as np
from model069 import *
class TestModel(unittest.TestCase):
    def test_empty_no_report(self):
        w=[20]*N; r,g=physical(w,[0]*N,list(range(N)),0,16,True,0,False,False,False)
        self.assertEqual(r[0],N); self.assertEqual(r[1],N)
    def test_verified_empty(self):
        w=[20]*N;r,g=physical(w,[0]*N,list(range(N)),0,16,True,0,True,True,True)
        self.assertEqual(r[0],0);self.assertEqual(w,[20]*N)
    def test_scout_false_negative(self):
        w=[42]*N;r,g=physical(w,[0]*N,list(range(N)),1600,16,True,0,True,True,True)
        self.assertGreater(r[0],0);self.assertEqual(r[1],0)
    def test_no_credit(self):
        w=[20]*N;bank,r=cycle(w,[0]*N,list(range(N)),31,0,16,True,0,0,'invest_far')
        self.assertEqual(r[FIELDS.index('funded')],0);self.assertEqual(bank,31)
    def test_fee_once(self):
        w=[20]*N;bank,r=cycle(w,[0]*N,list(range(N)),32,0,16,True,0,0,'invest_far')
        self.assertEqual(r[FIELDS.index('fee')],32); self.assertEqual(bank,0);self.assertEqual(sum(w),2400)
    def test_wealth_and_death(self):
        w=[1]*N;bank,r=cycle(w,[0]*N,list(range(N)),0,0,2,False,0,2,'passive')
        self.assertEqual(bank,0);self.assertEqual(r[:3],(0,0,N));self.assertEqual(sum(w),0)
    def test_contribution_positive(self):
        w=[42]*N;bank,r=cycle(w,[0]*N,list(range(N)),0,1600,2,False,0,2,'passive')
        self.assertGreater(bank,0);self.assertEqual(sum(w)+bank,r[FIELDS.index('wealth')])
    def test_deterministic(self):
        a=trajectory(3101,'mixed',.3,2,8,'invest_far')
        b=trajectory(3101,'mixed',.3,2,8,'invest_far')
        np.testing.assert_array_equal(a,b)
    def test_matched_inputs(self):
        a=trajectory(3101,'mixed',.6,0,8,'initial_only')
        b=trajectory(3101,'mixed',.6,0,8,'invest_far')
        np.testing.assert_array_equal(a[:,-3:],b[:,-3:])
if __name__=='__main__':unittest.main()
