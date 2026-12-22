import unittest
from model074 import *
class TestModel(unittest.TestCase):
    def run_case(self,mode,policy,seed=4101,d=8,drift=.4):
        return trajectory(seed,d,drift,mode,policy)
    def test_no_institution_cost_none(self):
        r,i,x,y,z,k=self.run_case('need20','none')
        self.assertFalse(z[:,:15].any())
    def test_no_theft_truth(self):
        for policy in POLICIES:
            r,i,x,y,z,k=self.run_case('truth',policy)
            self.assertEqual(x[:,2].sum(),0);self.assertEqual(z[:,4].sum(),0)
    def test_aid_accounting(self):
        r,i,x,y,z,k=self.run_case('need20','aid_only')
        self.assertGreater(x[:,12].sum(),0);self.assertTrue(np.array_equal(z[:,2],(x[:,12]>0).astype(int)))
    def test_expensive_admin(self):
        r,i,x,y,z,k=self.run_case('need100','aid_heavy')
        self.assertTrue(np.array_equal(z[:,2],4*(x[:,12]>0)))
    def test_custody(self):
        r,i,x,y,z,k=self.run_case('fixed20','institution_low',d=2,drift=0.)
        self.assertGreater(z[:,7].sum(),0)
        self.assertEqual(z[:,6].sum()-z[:,10].sum()-z[:,11].sum(),z[-1,12])
        self.assertEqual(k[:,2].sum(),z[:,9].sum());self.assertEqual(k[:,0].sum(),z[:,10].sum())
    def test_high_care(self):
        r,i,x,y,z,k=self.run_case('fixed20','institution_high',d=2,drift=0.)
        self.assertTrue(np.array_equal(z[:,11],3*z[:,10]))
    def test_interception(self):
        r,i,x,y,z,k=self.run_case('fixed20','institution_low',d=2,drift=0.)
        self.assertGreater(z[:,16].sum(),0);self.assertTrue(np.array_equal(z[:,15],z[:,16]+x[:,2]))
    def test_audit_funding(self):
        r,i,x,y,z,k=self.run_case('fixed20','institution_high')
        self.assertTrue(np.array_equal(r[:,7],4*r[:,18]))
    def test_replay(self):
        for a,b in zip(self.run_case('need20','aid_institution_low'),self.run_case('need20','aid_institution_low')):np.testing.assert_array_equal(a,b)
    def test_pool_floor(self):
        r,i,x,y,z,k=self.run_case('need100','aid_institution_high')
        prev=np.r_[240,r[:-1,2]]
        self.assertTrue(np.all(x[:,12]<=np.maximum(0,prev-32-z[:,0]-z[:,2])))
if __name__=='__main__':unittest.main()
