"""Guitar and moon take turns. The moon repeats what it hears, then plays it better, then does not wait any more."""
from . import blocks, material as m
from .band import Band


def make():
    k = m.K2
    b = Band("solo", "ソロ", [(m.SOLO, k)], loud=-13.6, near=0.8)
    b["solo_gtr"].mel(1, m.SOLO_G, tr=k, vel=100)
    b.moon(1, m.SOLO_M, k, 92)
    blocks.riff(b, 1, k, (0,), melody=False)
    b.bassline(5, ["R..R..8.R..R..5.", "R..R..8.R..R..3.", "R.R.R.R.R.R.R.a.", "R-......" + "........"], 100)
    b.power(5, ["X-----x-----x---", "X-----x-------x-", "X-------X-------", "X---------------"], 92)
    b.chords("piano", 1, ["O.iO.iO.O.iO.iO.", "O.iO.iO.O.i.O.O."] * 3 + ["O.O.O.O.O.O.O.O.", "X---------------"], 80, centre=68, lo=57, hi=83)
    b.chords("brass", 1, ["................", "X-....x-..x.x-..", "................", "X-....x-..x.x-..", "X-....x-......x-", "x-....x-..x.x-x-",
                          "X-------X-------", "X---------------"], 88, centre=68, lo=57, hi=81)
    b.grid("kick", 5, 3, 36, ["X...X...X...X..."], 104)
    b.grid("kick_909", 5, 3, 36, ["X...X...X...X..."], 100)
    b.grid("snare", 5, 2, 38, ["....X..g....X..g"], 100)
    b.grid("snare", 7, 1, 38, ["o.o.o.o.x.x.xxXX"], 96)
    b.grid("hats", 5, 2, 46, ["..X...X...X...X."], 86)
    b.congas(5, 2), b.matsuri(5, 3, 94)
    b.grid("kick", 8, 1, 36, ["X..............."], 110)
    b.crash(5, vel=96), b.crash(7, vel=88, key=57), b.crash(8, vel=104, d=4)
    # Bring the answer forward, then let the guitar back through in the unison.
    b.trim(moon=3.5, moon_body=3)
    b.ride("moon", [(0, 0), (15.8, 0), (16, -3), (23.8, -3), (24, 0)])
    return b.s
