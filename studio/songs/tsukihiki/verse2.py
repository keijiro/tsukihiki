"""2A: slap bass, and a moon that repeats the end of every line."""
from . import material as m
from .band import Band
from .blocks import FOUR, FOUR_X


def make():
    k = m.K2
    b = Band("verse2", "2A", [(m.VERSE, k)], loud=-15.8, space="room", soft=0.25, near=0.5)
    b.sing(1, m.V2, m.V2_L, k, (88, 90, 90, 88, 92, 94, 98, 100))
    b.bassline(1, ["R..8..R.r.8..5.7", "R..8..R.r.8.5.a.", "R..8..R.r.8..5.7", "R..8..R.r.8.3.5."] * 2, 98, name="slap")
    b.eddy("marimba", 1, 8, 72, centre=70, lo=57, hi=84)
    b.chords("cut", 1, ["..x.x..x..x.x.xx", "..x.x..x..x..xx."] * 4, 82, centre=68, lo=57, hi=81)
    b.chords("piano", 1, ["X..x..x.........", "..........x..x.."] * 4, 74, centre=66, lo=55, hi=80)
    b.congas(1, 8, 86)
    b.grid("kick", 1, 8, 36, [FOUR, FOUR, FOUR, FOUR_X], 96)
    b.grid("kick_909", 1, 8, 36, [FOUR], 94)
    b.grid("snare", 1, 7, 38, ["....X..g....X...", "....X..g.g..X..g"], 92)
    b.grid("clap", 1, 8, 39, ["....x.......x..."], 86)
    b.grid("hats", 1, 8, 46, ["..X...X...X...X."], 78)
    b.grid("hats", 1, 8, 42, ["x.oox.oox.oox.oo"], 64)
    b.moon(3, "D5:.5 C5 A4 G4 r:2 |", k + 12, 80)
    b.moon(5, "G4:.5 A4 E4:1 r:2 |", k + 12, 84)
    b.moon(7, "C5:.5 D5 C5:1 r:2 |", k + 12, 88)
    b.moon(8, "r:2 G#4:.5 B4 E5:1 |", k + 12, 92)
    b.hold("choir", 5, 4, (30, 60, 90), centre=64, lo=55, hi=78)
    b.crash(1, vel=88), b.fill(8, vel=0.9)
    b.trim(vocal=-2, moon=2, moon_body=2)
    return b.s
