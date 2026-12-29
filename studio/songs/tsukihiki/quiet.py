"""The refrain, once, to the tide instead of the moon. Then the climb of two bars, with a single voice left to give the sign."""
from . import material as m
from .band import Band


def make():
    k = m.K2
    b = Band("quiet", "落ちサビ", [(m.QUIET, k)], loud=-18.8, space="hall", soft=0.6, near=0.85, wet=0.9)
    b.sing(1, m.CHQ, m.CHQ_L, k, (78, 82, 84, 88, 92, 98, 102, 94), m.LCHQ, soft=0.75)
    b["vocal"].mel(10, m.HEAVE, beat=2, tr=m.K3, lyric=m.HEAVE_L, vel=108)
    b.chords("piano", 1, ["x---------------", "x-------x-------"] * 2 + ["x---x---x---x---"] * 3 + ["X---x---x---x---"], 64, centre=66, lo=55, hi=80, grow=0.3)
    b.eddy("moon", 1, 8, 58, centre=78, lo=66, hi=92, step=0.5, grow=0.25)
    b.eddy("moon", 9, 1, 78, centre=78, lo=66, hi=92)
    b.hold("choir", 5, 5, (20, 60, 80, 110), centre=64, lo=54, hi=78)
    b.hold("violins", 5, 5, (20, 60, 84, 112), centre=74, lo=66, hi=88, pick=(-1, 1))
    b.bassline(5, ["R-------------r."] * 3 + ["R-------R---5---", "R.R.R.R.R.R.R.R.", "R-......" + "........"], 88, grow=0.2)
    b.noise("sea", 1, 9, shape=(1, 0.6, 0.9, 0.5, 0.2))
    b.grid("kick_909", 5, 4, 36, ["X...............", "X.........o....."], 78)
    b.grid("kick", 9, 1, 36, ["X...X...X.X.X.X."], 100), b.grid("kick", 10, 1, 36, ["X..............."], 108)
    b.grid("snare", 9, 1, 38, ["o.o.o.o.xxxxXXXX"], 88), b.grid("snare", 10, 1, 38, ["X..............."], 104)
    b.matsuri(8, 2, 90, ("........X...x.x.", "X.x.X.x.X.x.Xxxx"))
    b.chords("piano", 9, ["X.x.x.x.x.x.x.x.", "X-......" + "........"], 84, centre=68, lo=57, hi=82)
    b.power(9, ["x.x.x.x.x.x.x.x.", "X-......" + "........"], 88)
    b.crash(10, vel=100, key=55, d=1)
    b.riser(26, 38, 90)
    b.swell(11)
    b.trim(vocal=-1.5, moon=1.5)
    return b.s
