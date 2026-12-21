import unittest
from model import Config,simulate
from compare import config,f_signature,p_signature
from observe import ObservedWorld

class AmplitudeTests(unittest.TestCase):
    def test_bounds(self):
        for v in (-1,101,1.5,True):
            with self.assertRaises(ValueError):Config(renewal_amplitude_pct=v)
    def test_exact_default(self):
        a=Config();b=Config(renewal_amplitude_pct=100)
        self.assertEqual(a,b)
        self.assertEqual(simulate(a,1,20,verify=True),simulate(b,1,20,verify=True))
    def test_nested_exogenous_renewal(self):
        histories=[]
        for amp in (100,80,40,0):
            r=simulate(config("fine","expiry",False,"D",amp),1,80,verify=True,world_class=ObservedWorld)
            self.assertAlmostEqual(sum(x["regrowth_rate"] for x in r["history"][1:])/80,.08*amp/100)
            histories.append(r)
        for high,low in zip(histories,histories[1:]):
            self.assertEqual(f_signature(high["founders"]),f_signature(low["founders"]))
            self.assertEqual(p_signature(high),p_signature(low))
            h=high["history"];l=low["history"]
            self.assertTrue(all(x["renewal_attempts"]-w["renewal_attempts"]>=y["renewal_attempts"]-z["renewal_attempts"] for w,x,z,y in zip(h,h[1:],l,l[1:])))
        self.assertEqual(histories[-1]["history"][-1]["renewal_attempts"],0)
        self.assertGreater(histories[-1]["history"][-1]["opportunity_input"],0)

if __name__=="__main__":unittest.main()
