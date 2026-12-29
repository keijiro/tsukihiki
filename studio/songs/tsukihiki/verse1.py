"""1A: marimba in threes, a bass and hand drums. The second half gets the pulse."""
from . import material as m
from .band import Band
from .blocks import FOUR, FOUR_X


def make():
    k = m.K1
    b = Band("verse1", "1A", [(m.VERSE, k)] * 2, loud=-17.3, space="room", soft=0.35, near=0.15)
    b.sing(1, m.V1, m.V1_L, k, (80, 84, 82, 80, 86, 88, 90, 82))
    b.sing(9, m.V1B, m.V1B_L, k, (86, 90, 88, 86, 92, 96, 98, 90))
    line = ["R-....r.R-..8...", "R-....r.R-..5.a.", "R-....r.R-..8...", "R-....r.R-..3.5."]
    b.bassline(1, line * 2, 94)
    b.bassline(9, ["R-..r.8.R-..r.8.", "R-..r.8.R-..5.a.", "R-..r.8.R-..r.8.", "R-..r.8.R-..3.5."] * 2, 96)
    b.eddy("marimba", 1, 16, 70, centre=70, lo=57, hi=84)
    b.chords("clean", 1, ["x---......x-....", "....x---........"] * 4, 74, centre=66, lo=55, hi=78)
    b.chords("clean", 9, ["x---......x-..x.", "....x---....x-.."] * 4, 78, centre=66, lo=55, hi=78)
    b.chords("cut", 9, ["....x..x....x.xx", "....x..x..x.x..."] * 4, 78, centre=68, lo=57, hi=81)
    b.congas(1, 16, 84)
    b.grid("rim", 1, 8, 37, ["....X.......X..o", "....X..o....X..."], 90)
    b.grid("kick", 1, 8, 36, ["X.....x...x.....", "X.....x.......x."], 94)
    b.grid("kick", 9, 7, 36, [FOUR, FOUR, FOUR, FOUR_X], 94)
    b.grid("kick", 16, 1, 36, ["X...X..........."], 96)
    b.grid("kick_909", 9, 7, 36, [FOUR], 92)
    b.grid("clap", 9, 8, 39, ["....x.......x..."], 84)
    b.grid("snare", 13, 3, 38, ["....X..g....X...", "....X..g.g..X..g"], 84)
    b.grid("shaker", 1, 16, 82, ["o.xoo.xoo.xoo.xo"], 82)
    b.grid("hats", 9, 7, 46, ["..x...x...x...x."], 72)
    b.hold("choir", 13, 4, (30, 60, 90), centre=64, lo=55, hi=78)
    for bar in (4, 8, 12):
        b.moon(bar, "r:2.5 G5:.25 C6 C6:1 |" if bar != 8 else "r:3 B5:.25 E6 E6:.5 |", k)
    b.crash(9, vel=76, key=57), b.fill(16, vel=0.85)
    b.trim(vocal=-2.5, marimba=1, moon=3, moon_body=3)
    return b.s
