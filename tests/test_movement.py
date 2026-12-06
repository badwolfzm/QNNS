import unittest
from qnns.movement import mechanics,relax_step,real,mechanics_float,relax_step_float

class MovementTests(unittest.TestCase):
    def test_pair(self):
        for r in (.9,1.4):
            p=[(0,0,0),(r,0,0)]
            e,f=mechanics(p,[(0,1,1,1)])
            self.assertAlmostEqual(real(f[0][0])+real(f[1][0]),0)
            self.assertGreater(real(f[1][0])*(1 if r<1 else -1),0)
            h=1e-6
            a=real(mechanics([(0,0,0),(r+h,0,0)],[(0,1,1,1)])[0])
            b=real(mechanics([(0,0,0),(r-h,0,0)],[(0,1,1,1)])[0])
            self.assertAlmostEqual(real(f[1][0]),-(a-b)/(2*h),delta=1e-5)
    def test_bond(self):
        e,f=mechanics([(0,0,0),(2,0,0)],[],[(0,1,1,4)])
        self.assertAlmostEqual(real(e),2)
        self.assertAlmostEqual(real(f[1][0]),-4)
    def test_descent(self):
        p=[(0,0,0),(.9,0,0)]
        pairs=[(0,1,1,1)]
        old=real(mechanics(p,pairs)[0])
        p,e,step=relax_step(p,pairs)
        self.assertGreater(step,0)
        self.assertLess(real(e),old)

    def test_no_display_in_compute(self):
        from unittest.mock import patch
        p=[(0,0,0),(.9,0,0)]
        pairs=[(0,1,1,1)]
        with patch("qnns.movement.display",side_effect=AssertionError("display in compute")), patch("qnns.potential.Q",side_effect=AssertionError("Q in compute")):
            old,f=mechanics_float(p,pairs)
            new,e,h=relax_step_float(p,pairs)
            self.assertIsInstance(old,float)
            self.assertLess(e,old)
            self.assertGreater(h,0)
            self.assertAlmostEqual(f[0][0]+f[1][0],0)
