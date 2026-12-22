import unittest,itertools
from model077 import *
class TestModel(unittest.TestCase):
    def test_augment(self):
        a,n=willing_match([0,1],[10,11],[2,25],{10:30,11:2},[10,11],set())
        self.assertEqual(n,2);self.assertEqual(a,{0:11,1:10})
    def test_no_willing(self):
        a,n=willing_match([0,1],[10,11],[25,25],{10:2,11:2},[10,11],set())
        self.assertEqual(n,0);self.assertEqual(a,{})
    def test_abstract_override(self):
        a,n=willing_match([0,1],[10,11],[25,25],{10:2,11:30},[10,11],{0,1})
        self.assertEqual(n,1);self.assertEqual(len(a),2)
    def test_brute_force(self):
        g=np.random.default_rng(118)
        for length in range(1,7):
            for _ in range(50):
                orig=list(range(length));slots=[k for k in orig if g.random()<.8];buyers=[j for j in orig if g.random()<.8]
                p=g.choice([2,5,25],length).tolist();tol=g.choice([2,10,30],length).tolist()
                a,n=willing_match(slots,buyers,p,tol,orig,set())
                optimum=max(sum(k in slots and j in buyers and tol[j]>=p[k] for k,j in enumerate(perm)) for perm in itertools.permutations(orig))
                self.assertEqual(n,optimum);self.assertEqual(len(set(a.values())),len(a))
    def case(self,arm='s0_a0',b=10,paid=0):
        return trajectory(4701,'D8_stress','truth','aid_only',arm,1,6,breadth=b,paid=paid)
    def test_full_permutation(self):
        v=self.case(b=3);pairs=environment(4701)[2]
        for t in range(ROUNDS):
            for start in range(0,PAIRS,3):np.testing.assert_array_equal(np.sort(v[10][t,start:start+3]),np.sort(pairs[t,start:start+3,1]))
    def test_no_override(self):
        v=self.case();self.assertEqual(v[7][:,5].sum(),0)
    def test_paid(self):
        v=self.case(b=10,paid=1);self.assertGreater(v[9][:,13].sum(),0)
    def test_free(self):
        v=self.case();self.assertEqual(v[9][:,13].sum(),0)
    def test_no_budget(self):
        e=environment(4701);p=e[2][0];wealth=[30]*60;rec=[False]*60
        final,fund,m=coordinate(p,e[3][0],e[10][0],wealth,rec,8,e[9],set(),set(),10,1,0)
        self.assertEqual(fund,0);self.assertEqual(final,p[:,1].tolist());self.assertGreater(m[12],0)
    def test_breadth1(self):
        v=self.case(b=1);np.testing.assert_array_equal(v[10],environment(4701)[2][:,:,1]);self.assertEqual(v[9][:,9].sum(),0)
    def test_actual_execution(self):
        v=self.case('s100_a100',30);np.testing.assert_array_equal(v[9][:,5]+v[9][:,6],v[7][:,8]);np.testing.assert_array_equal(v[9][:,6],v[7][:,5])
    def test_replay(self):
        for a,b in zip(self.case('s20_a20',30,1),self.case('s20_a20',30,1)):np.testing.assert_array_equal(a,b)
    def test_no_future_draws(self):
        e=list(environment(4701));e2=list(e);e2[4]=e[4].copy();e2[4][0]=1-e[4][0];e2[11]=e[11].copy();e2[11][0]=1-e[11][0]
        a=trajectory(4701,'D8_stress','truth','aid_only','s0_a0',1,6,e,breadth=30)
        b=trajectory(4701,'D8_stress','truth','aid_only','s0_a0',1,6,e2,breadth=30)
        np.testing.assert_array_equal(a[10][0],b[10][0]);np.testing.assert_array_equal(a[9][0],b[9][0])
if __name__=='__main__':unittest.main()
