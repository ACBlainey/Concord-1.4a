import unittest
import numpy as np
from model070 import *
class Test(unittest.TestCase):
    def test_no_costless_birth(self):
        x,f,r,b=succeed([11]*N,0,0,list(range(N)),list(range(N)),4,True,True)
        self.assertEqual(sum(x),0);self.assertEqual(r,1320);self.assertEqual(b[6],0)
    def test_exact_birth(self):
        x,f,r,b=succeed([12]*N,0,0,list(range(N)),list(range(N)),4,True,True)
        self.assertEqual(x,[8]*N);self.assertEqual(r,0);self.assertEqual(b[7],480)
    def test_full_transfer(self):
        x,f,r,b=succeed([20]*N,25,100,list(range(N)),list(range(N)),4,True,True)
        self.assertEqual(x,[16]*N);self.assertEqual(f,25);self.assertEqual(r,100)
    def test_limited_transfer(self):
        x,f,r,b=succeed([20]*N,25,100,list(range(N)),list(range(N)),4,False,False)
        self.assertEqual(x,[8]*N);self.assertEqual(f,0);self.assertEqual(r,1085)
    def test_second_child(self):
        x,f,r,b=succeed([31]+[0]*119,0,0,list(range(N)),list(range(N)),4,True,True)
        self.assertEqual(x[:3],[12,11,0]);self.assertEqual(b[6],2)
    def test_capacity_and_first_pass(self):
        x,f,r,b=succeed([100]*N,0,0,list(range(N)),list(range(N)),4,True,True)
        self.assertEqual(b[6],120);self.assertEqual(b[-1],120)
    def test_wealth_locked_without_children(self):
        x,f,r,b=succeed([11]+[0]*119,32,0,list(range(N)),list(range(N)),4,True,True)
        self.assertEqual(x,[0]*N);self.assertEqual(f,32);self.assertEqual(r,11)
    def test_initial_prefix_independent_of_transmission(self):
        a,b=trajectory(3301,'mixed',.3,2,4,'invest_far',True,True)
        c,d=trajectory(3301,'mixed',.3,2,12,'invest_far',False,False)
        np.testing.assert_array_equal(a[:LENGTH],c[:LENGTH])
    def test_deterministic(self):
        a,b=trajectory(3301,'mixed',.3,2,4,'invest_far',True,True)
        c,d=trajectory(3301,'mixed',.3,2,4,'invest_far',True,True)
        np.testing.assert_array_equal(a,c);np.testing.assert_array_equal(b,d)
    def test_matched_opportunities(self):
        a,b=trajectory(3301,'mixed',.3,2,4,'invest_far',True,True)
        c,d=trajectory(3301,'mixed',.3,2,4,'initial_only',False,False)
        np.testing.assert_array_equal(a[:,-3:],c[:,-3:])
if __name__=='__main__':unittest.main()
