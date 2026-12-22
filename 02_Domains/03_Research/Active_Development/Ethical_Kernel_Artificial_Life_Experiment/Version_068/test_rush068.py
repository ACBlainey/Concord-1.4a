import unittest
from rush068 import *
import rush067_reference as old
def trial(c=0,d=16,src="mismatch",external=0,scout=False,ledger=False,rule="timeless",E=20):
    s,w,t=simulate(c,d,src,external,scout,ledger,rule,np.full(N,E),np.zeros(N,dtype=int))
    return dict(zip(SUMMARY_FIELDS,s)),np.array(w),np.array(t)
class Tests(unittest.TestCase):
    def test_baseline_reference(self):
        inp=seed_inputs(2501)
        for c,src in ((0,"false_high"),(240,"reversed"),(1600,"reversed")):
            s,w,t=simulate(c,16,"mismatch",0,False,False,"timeless",*inp)
            a,b,v=old.simulate(c,16,src,0,"all_fast","timeless",*inp)
            self.assertEqual(s[:len(a)],a);self.assertEqual(w,b);self.assertTrue(np.array_equal(np.array(t)[:101,:len(old.TRACE_FIELDS)],v))
    def test_empty_site_verified(self):
        z,w,t=trial(scout=True)
        self.assertEqual(z["scout_observed_stock"],0);self.assertEqual(z["departures"],0);self.assertEqual(z["deaths"],0)
        self.assertEqual(z["wait_total"],120*17);self.assertEqual(z["scout_delivery_tick"],17)
    def test_false_negative(self):
        a,_,_=trial(c=1600);b,_,_=trial(c=1600,scout=True)
        self.assertEqual(a["departures"],0);self.assertGreater(b["departures"],0)
    def test_scout_not_oracle(self):
        z,_,_=trial(c=240,d=16,external=8,scout=True)
        self.assertEqual(z["scout_observed_stock"],112);self.assertEqual(z["scout_observed_tick"],16)
    def test_claim_timing(self):
        self.assertEqual(claim_stock(100,[(4,1),(4,2),(5,3)],4,1),(4,96))
        self.assertEqual(claim_stock(20,[(4,1)],0,-1),(0,48))
    def test_no_claims(self):
        z,_,_=trial(ledger=False);self.assertEqual(z["ledger_blocked"],0)
    def test_claims_active(self):
        a,_,_=trial(c=240,d=2,src="truth",ledger=True)
        self.assertGreater(a["max_claim_units"],0);self.assertGreater(a["ledger_blocked"],0)
    def test_external_conservation(self):
        z,_,_=trial(c=1600,external=8,scout=True,ledger=True)
        self.assertEqual(z["end_stock"]+z["external_loss"]+z["harvest"],1600)
    def test_delay_and_reports(self):
        z,w,t=trial(c=1600,src="truth",scout=True,ledger=True)
        self.assertEqual(t[:17,2].sum(),0);self.assertEqual(t[:,22].sum(),120);self.assertEqual(z["initial_departures"],0)
    def test_seed_match(self):
        self.assertTrue(np.array_equal(seed_inputs(2501),old.seed_inputs(2501)))
if __name__=="__main__":unittest.main()
