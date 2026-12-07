import unittest
from fractions import Fraction
from qnns.exact import Log,S,D,Signed,ConditionalSum
from qnns.recurrence import Spring,SpringAt,stability

class ExactTests(unittest.TestCase):
    def test_prime_logs(self):
        self.assertEqual(Log.of(60),Log.of(2).scale(2)+Log.of(3)+Log.of(5))
        self.assertEqual(Log.of("3/5").exact_ratio(),Fraction(3,5))
        self.assertEqual(Log.of(2).scale(Fraction(1,2)).sign(),1)
        with self.assertRaises(TypeError):
            Log.of(.1)
    def test_interference(self):
        self.assertEqual(S(Log.of(2)),Log.of(3))
        self.assertEqual(D(Log.of("2/5")),Log.of("3/5"))
        self.assertEqual(Signed.of(2)+Signed.of(-2),Signed.of(0))
        self.assertEqual((Signed.of(2)+Signed.of(-5)).exact_value(),-3)
        with self.assertRaises(ValueError):
            D(Log.of(1))
    def test_deferred(self):
        x=Log.variable("X")
        self.assertIn("S(",str(S(x)))
        self.assertIn("D(",str(D(x)))
        self.assertAlmostEqual(D(x).evaluate({"X":-1}),D(Log.of("1/2")).evaluate() if False else __import__("math").log1p(-__import__("math").exp(-1)))
        with self.assertRaises(ValueError):
            D(x).evaluate({"X":1})
        s=Signed(1,x)+Signed.of(-1)
        self.assertIsInstance(s,ConditionalSum)
        self.assertAlmostEqual(s.evaluate({"X":0}),0)
    def test_rational_grid(self):
        values=[Fraction(i,j) for i in range(-5,6) for j in (1,2,3)]
        for a in values:
            for b in values:
                x,y=Signed.of(a),Signed.of(b)
                self.assertEqual((x+y).exact_value(),a+b)
                self.assertEqual((x*y).exact_value(),a*b)
                if b:
                    self.assertEqual((x/y).exact_value(),a/b)
    def test_spring(self):
        s=Spring(Signed.of(1),Log.of(4),Log.of("1/10"))
        self.assertEqual(s.at(100).magnitude,Log.of("3/5").scale(100))
        self.assertEqual(s.at(3).exact_value(),Fraction(27,125))
        for hk,label in [("1/2","smooth decay"),("1","one-step zero"),("3/2","oscillating decay"),("2","constant oscillation"),("3","divergent")]:
            t=Spring(Signed.of(1),Log.of(hk),Log.of(1))
            self.assertEqual(t.regime(),label)
            for n in range(6):
                self.assertEqual(t.at(n).exact_value(),(1-Fraction(hk))**n)
        self.assertIsInstance(Spring(Signed.of(1),Log.variable("K"),Log.of(1)).at(4),SpringAt)
