import math
import unittest
from qnns.scalar import Q
from qnns.interference import Term, Spectrum

class HarmonicTests(unittest.TestCase):
    def test_explicit_opposition(self):
        t = Term("a", 3., Q(1000,.3))
        self.assertEqual(Spectrum([t,t.opposite()]).simplify().terms, ())

    def test_repeated(self):
        t = Term("a", 2., Q(1000,.1))
        s = Spectrum([t]*100).simplify()
        self.assertEqual(len(s.terms),1)
        self.assertAlmostEqual(s.terms[0].amplitude.a,1000+math.log(100))

    def test_distinct_modes_and_frequencies(self):
        q=Q(0,0)
        s=Spectrum([Term("a",1,q),Term("b",1,q,-1),Term("a",2,q,-1)])
        self.assertEqual(len(s.simplify().terms),3)

    def test_evolution_equivalence(self):
        terms=[Term("a",2,Q(.1,.3)),Term("a",2,Q(-.4,.7)),
               Term("a",3,Q(.2,1)),Term("b",2,Q(.4,0))]
        s=Spectrum(terms)
        for t in (0,.1,1.,10.):
            x,y=s.evaluate(t),s.simplify().evaluate(t)
            for k in x:
                self.assertLess(abs(x[k].to_complex()-y[k].to_complex()),1e-12)
