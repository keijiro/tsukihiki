"""Chorus in B, with brass and strings. The moon knows the refrain by now."""
from . import blocks, material as m
from .band import Band


def make():
    k = m.K2
    b = Band("chorus2", "サビ2", [(m.CH_2, k)], loud=-13.1, near=0.65)
    b.sing(1, m.CH, m.CH2_L, k, (102, 104, 102, 104, 106, 104, 108, 110, 104), m.LCH, double=True)
    for c in m.CROWD_2:
        b.crowd(*c, k)
    blocks.chorus(b, k, 2, strings=m.STR_2)
    b.moon(1, m.A, k + 12, 84), b.moon(9, m.A2, k + 12, 88)
    b.fill(16)
    return b.s
