"""Chorus in B flat. The last bar is already the dominant of the next key."""
from . import blocks, material as m
from .band import Band


def make():
    k = m.K1
    b = Band("chorus1", "サビ1", [(m.CH_1, k)], loud=-13.5, near=0.35)
    b.sing(1, m.CH, m.CH1_L, k, (100, 102, 100, 104, 104, 102, 106, 108, 102), m.LCH)
    for c in m.CROWD_1:
        b.crowd(*c, k)
    blocks.chorus(b, k, 1)
    b.moon(15, "r:2 G5:.5 C6 C6:1 |", k)
    b.fill(16)
    b.trim(vocal=-0.7)
    return b.s
