import unittest
from model073 import *
class Test(unittest.TestCase):
    def test_equivalence_nonbinding(self):
        for recipient,donor in [(8,50),(12,40),(15,24)]:
            a=direct_amount(recipient,donor,48,16);b=take_amount(recipient,donor,48,16)
            self.assertEqual(a,b)
            self.assertEqual((recipient+a,donor-a),(recipient+b,donor-b))
    def test_binding_donor_floor(self):
        self.assertEqual(direct_amount(8,19,48,16),3)
        self.assertEqual(take_amount(8,19,48,16),8)
    def test_no_need(self):
        self.assertEqual(direct_amount(17,50,48,16),0)
        self.assertEqual(take_amount(17,50,48,16),0)
        self.assertEqual(take_amount(17,50,48,16,fixed=True),8)
    def test_aid_no_harm_to_donor_floor(self):
        self.assertEqual(direct_amount(8,15,48,16),0)
    def test_pool_floor_and_no_resurrection(self):
        w=[1,5,0];y=[[0]*len(YFIELDS) for _ in w];x=[0]*len(XFIELDS)
        f=pool(w,40,16,[0,1,2],y,x)
        self.assertEqual(w,[7,7,0]);self.assertEqual(f,32);self.assertEqual(x[12],8)
    def test_pool_below_floor(self):
        w=[1,5];y=[[0]*len(YFIELDS) for _ in w];x=[0]*len(XFIELDS)
        self.assertEqual(pool(w,20,16,[0,1],y,x),20);self.assertEqual(w,[1,5])
    def test_pool_cap(self):
        w=[1,10];y=[[0]*len(YFIELDS) for _ in w];x=[0]*len(XFIELDS)
        f=pool(w,100,16,[0,1],y,x)
        self.assertEqual(w,[9,16]);self.assertEqual(f,86)
    def test_determinism(self):
        a=trajectory(3901,8,.4,16,'pool_then_need20','both')
        b=trajectory(3901,8,.4,16,'pool_then_need20','both')
        for x,y in zip(a,b):np.testing.assert_array_equal(x,y)
    def test_grant_not_theft(self):
        a,b,x,y=trajectory(3901,8,.4,16,'aid100','both')
        self.assertEqual(a[:,FIELDS.index('theft_units')].sum(),0)
        self.assertEqual(a[:,FIELDS.index('suspensions')].sum(),0)
    def test_only_needy_steal(self):
        a,b,x,y=trajectory(3901,8,.4,16,'need100','none')
        self.assertEqual(x[:,XFIELDS.index('theft_above_events')].sum(),0)
    def test_paired_opportunities(self):
        a=trajectory(3901,8,.4,16,'truth','none');b=trajectory(3901,8,.4,16,'fixed20','none')
        self.assertEqual(a[0].shape,b[0].shape)
if __name__=='__main__':unittest.main()
