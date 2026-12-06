import math
import unittest
from qnns import Q

class InterferenceTests(unittest.TestCase):
    def test_near_opposition(self):
        for delta in (1e-8, 1e-12, 1e-15, 1e-18, 1e-100, 1e-300):
            expected = -math.expm1(-delta)
            actual = (Q(0, 0) + Q(-delta, math.pi)).to_complex()
            self.assertLess(abs(actual - expected) / expected, 1e-12)

    def test_zero_and_cancellation(self):
        for z in (0, 1, -1, 1j, -1j, 1+2j, -3+4j):
            a = Q.from_complex(z)
            self.assertTrue((a-a).zero)
            self.assertEqual((a+Q()).to_complex(), a.to_complex())

    def test_phase_period(self):
        for a in (-100, 0, 100):
            for phase in (0, .25, -2.3, math.pi):
                x, y = Q(a, phase), Q(a, phase + math.tau)
                self.assertLess(abs((x/y).to_complex()-1), 1e-14)
