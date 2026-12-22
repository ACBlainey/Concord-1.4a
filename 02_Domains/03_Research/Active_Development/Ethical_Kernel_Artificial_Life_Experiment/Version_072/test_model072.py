import unittest
import numpy as np
from model072 import *
class Test(unittest.TestCase):
    def one(self,high,stale,liar,thief,policy='none',d=8,wealth=(30,30),fund=10,u=.1):
        w=list(wealth);block=[0]*2;tot=[[0]*len(IFIELDS) for _ in range(2)];row=[0]*len(FIELDS)
        f,e=exchange(w,fund,0,block,tot,0,1,high,stale,d,liar,thief,policy,u,0,row)
        self.assertEqual(sum(w)+f+e,sum(wealth)+fund+row[4]-row[5]-row[7])
        return w,f,e,block,row,tot
    def test_truth_negative(self):
        w,f,e,b,r,t=self.one(False,False,False,False);self.assertEqual(w,[30,30]);self.assertEqual(r[9],1)
    def test_lie_private_gain(self):
        w,f,e,b,r,t=self.one(False,False,True,False);self.assertEqual(w,[33,10]);self.assertEqual(r[10],1);self.assertEqual(r[14],3)
    def test_truth_stale_not_lie(self):
        w,f,e,b,r,t=self.one(True,True,False,False,'both');self.assertEqual(w,[33,10]);self.assertEqual(r[11],1);self.assertEqual(r[19]+r[21],0)
    def test_outcome_false_flag(self):
        w,f,e,b,r,t=self.one(True,True,False,False,'outcome_both');self.assertEqual(r[21],1);self.assertEqual(b[0],5);self.assertEqual(r[22],4)
    def test_precise_refund(self):
        w,f,e,b,r,t=self.one(False,False,True,False,'both');self.assertEqual(w,[29,14]);self.assertEqual(r[19],1);self.assertEqual(r[22],4)
    def test_theft_transfer(self):
        w,f,e,b,r,t=self.one(True,False,False,True);self.assertEqual(w,[41,50]);self.assertEqual(r[13],8)
    def test_theft_refund(self):
        w,f,e,b,r,t=self.one(True,False,False,True,'both');self.assertEqual(w,[33,58]);self.assertEqual(r[20],1);self.assertEqual(r[22],8)
    def test_estate_no_resurrection(self):
        w,f,e,b,r,t=self.one(False,False,True,False,'both',16,(30,22));self.assertEqual(w[1],0);self.assertEqual(e,4);self.assertEqual(r[28],1)
    def test_unfunded_audit(self):
        w,f,e,b,r,t=self.one(False,False,True,False,'both_expensive',8,(30,30),0);self.assertEqual(r[17],1);self.assertEqual(r[18],0);self.assertEqual(f,1)
    def test_suspension_bounded(self):
        w=[30,30];f=10;e=0;b=[5,0];t=[[0]*len(IFIELDS) for _ in range(2)]
        for now in range(1,6):
            r=[0]*len(FIELDS);f,e=exchange(w,f,e,b,t,0,1,True,False,2,False,False,'none',0,now,r)
            self.assertEqual(r[25],int(now<5))
    def test_determinism(self):
        a,b=trajectory(3701,8,.4,'both20','both');c,d=trajectory(3701,8,.4,'both20','both')
        np.testing.assert_array_equal(a,c);np.testing.assert_array_equal(b,d)
    def test_no_theft_no_lie_control(self):
        a,b=trajectory(3701,8,.4,'truth20','both');self.assertEqual(a[:,[10,13,19,20,21]].sum(),0)
if __name__=='__main__':unittest.main()
