import unittest
from expedition066 import *
class Tests(unittest.TestCase):
    def test_age_separation(self):
        self.assertIsNone(forecast(64,52,30,3,.12,.08,"expire"))
        self.assertAlmostEqual(forecast(64,52,30,3,.12,.08,"split"),38.4)
        self.assertGreater(forecast(64,52,30,3,.015,.010,"aged"),38.4)
        self.assertEqual(forecast(64,52,30,3,.015,.010,"stale"),52.)
    def test_expiry_boundary(self):
        self.assertEqual(forecast(16,3,20,3,.015,.010,"expire"),forecast(16,3,20,3,.015,.010,"split"))
        self.assertIsNone(forecast(16,3,21,3,.015,.010,"expire"))
    def test_forecast_direction(self):
        c=96;d=15
        self.assertLess(forecast(c,77,30,d,.12,.08,"aged"),77)
        self.assertGreater(forecast(c,19,30,d,.12,.08,"aged"),19)
    def test_roundtrip_constraint(self):
        self.assertEqual(choose(96,96,6,12,.12,.08),(0,0.))
        h,net=choose(96,96,15,48,.12,.08)
        self.assertGreater(h,0);self.assertLessEqual(2*15+h,48);self.assertGreater(net,0)
    def test_cost_and_quantity(self):
        self.assertEqual(choose(8,8,15,48,0,0),(0,0.))
        self.assertEqual(choose(96,96,3,12,0,0),(6,21.))
    def test_recovery_loss(self):
        state=np.array([[1,0,1,0]],bool)
        self.assertTrue(np.array_equal(transition(state,np.array([[.001,.001,.99,.99]]),.12,.08),[[False,True,True,False]]))
    def test_prefix_conservation(self):
        state=np.array([[True]*8],bool);draws=np.ones((1,100,8),float)
        v=prefix(draws,state,5,3,0,0)
        self.assertEqual(v[0,:4].tolist(),[0,6,8,8])
        self.assertTrue(np.all(v<=8))
    def test_carry(self):
        state=np.ones((2,96),bool);draws=np.zeros((2,100,96),float)
        v=prefix(draws,state,5,3,1,0)
        self.assertEqual(v[0,-1],96)
    def test_perfect_no_turnover(self):
        c=32;state=np.ones((2,c),bool);draws=np.ones((2,100,c),float)
        v=prefix(draws,state,5,3,0,0)
        h,net=choose(c,c,3,48,0,0)
        self.assertAlmostEqual(v[0,h]-2*3-h-3,net)
if __name__=="__main__":unittest.main()
