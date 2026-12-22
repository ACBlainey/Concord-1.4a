import unittest
import numpy as np
from model080 import *
import model079_reference as old
class Tests(unittest.TestCase):
    def test_timing(self):
        c=Controller('adaptive_1_30_1')
        q,r=c.before(0);self.assertEqual(q,1);c.after(0,r,[4],[2]);self.assertEqual(r[7],1)
        for t in range(1,5):
            q,r=c.before(t);self.assertEqual(q,30);self.assertEqual(r[0],1);c.after(t,r,[4],[2]);self.assertEqual(r[7],0)
        for t in range(5,9):
            q,r=c.before(t);self.assertEqual(r[0],2);c.after(t,r,[4],[2]);self.assertEqual(r[7],0)
        q,r=c.before(9);self.assertEqual((q,r[0]),(1,0))
    def test_two_hit_reset(self):
        c=Controller('adaptive_1_30_2')
        for t,reason,status in [(0,[4],[2]),(1,[4],[1]),(2,[2],[2]),(3,[4],[2])]:
            q,r=c.before(t);c.after(t,r,reason,status);self.assertEqual(r[7],0)
        q,r=c.before(4);c.after(4,r,[4],[2]);self.assertEqual(r[7],1)
    def test_expiry(self):
        c=Controller('adaptive_1_30_2')
        q,r=c.before(0);c.after(0,r,[4],[2])
        q,r=c.before(9);c.after(9,r,[4],[2]);self.assertEqual(r[7],0);self.assertEqual(r[8],1)
    def test_same_round(self):
        c=Controller('adaptive_3_15_2');q,r=c.before(0);c.after(0,r,[4,4],[2,2]);self.assertEqual(r[7],1)
    def test_parent(self):
        for a,b in zip(run(5301,'early',0,'probe3'),old.run(5301,'early',0,3)):np.testing.assert_array_equal(a,b)
    def test_no_override(self):
        a=run(5301,'pulse',1,'adaptive_3_30_1');self.assertFalse(a[7][:,5].any())
    def test_future_independent(self):
        e=environment(5302);f=list(e);f[4]=e[4].copy();f[4][0]=1-e[4][0]
        a=run(5302,'early',0,'adaptive_1_30_1',e);b=run(5302,'early',0,'adaptive_1_30_1',f)
        np.testing.assert_array_equal(a[10][0],b[10][0]);np.testing.assert_array_equal(a[12][0],b[12][0])
    def test_replay(self):
        for a,b in zip(run(5303,'pulse',1,'adaptive_3_30_2'),run(5303,'pulse',1,'adaptive_3_30_2')):np.testing.assert_array_equal(a,b)
if __name__=='__main__':unittest.main()
