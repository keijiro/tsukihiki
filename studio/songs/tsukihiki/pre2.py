"""2B: the water is on the roofs."""
from . import blocks, material as m
from .band import Band


def make():
    b = Band("pre2", "2B", [(m.PRE, m.K2)], loud=-15, soft=0.1, near=0.55)
    blocks.pre(b, m.P, m.LP, m.P2_L, m.K2, vel=1.05, big=True)
    b.moon(5, "r:3 E5:.25 G5 C6:.5 |", m.K2), b.eddy("moon", 1, 4, 60, centre=78, lo=66, hi=90, grow=0.3)
    b.trim(vocal=-1.3)
    return b.s
