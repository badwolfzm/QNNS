import unittest
from qnns.peptide import dssp_energy,helix_candidates,torsions,AMINO

class PeptideTests(unittest.TestCase):
    def test_energy(self):
        for r in [(2.9,3.2,1.9,4.1),(4,4,4,4),(3,4,2,5)]:
            ref=27.888*(1/r[0]+1/r[1]-1/r[2]-1/r[3])
            self.assertAlmostEqual(dssp_energy(*r).to_complex().real,ref,places=11)
    def test_vocabulary(self):
        self.assertEqual(len(AMINO),20)
        self.assertEqual(torsions("AG","AB"),[(-60,-45),(-120,130)])
    def test_donor(self):
        self.assertEqual(helix_candidates("AAAAPAA"),[(2,6),(3,7)])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            dssp_energy(0,2,3,4)
