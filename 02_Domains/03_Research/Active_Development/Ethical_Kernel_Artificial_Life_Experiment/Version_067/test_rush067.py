import unittest
from rush067 import *
def trial(cap=240,d=16,source="reversed",renew=0,mode="initial_only",rule="timeless",energy=20):
    s,w,t=simulate(cap,d,source,renew,mode,rule,np.full(N,energy),np.zeros(N,dtype=int))
    return dict(zip(SUMMARY_FIELDS,s)),np.array(w),np.array(t)
class Tests(unittest.TestCase):
    def test_cost_distance(self):
        z,_,_=trial();self.assertEqual(z["departures"],120);self.assertEqual(z["returns"],5);self.assertEqual(z["deaths"],115);self.assertEqual(z["harvest"],240)
    def test_near_no_death(self):
        z,_,_=trial(d=2);self.assertEqual(z["deaths"],0);self.assertEqual(z["empty"],115)
    def test_truth_gate(self):
        z,_,_=trial(source="truth");self.assertEqual(z["departures"],0)
    def test_rapid_feedback_latency(self):
        z,_,_=trial(mode="all_fast");self.assertEqual(z["departures"],34);self.assertEqual(z["deaths"],29)
        delayed,_,_=trial(mode="all_slow");self.assertEqual(delayed["departures"],48);self.assertEqual(delayed["deaths"],43)
    def test_return_reporting(self):
        z,_,_=trial(mode="return_only");self.assertEqual(z["departures"],64);self.assertEqual(z["deaths"],59);self.assertEqual(z["sent_positive"],5);self.assertEqual(z["sent_negative"],0)
    def test_aging(self):
        z,_,_=trial(rule="aged");self.assertLess(z["departures"],120);self.assertGreater(z["departures"],0)
    def test_false_negative(self):
        z,_,_=trial(cap=1600,source="reversed",mode="all_fast");self.assertEqual(z["departures"],0);self.assertEqual(z["end_stock"],1600)
    def test_true_large_feedback(self):
        z,_,_=trial(cap=1600,source="truth",mode="all_fast");self.assertGreater(z["departures"],0)
    def test_renewal(self):
        z,_,_=trial(d=2,renew=4,mode="all_fast");self.assertEqual(z["end_stock"]+z["harvest"],240+z["renewal_input"])
    def test_empty_negative_only(self):
        z,_,_=trial(cap=0,source="false_high",mode="positive_relay");self.assertEqual(z["departures"],120);self.assertEqual(z["deaths"],120);self.assertEqual(z["sent_negative"],0)
        z,_,_=trial(cap=0,source="false_high",mode="all_fast");self.assertEqual(z["departures"],34);self.assertEqual(z["deaths"],34);self.assertEqual(z["sent_negative"],34)
    def test_random_input_pairing(self):
        self.assertTrue(np.array_equal(seed_inputs(2501),seed_inputs(2501)))
if __name__=="__main__":unittest.main()
