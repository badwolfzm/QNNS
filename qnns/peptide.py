"""Peptide hand-calculation primitives; not a folding predictor."""
import math
from .scalar import Q
from .potential import display

# Representative torsions (degrees), not universal allowed regions.
TORSIONS = {"A": (-60, -45), "B": (-120, 130), "P": (-75, 145),
            "L": (60, 40)}
AMINO = {
"A":("Alanine",0),"R":("Arginine",1),"N":("Asparagine",0),
"D":("Aspartate",-1),"C":("Cysteine",0),"E":("Glutamate",-1),
"Q":("Glutamine",0),"G":("Glycine",0),"H":("Histidine",None),
"I":("Isoleucine",0),"L":("Leucine",0),"K":("Lysine",1),
"M":("Methionine",0),"F":("Phenylalanine",0),"P":("Proline",0),
"S":("Serine",0),"T":("Threonine",0),"W":("Tryptophan",0),
"Y":("Tyrosine",0),"V":("Valine",0)}
def torsions(sequence, states):
    if len(sequence)!=len(states) or any(a not in AMINO for a in sequence):
        raise ValueError("invalid sequence or length")
    return [TORSIONS[s] for s in states]

def dssp_energy_float(r_on, r_ch, r_oh, r_cn):
    """DSSP electrostatic proxy in kcal/mol, distances in angstrom.
    Not a free energy; input distances must come from consistent geometry.
    """
    r=(r_on,r_ch,r_oh,r_cn)
    if any(not math.isfinite(x) or x<=0 for x in r):
        raise ValueError("positive finite distances required")
    return 27.888*math.fsum((1/r_on,1/r_ch,-1/r_oh,-1/r_cn))

def dssp_energy(r_on,r_ch,r_oh,r_cn):
    return display(dssp_energy_float(r_on,r_ch,r_oh,r_cn))

def helix_candidates(sequence):
    """Possible alpha helix backbone donor/acceptor pairs, not predictions."""
    if any(a not in AMINO for a in sequence):
        raise ValueError("invalid sequence")
    return [(i+1,i+5) for i in range(len(sequence)-4)
            if sequence[i+4]!="P"]
