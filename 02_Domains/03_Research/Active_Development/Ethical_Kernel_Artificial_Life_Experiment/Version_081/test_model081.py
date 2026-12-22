import unittest
import numpy as np
import model080_reference as old
from model081 import *
class Tests(unittest.TestCase):
    def test_bridge(self):
        for p,q in [('hard','probe0'),('trip3','probe3'),('trip15','probe15'),('trip_adapt','adaptive_3_30_1')]:
            for a,b in zip(run(5501,'pulse',1,p),old.run(5501,'pulse',1,q)):np.testing.assert_array_equal(a,b)
    def test_reserve(self):
        a=run(5501,'early',0,'reserve96')
        self.assertTrue(np.all(a[-2][:,1]==96));self.assertFalse(a[-2][:,4].any())
    def test_fixed_sensor_sham_same_cost(self):
        a=run(5501,'early',0,'low3');b=run(5501,'early',0,'sham_low3')
        # Alive condition can differ; verify first round same.
        np.testing.assert_array_equal(a[-1][0],b[-1][0])
        self.assertEqual(a[-2][0,4],b[-2][0,4])
    def test_calibration(self):
        h=[(1,20)]*40
        a=filter_offers([1]*PAIRS,[.1]*PAIRS,list(range(PAIRS)),set(),1,16,0,h,[0]*PAIRS,'hard')
        self.assertTrue(all(a[0]))
        a=filter_offers([1]*PAIRS,[.1]*PAIRS,list(range(PAIRS)),set(),1,16,0,[(0,20)]*40,[0]*PAIRS,'hard')
        self.assertFalse(any(a[0]))
    def test_trigger_future_only(self):
        e=tuple(np.zeros((ROUNDS,PAIRS)) for _ in range(3))
        # True=0, flipped error gives positive report; closed gate -> trigger next round.
        s=Sensor('mixed3',5501,e);r,_,_=s.observe(0,1,.4,0,[])
        self.assertEqual((r[11],r[16]),(0,1))
        r,_,_=s.observe(1,1,.4,0,[]);self.assertEqual((r[11],r[13],r[14]),(1,5,4))
    def test_funding(self):
        a=run(5502,'early',0,'high10')
        r=a[-2];self.assertTrue(np.all(r[:,0]-r[:,1]==r[:,4]));self.assertTrue(np.all(r[:,1]>=0));self.assertLessEqual(r[:,4].sum(),96)
    def test_no_alive(self):
        s=Sensor('low100',5501);r,x,y=s.observe(0,0,.4,1,[]);self.assertFalse(r[2]);self.assertFalse(any(x));self.assertFalse(y)
    def test_no_same_round_leak(self):
        e=list(sensor_environment(5501));f=[x.copy() for x in e];f[1][0]=1-f[1][0]
        a=run(5501,'early',0,'low100',senv=e);b=run(5501,'early',0,'low100',senv=f)
        np.testing.assert_array_equal(a[12][0],b[12][0]);np.testing.assert_array_equal(a[10][0],b[10][0])
if __name__=='__main__':unittest.main()
