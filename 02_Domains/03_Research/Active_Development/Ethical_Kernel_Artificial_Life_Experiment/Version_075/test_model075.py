import unittest
from model075 import *
def row(A=0,C=0,harvest=0,travel=0,maint=0):
    r=[0]*len(FIELDS)
    r[18]=A;r[20]=C;r[4]=harvest;r[5]=travel;r[6]=maint
    return r
class TestModel(unittest.TestCase):
    def test_cold_start(self):
        self.assertEqual(decision('reserve_aid_adapt_peer',[])[:3],(64,.35,0))
    def test_shortfall(self):
        self.assertEqual(decision('reserve_aid',[row(harvest=20,travel=10,maint=11)])[0],128)
    def test_recovery(self):
        self.assertEqual(decision('reserve_aid',[row(harvest=20,travel=10,maint=10)])[0],32)
    def test_low_risk(self):
        self.assertEqual(decision('aid_adapt_institution',[row(A=10)])[:3],(32,.15,0))
    def test_high_risk(self):
        self.assertEqual(decision('aid_adapt_institution',[row(A=10,C=1)])[:3],(32,.75,2))
    def test_insufficient_evidence(self):
        self.assertEqual(decision('aid_adapt_peer',[row(A=4)])[1],.35)
    def test_two_confirmations(self):
        self.assertEqual(decision('aid_adapt_peer',[row(A=40,C=2)])[1],.75)
    def test_confirmation_expires(self):
        self.assertEqual(decision('aid_adapt_peer',[row(A=10,C=2)]+[row(A=2)]*5)[1],.15)
    def test_production_window(self):
        self.assertEqual(decision('reserve_aid',[row(harvest=1000)]+[row(maint=1)]*4)[0],128)
    def test_schedule(self):
        self.assertEqual(schedule('distance_shock'),[(8,.4)]*16+[(16,.4)]*16+[(8,.4)]*16)
    def test_shift(self):
        r,i,x,y,z,k,u=trajectory(4301,'D8_stress','shift20','aid_adapt_peer')
        self.assertEqual(x[:16,2].sum(),0); self.assertTrue(np.all(u[:16,9]==0)); self.assertTrue(np.all(u[16:,9]==2))
    def test_no_future(self):
        first=trajectory(4301,constant_schedule(8,0.),'truth','reserve_aid_adapt_institution')
        alt=trajectory(4301,constant_schedule(8,0.)[:16]+constant_schedule(16,.4)[16:],'truth','reserve_aid_adapt_institution')
        for n in (0,2,4,6):np.testing.assert_array_equal(first[n][:16],alt[n][:16])
    def test_floors(self):
        r,i,x,y,z,k,u=trajectory(4301,'distance_shock','need20','reserve_aid_adapt_institution')
        prev=np.r_[240,r[:-1,2]]
        self.assertTrue(np.all(x[:,12]<=np.maximum(0,prev-u[:,2]-z[:,0]-z[:,2])))
    def test_replay(self):
        for a,b in zip(trajectory(4301,'drift_shock','fixed20','reserve_aid_adapt_institution'),trajectory(4301,'drift_shock','fixed20','reserve_aid_adapt_institution')):np.testing.assert_array_equal(a,b)
if __name__=='__main__':unittest.main()
