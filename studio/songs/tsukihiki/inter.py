"""The riff, a semitone higher: the water has come up."""
from . import blocks, material as m
from .band import Band


def make():
    k = m.K2
    b = Band("inter", "間奏", [(m.RIFF_CH, k)], loud=-14.2, near=0.4)
    blocks.riff(b, 1, k, (1,))
    b.eddy("moon", 1, 4, 74, centre=78, lo=66, hi=92)
    b.fill(4, vel=0.9)
    return b.s
