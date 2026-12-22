import unittest
from model078 import *
class TestModel(unittest.TestCase):
    def filter(self,d,hist,gate,paid=0,pu=.2):
        return filter_offers([1]*PAIRS,[.1]*PAIRS,list(range(PAIRS)),set(),1,d,paid,hist,[pu]*PAIRS,gate)
    def test_cold_start(self):
        self.assertTrue(all(self.filter(16,[0]*7,'hard')[0]))
    def test_hard_gate(self):
        self.assertFalse(any(self.filter(16,[0]*40,'hard')[0]))
    def test_positive(self):
        self.assertTrue(all(self.filter(16,[1]*40,'hard')[0]))
    def test_sampling(self):
        self.assertFalse(any(self.filter(16,[0]*40,'probe15')[0]))
        self.assertTrue(all(self.filter(16,[0]*40,'probe30')[0]))
    def test_allowance(self):
        # p=0.75 -> 36 expected; 2*16+1+3=36, strict >0.
        hist=[1]*31+[0]*9
        self.assertTrue(all(self.filter(16,hist,'hard',0)[0]))
        self.assertFalse(any(self.filter(16,hist,'hard',1)[0]))
    def test_future_independence(self):
        e=list(environment(4901));f=list(e);f[4]=e[4].copy();f[4][0]=1-e[4][0];f[11]=e[11].copy();f[11][0]=1-e[11][0]
        a=trajectory(4901,'D16_recovery','truth','aid_only','s0_a0',env=e,breadth=30,gate='probe15')
        b=trajectory(4901,'D16_recovery','truth','aid_only','s0_a0',env=f,breadth=30,gate='probe15')
        np.testing.assert_array_equal(a[10][0],b[10][0]);np.testing.assert_array_equal(a[12][0],b[12][0])
    def test_blind_no_pref_leak(self):
        e=environment(4901);p=e[2][0];w=[30]*N;rec=[False]*N
        a=coordinate(p,e[3][0],e[10][0],w,rec,8,[2]*N,set(),set(),30,1,240,'blind')
        b=coordinate(p,e[3][0],e[10][0],w,rec,8,[30]*N,set(),set(),30,1,240,'blind')
        self.assertEqual(a[0],b[0]);self.assertEqual(a[1],b[1]);self.assertEqual(a[3],b[3])
    def test_aware_preference(self):
        e=environment(4901);p=e[2][0];w=[30]*N;rec=[False]*N
        a=coordinate(p,e[3][0],e[10][0],w,rec,8,e[9],set(),set(),30,0,240,'aware')
        self.assertEqual(a[2][6],0);self.assertGreaterEqual(a[2][5],a[2][2])
    def test_blind_respect(self):
        r=trajectory(4901,'D8_stress','truth','aid_only','s0_a0',breadth=30,paid=1,visibility='blind',gate='probe15')
        self.assertEqual(r[7][:,5].sum(),0);self.assertTrue(np.all(r[11][:,16]>=r[9][:,9]))
    def test_blind_cost(self):
        r=trajectory(4901,'D8_stress','truth','aid_only','s0_a0',breadth=30,paid=1,visibility='blind')
        np.testing.assert_array_equal(r[9][:,13],r[9][:,11]+2*r[11][:,16])
    def test_gate_exec(self):
        r=trajectory(4901,'D16_recovery','truth','aid_only','s0_a0',breadth=30,gate='hard')
        self.assertFalse(np.any((r[13]>0)&(r[12]==0)))
    def test_replay(self):
        for a,b in zip(trajectory(4901,'D16_recovery','truth','aid_only','s0_a100',breadth=30,gate='probe30'),trajectory(4901,'D16_recovery','truth','aid_only','s0_a100',breadth=30,gate='probe30')):np.testing.assert_array_equal(a,b)
if __name__=='__main__':unittest.main()
