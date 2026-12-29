"""1B: they look up; their shoes are wet."""
from . import blocks, material as m
from .band import Band


def make():
    b = Band("pre1", "1B", [(m.PRE, m.K1)], loud=-15.8, soft=0.15, near=0.25)
    blocks.pre(b, m.P, m.LP, m.P1_L, m.K1)
    b.moon(5, "r:3 G5:.25 C6 C6:.5 |", m.K1)
    b.trim(vocal=-1.8, moon=2, moon_body=2)
    return b.s
