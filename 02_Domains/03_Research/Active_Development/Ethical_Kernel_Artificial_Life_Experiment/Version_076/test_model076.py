import unittest
from model076 import *
class TestModel(unittest.TestCase):
    def run_case(self,arm,c=1,L=6):
        return trajectory(4501,'D8_stress','truth','aid_only',arm,c,L)
    def test_guarded(self):
        self.assertEqual(offer(True,False,False,10,False),(True,5,True,'willing'))
    def test_guarded_refusal(self):
        self.assertEqual(offer(True,False,False,2,False),(True,5,False,'honored'))
    def test_residual_risk_authored(self):
        self.assertEqual(offer(True,True,False,30,False),(False,25,True,'willing'))
    def test_override(self):
        self.assertEqual(offer(True,True,True,10,False),(False,25,False,'overridden'))
    def test_ban(self):
        self.assertEqual(offer(True,False,True,30,True),(True,5,True,'banned'))
    def test_low(self):
        self.assertEqual(offer(False,True,True,2,True),(False,2,True,'willing'))
    def test_risk_off(self):
        v=self.run_case('risk_off')
        self.assertFalse(v[7].any());self.assertFalse(v[8].any())
    def test_consent(self):
        h=self.run_case('s100_a0')[7]
        self.assertEqual(h[:,5].sum(),0);self.assertGreater(h[:,4].sum(),0)
    def test_safeguards(self):
        h=self.run_case('s0_a100',3)[7]
        self.assertEqual(h[:,10].sum(),0);self.assertEqual(h[:,17].sum(),0);self.assertEqual(h[:,21].sum(),3*h[:,9].sum())
    def test_lapses(self):
        h=self.run_case('s100_a100')[7]
        self.assertEqual(h[:,21].sum(),0);self.assertGreater(h[:,17].sum(),0);self.assertGreater(h[:,5].sum(),0)
    def test_banned(self):
        h=self.run_case('blanket_high_ban')[7]
        self.assertGreater(h[:,6].sum(),0);self.assertEqual(h[:,9:11].sum(),0);self.assertEqual(h[:,5].sum(),0)
    def test_maintenance(self):
        h=self.run_case('s100_a100')[7]
        self.assertTrue(np.array_equal(h[:,22],h[:,25]))
    def test_replay(self):
        for a,b in zip(self.run_case('s20_a20'),self.run_case('s20_a20')):np.testing.assert_array_equal(a,b)
    def test_tolerances(self):
        ts=environment(4501)[9]
        self.assertEqual([int((ts==v).sum()) for v in (2,10,30)],[20,20,20])
if __name__=='__main__':unittest.main()
