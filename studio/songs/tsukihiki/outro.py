"""They stop pulling, one after the other. The moon goes on with their song."""
from . import blocks, material as m
from .band import Band


def make():
    k = m.K3
    b = Band("outro", "アウトロ", [(m.OUTRO, k)], loud=-15.5, space="hall", near=0.95, wet=0.9)
    for bar, voices in ((1, (1, 2, 3, 4)), (5, (2, 4)), (9, (4,))):
        b.crowd(bar, m.A, m.REFRAIN, k, voices, vel=106 - bar)
    b.moon(1, m.A + m.B + m.A + m.B + m.A + m.A, k + 12, 88)
    b.moon(13, "G5:.5 C6 C6:3 | r:4 |", k, 84)
    # everybody, then no guitars and no snare, then a drum
    b.power(1, ["X---....X---....", "X-----x-....x.x.", "X-----x-----x---", "X---------------"], 92)
    b.bassline(1, ["R..R..8.R..R..5.", "R..R..8.R.R.8.a."] * 3 + ["R..R..8.R..R..5.", "R-----------...."], 96)
    b.chords("piano", 1, ["O.iO.iO.O.iO.iO.", "O.iO.iO.O.i.O.O."] * 2 + ["O.i...O.....i...", "O.i.....O......."] * 2, 82, centre=70, lo=58, hi=85)
    b.grid("kick", 1, 8, 36, [blocks.FOUR], 100), b.grid("kick_909", 1, 8, 36, [blocks.FOUR], 100)
    b.grid("snare", 1, 4, 38, ["....X.......X...", "....X..g....X..g"], 98)
    b.grid("clap", 1, 8, 39, ["....x.......x..."], 90)
    b.grid("hats", 1, 4, 46, [blocks.OFF], 86), b.grid("hats", 1, 8, 42, [blocks.HAT], 64)
    b.congas(1, 8, 86)
    b.matsuri(1, 10, 92, ("X..x..x.X.x.x.xx", "X..x..x.X..xx.x."))
    b.crash(1, vel=104), b.crash(5, vel=84, key=57)
    b.noise("sea", 5, 10, shape=(0, 0.4, 0.8, 1, 1, 0.8, 0.5))
    b.noise("creak", 11, 1, 80, 50, (0.6, 1, 0.4))
    b.eddy("moon", 1, 8, 60, centre=78, lo=66, hi=92)
    return b.s
