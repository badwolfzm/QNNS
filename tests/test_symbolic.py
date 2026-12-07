import unittest
import math
from fractions import Fraction
from qnns.symbolic import Monomial

class SymbolicTests(unittest.TestCase):
    def test_cancel(self):
        x=Monomial.variable("x")
        self.assertEqual((x/x).powers,())
        self.assertEqual(((x**Fraction(1,3))**3),x)
    def test_scaling(self):
        k,m=map(Monomial.variable,("k","m"))
        f=(k/m)**Fraction(1,2)
        values={"k":3.,"m":2.}
        self.assertAlmostEqual(f.value(values),math.sqrt(1.5))
        self.assertAlmostEqual(math.exp(f.log_value({n:math.log(v) for n,v in values.items()})),f.value(values))
    def test_chain(self):
        x=Monomial.variable("x")
        y=Monomial()
        for _ in range(100):
            y=y*x*x/x
        self.assertEqual(y.powers,(("x",Fraction(100)),))
        self.assertEqual(y.counts()["terms"],1)
