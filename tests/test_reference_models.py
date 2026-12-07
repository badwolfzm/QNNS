"""Reference-equation checks, not experimental protein validation."""
import math
import random
import unittest
from qnns.potential import pair_values
from qnns.movement import mechanics_float,relax_step_float
from qnns.peptide import dssp_energy_float

class ReferenceTests(unittest.TestCase):
    def test_pair_reference_grid(self):
        for s in (.7,1.,2.):
            for e in (.2,1.,3.):
                for ratio in (.8,1.,1.122462048309373,1.5,3.):
                    r=s*ratio
                    v,f=pair_values(r,s,e)
                    ref=4*e*((s/r)**12-(s/r)**6)
                    force=24*e/r*(2*(s/r)**12-(s/r)**6)
                    self.assertAlmostEqual(v,ref,delta=1e-10*max(1,abs(ref)))
                    self.assertAlmostEqual(f,force,delta=1e-10*max(1,abs(force)))
    def test_multibody_gradient(self):
        p=[(0.,0.,0.),(1.3,.2,0.),(.4,1.5,.3)]
        pairs=[(0,2,1.,.4),(1,2,1.1,.8)]
        bonds=[(0,1,1.2,3.)]
        e,f=mechanics_float(p,pairs,bonds)
        for axis in range(3):
            self.assertAlmostEqual(sum(row[axis] for row in f),0.,places=12)
        h=1e-6
        for i in range(3):
            for axis in range(3):
                def shifted(delta):
                    q=[list(row) for row in p]
                    q[i][axis]+=delta
                    return mechanics_float(q,pairs,bonds)[0]
                self.assertAlmostEqual(f[i][axis],-(shifted(h)-shifted(-h))/(2*h),delta=1e-7)
        _,new,step=relax_step_float(p,pairs,bonds)
        self.assertGreater(step,0)
        self.assertLess(new,e)
    def test_dssp_reference(self):
        rng=random.Random(42)
        for _ in range(100):
            a,b,c,d=[rng.uniform(1.5,6.) for _ in range(4)]
            self.assertAlmostEqual(dssp_energy_float(a,b,c,d),27.888*(1/a+1/b-1/c-1/d),places=12)
    def test_dssp_no_display(self):
        from unittest.mock import patch
        with patch("qnns.peptide.display",side_effect=AssertionError("display in compute")):
            self.assertIsInstance(dssp_energy_float(3,4,2,5),float)
