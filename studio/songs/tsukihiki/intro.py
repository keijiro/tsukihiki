"""The call, a drum, a far moon that answers with three notes; then the riff."""
from . import blocks, material as m
from .band import Band


def make():
    k = m.K1
    b = Band("intro", "イントロ", [(m.INTRO, k), (m.RIFF_CH, k), (m.RIFF_CH, k)], loud=-14, near=0.05)
    b.crowd(1, m.A, m.REFRAIN, k, vel=106)
    b.matsuri(1, 2, 104, ("X.....x.X.....x.", "X..x..X...x.x.xx"))
    b.grid("clap", 1, 2, 39, ["....x.......x..."], 96)
    b.noise("sea", 1, 5, shape=(0.5, 0.7, 1, 0.8, 0))
    b.noise("creak", 3, 1, 90, 55, (1, 1, 0.6))
    b.moon(3, m.MOON_3, k)
    b.matsuri(4, 1, 92, ("X.......X...X.xx",))
    b.bassline(4, ["R-----------R.a."], 90)
    b.fill(4, kind="hits")
    b.swell(5, 100)
    blocks.riff(b, 5, k)
    b.moon(8, "r:2 B5:.5 E6 E6:1 |", k), b.moon(12, "r:2 B5:.5 E6 E6:1 |", k)
    b.fill(12)
    # The first call comes into focus over two bars.
    for i in range(1, 5):
        name = f"crowd{i}"
        b.filter(name, [(0, 1650), (2, 3300), (4, 8000)])
        b.parts[name].mix.update(rev=.48, delay=(.75, .44, .36))
    b.trim(moon=6, moon_body=6, clap=2)
    b.ride("taiko", [(0, 4), (8, 4), (12, 0)])
    return b.s
