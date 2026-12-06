import math
import unittest
from qnns.potential import lennard_jones,radial_force,pair_energy,native_lennard_jones,pair_values,pair_energy_float

class PotentialTests(unittest.TestCase):
    def test_reference(self):
        for r in (.5,.8,1,2**(1/6),1.4,2,5):
            self.assertAlmostEqual(lennard_jones(math.log(r)).to_complex().real,
                                   4*(r**-12-r**-6),delta=1e-10*max(1,r**-12))
            self.assertAlmostEqual(radial_force(math.log(r)).to_complex().real,
                                   48*r**-13-24*r**-7,delta=1e-10*max(1,r**-13))
    def test_equilibrium(self):
        R=math.log(2)/6
        self.assertAlmostEqual(lennard_jones(R).to_complex().real,-1)
        self.assertAlmostEqual(radial_force(R).to_complex().real,0,places=12)
        self.assertGreater(radial_force(R-.01).to_complex().real,0)
        self.assertLess(radial_force(R+.01).to_complex().real,0)
    def test_extreme(self):
        self.assertTrue(math.isfinite(native_lennard_jones(-1000).a))
        self.assertGreater(native_lennard_jones(-1000).a,10000)
    def test_pair(self):
        self.assertAlmostEqual(pair_energy([(0,0,0),(1.4,0,0)],[(0,1,1,1)]).to_complex().real,
                               4*(1.4**-12-1.4**-6))
        with self.assertRaises(ValueError):
            pair_energy([(0,0,0),(0,0,0)],[(0,1,1,1)])

    def test_float_backend(self):
        from unittest.mock import patch
        with patch("qnns.potential.Q",side_effect=AssertionError("display in compute")):
            self.assertAlmostEqual(pair_values(2,1,1)[0],4*(2**-12-2**-6))
            self.assertAlmostEqual(pair_energy_float([(0,0,0),(2,0,0)],[(0,1,1,1)]),4*(2**-12-2**-6))
        with self.assertRaises((OverflowError,ValueError)):
            lennard_jones(-1000)
