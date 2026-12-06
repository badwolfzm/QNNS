import unittest
from qnns import Q

class ScalarTests(unittest.TestCase):
    def test_arithmetic(self):
        for z in [1, -2, 3j, 1+2j, -4-3j]:
            for w in [1, -2, 3j, 1+2j]:
                a,b=Q.from_complex(z),Q.from_complex(w)
                for got,want in [(a+b,z+w),(a-b,z-w),(a*b,z*w),(a/b,z/w),(a**3,z**3),(a.conjugate(),complex(z).conjugate())]:
                    self.assertAlmostEqual(abs(got.to_complex()-want),0,places=10)
    def test_zero(self):
        a=Q.from_complex(2)
        self.assertTrue((a-a).zero)
        self.assertTrue((a*Q()).zero)
        with self.assertRaises(ZeroDivisionError):
            a/Q()
    def test_large_scale(self):
        self.assertEqual((Q(1000)*Q(-1000)).a,0)
        self.assertAlmostEqual((Q(1000)+Q(1000)).a,1000.6931471805599)
