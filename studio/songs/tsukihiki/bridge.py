"""C: under water. Half the pulse, and the sound of it closes in; the way back up is cut off by one bar with nothing but the sea."""
from . import material as m
from .band import Band


def make():
    k = m.K2
    b = Band("bridge", "Cメロ", [(m.BRIDGE, k)], loud=-19.7, space="hall", soft=0.7, near=0.75)
    b.sing(1, m.BR, m.BR_L1 + m.BR_L2, k, (74, 80, 76, 80, 84, 86, 84, 88, 94, 98, 88, 76))
    b.chords("piano", 1, ["x-------x-------", "x---------------"] * 4, 62, centre=62, lo=52, hi=76)
    b.chords("piano", 9, ["x---x---x---x---"] * 5 + ["x---------------"] * 2, 66, centre=64, lo=53, hi=78, grow=0.2)
    b.eddy("moon", 1, 14, 60, centre=76, lo=64, hi=88, step=0.5, grow=0.2)
    b.hold("choir", 1, 15, (50, 70, 60, 80, 100, 90, 50), centre=62, lo=52, hi=76)
    b.hold("cello", 9, 7, (30, 70, 90, 100, 60), centre=52, lo=41, hi=64, pick=(0,))
    b.hold("violins", 11, 5, (30, 70, 100, 60), centre=76, lo=67, hi=88, pick=(-1, 1))
    b.bassline(1, ["R-------------r.", "R-----------5---"] * 4, 86, name="sub")
    b.bassline(9, ["R-----r.R---5---", "R-----------3---", "R-----r.R---5---", "R-----r.R---5---", "R-----r.R---5---", "R---------------",
                   "R---------------"], 90)
    b.grid("kick_909", 1, 14, 36, ["X.........x.....", "X..............."], 84)
    b.grid("rim", 3, 11, 37, ["........X......."], 84)
    b.grid("shaker", 5, 9, 82, ["..x...x...x...x."], 76)
    b.matsuri(9, 5, 74, ("X.......x.....x.", "X.......x..x..x."))
    b.noise("sea", 1, 16, shape=(1, 0.4, 0.8, 0.4, 0.9, 0.5, 0.7, 1))
    b.noise("bubbles", 1, 4, 84, 60, (1, 0.5, 0.7, 0)), b.noise("bubbles", 14, 2, 84, 57, (0, 1, 0.2))
    b.noise("creak", 8, 1, 84, 50, (0.6, 1, 0.8))
    b.filter("piano", [(0, 1200), (16, 2200), (32, 5000), (52, 9000), (60, 2500)])
    b.moon(15, "r:1 G5:.5 C6 C6:2 |", k, 76)
    b.trim(vocal=-2.2, moon=1.5)
    return b.s
