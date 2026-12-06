import unittest
from qnns.movement import mechanics,relax_step,real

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
