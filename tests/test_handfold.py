import unittest
import math
from qnns.handfold import score,solve

class HandFoldTests(unittest.TestCase):
    def test_known_minima(self):
        for seq,count,energy,optimal in [('HHHH',9,-1,2),('HHPPHH',71,-2,2),('HHPHHPPH',543,-3,4),('HHPHPHPPHH',4067,-4,4)]:
            s=solve(seq)
            self.assertEqual((s['valid_walks'],s['minimum'],s['optimal_count']),(count,energy,optimal))
    def test_geometry(self):
        self.assertIsNone(score('HHHHH','LLL'))
        s=score('HHPPHH','SLLS')
        self.assertEqual(s['contacts'],[(1,6),(2,5)])
        self.assertAlmostEqual(s['qnns_energy'].a,math.log(2))
        self.assertEqual(s['qnns_energy'].phase,math.pi)
    def test_zero(self):
        self.assertTrue(score('PPPP','LL')['qnns_energy'].zero)
