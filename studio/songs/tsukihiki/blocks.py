"""The blocks that come back: the riff, the verse, the climb and the chorus. Patterns are sixteen steps to a bar."""
from . import material as m

FOUR, FOUR_X = "X...X...X...X...", "X...X...X..xX..."
OFF, HAT = "..X...X...X...X.", "x.ox..ox..ox..oo"
TUTTI = "X...X.X.X.X.X..."               # the rhythm of はなしたくない, for everybody


def riff(b, bar, key, turns=(0, 1), *, melody=True, walls=True, vel=1.0):
    """Four bars to a turn: three against four over a straight kick."""
    for i, turn in enumerate(turns):
        k = bar + 4 * i
        if melody:
            first = len(b["riff"].notes)
            b["riff"].mel(k, m.RIFF[turn], tr=key, vel=98 * vel)
            b["riff_low"].mel(k, m.RIFF[turn], tr=key - 12, vel=92 * vel)
            b["shami"].mel(k, m.RIFF[turn], tr=key, vel=100 * vel)
            # Bend into the first attack and let the held answer drop into the rest.
            for note in b["riff"].notes[first:]:
                if note.t == 4 * (k - 1):
                    note.tag = "<"
                elif note.d == 1.5:
                    note.tag = ">"
        b.bassline(k, ["R..R..8.R..R..5.", "R..R..8.R..R..3.", "R..R..8.R..R..5.", "R..R..8.R.5.R.a."], 98 * vel)
        b.crash(k, vel=(104 if i == 0 else 90) * vel, key=49 if i == 0 else 57)
    n = 4 * len(turns)
    if walls:
        b.power(bar, ["X-----x-----x---", "X-----x-------x-", "X-----x-----x---", "X-----x-----x-x-"] * len(turns), 88 * vel)
    b.chords("cut", bar, ["..x...x...x..xx.", "..x..x....x...x."] * (n // 2), 80 * vel, centre=69, lo=57, hi=82)
    b.grid("kick", bar, n, 36, [FOUR, FOUR, FOUR, FOUR_X], 102 * vel)
    b.grid("kick_909", bar, n, 36, [FOUR], 100)
    b.grid("snare", bar, n, 38, ["....X.......X...", "....X..g....X..g"], 100 * vel)
    b.grid("hats", bar, n, 46, [OFF], 84 * vel)
    b.grid("hats", bar, n, 42, [HAT], 66 * vel)
    b.congas(bar, n, 86 * vel)
    b.matsuri(bar, n, 90 * vel)


def pre(b, tune, low, words, key, vel=1.0, big=False):
    """Half the pulse, then a hole in which everybody breathes in: せえの."""
    b.sing(1, tune, words, key, [x * vel for x in (84, 88, 90, 94, 100, 90, 98, 96)], low, soft=0.82)
    b.crowd(8, m.HEAVE, m.HEAVE_L, key, vel=108, beat=2)
    hold = "R-----------r.5."
    b.bassline(1, [hold] * 4 + ["R---------------", "R-----------5-a-", "R.R.R.R.R.R.R.R.", "R-......" + "........"], 92 * vel, grow=0.15)
    b.chords("piano", 1, ["x...x...x...x..."] * 4 + ["X---------------", "X-------x-------", "x.x.x.x.x.x.x.x.", "X-......" + "........"],
             72 * vel, centre=65, grow=0.3)
    b.hold("choir", 1, 7, (30, 60, 80, 100, 110), centre=66, lo=55, hi=79)
    b.hold("organ", 1, 7, (60, 80, 100), centre=62, lo=52, hi=76)
    b.eddy("marimba", 1, 6, 66 * vel, centre=74, lo=62, hi=88, grow=0.3)
    b.chords("clean", 1, ["....x---....x---"] * 4 + ["x---------------", "x---------------"], 76 * vel, centre=70, lo=58, hi=82)
    b.grid("kick", 1, 4, 36, ["X.....x...x....."], 94 * vel)
    b.grid("snare", 1, 4, 38, ["........X......."], 96 * vel)
    b.grid("hats", 1, 4, 42, ["x.o.x.o.x.o.x.oo"], 74 * vel)
    b.grid("shaker", 1, 7, 82, ["xogoxogoxogoxogo"], 84)
    b.matsuri(1, 4, 78 * vel, ("..............x.", "..........x.x.x."))
    b.grid("clap", 5, 2, 39, [FOUR], 92)                               # hands only
    b.grid("kick_909", 5, 2, 36, ["X..............."], 90)
    b.grid("kick", 7, 1, 36, [FOUR], 100 * vel)
    b.grid("snare", 7, 1, 38, ["x.x.x.x.x.x.xxxx"], 84 * vel)
    b.matsuri(7, 1, 96 * vel, ("X.x.X.x.X.x.Xxxx",))
    for name, k in (("kick", 36), ("snare", 38)):
        b.grid(name, 8, 1, k, ["X..............."], 108)
    b.crash(5, vel=84, key=57), b.crash(8, vel=96, key=55, d=1)
    if big:
        b.power(1, ["X---------------"] * 6 + ["x.x.x.x.x.x.x.x.", "X-......" + "........"], 84)
    b.riser(20, 30, 84)
    b.swell(9)


REFRAIN = ["X---....X---....", "X-----x-....x.x."]          # the band leaves room for the call
SWAY = ["X-----x-----x---", "X-----x---x-x---"]
RUN = ["X.x.x.x.x.x.x.x.", "X.x.x.x.x.x.x.x."]
TOP = ["X-------x-------", "X-------x---x-x-"]
HITS = ["X---x---X---x---", "X...x.x.x.x.X---"]
REST = ["X-----x-----x---", "X-----x-x-x-x-x-"]
LONG = ["X---------------", "X---------------"]


def chorus(b, key, stage, *, vel=1.0, strings=None):
    """stage 1: the band; 2: brass and strings; 3: everything, and four bars more."""
    n = 20 if stage == 3 else 16
    form = REFRAIN + SWAY + RUN + TOP + REFRAIN + SWAY + HITS + (SWAY + HITS + LONG if stage == 3 else REST)
    tutti = [14, 18] if stage == 3 else [14]
    b.power(1, form, 92 * vel)

    lines = {0: "R..R..8.R..R..5.", 1: "R..R..8.R.R.8.a."}
    bass = [lines[i % 2] for i in range(n)]
    for i in (4, 5):
        bass[i] = "R.8.R.8.R.8.R.8."
    for i in tutti:
        bass[i - 1] = "R...r.r.r.r.R---"
    b.bassline(1, bass, 98 * vel)
    b.bassline(1, ["R-------------.."] * n, 90, name="sub")

    mont = ["O.iO.iO.O.iO.iO.", "O.iO.iO.O.i.O.O."]
    piano = [mont[i % 2] for i in range(n)]
    for i in (4, 5):
        piano[i] = "O.O.O.O.O.O.O.O."
    for i in tutti:
        piano[i - 1] = "X...X.X.X.X.X---"
    b.chords("piano", 1, piano, 86 * vel, centre=70, lo=58, hi=85)
    cut = ["..x...x...x..xx.", "..x..x..x.x..xx."] * (n // 2)
    for i in tutti:
        cut[i - 1] = "................"
    b.chords("cut", 1, cut, 84 * vel, centre=69, lo=58, hi=82)
    b.hold("organ", 1, n, (96, 104, 96, 108), centre=64, lo=54, hi=78)

    def drums(name, k, pats, v):
        for i in range(n):
            if i + 1 not in tutti:
                b.grid(name, i + 1, 1, k, pats[i % len(pats)], v)

    drums("kick", 36, [FOUR, FOUR, FOUR, FOUR_X], 104 * vel)
    drums("kick_909", 36, [FOUR], 102)
    drums("snare", 38, ["....X.......X...", "....X..g....X..g", "....X.......X...", "....X..g.o..X.oo"], 102 * vel)
    drums("clap", 39, ["....x.......x..."], 92)
    drums("hats", 46, [OFF], 90 * vel)
    drums("hats", 42, [HAT], 66 * vel)
    drums("agogo", 67, ["x.....x.....x...", "................"], 84), drums("agogo", 68, ["...x......x.....", "..x...x...x.x..."], 84)
    b.congas(1, 13, 88), b.congas(15, n - 14 - (stage == 3) * 3, 88)
    for name, k in (("kick", 36), ("kick_909", 36), ("snare", 38)):
        for i in tutti:
            b.grid(name, i, 1, k, TUTTI, 106 * vel)
    for i in range(1, n, 4):
        b.crash(i, vel=(104 if i % 8 == 1 else 90) * vel, key=49 if i % 8 == 1 else 57)
    for i in tutti:
        b.crash(i, 3, 100 * vel, 55, 1)
    b.matsuri(1, 2, 98), b.matsuri(9, 2, 98)
    b.fill(8, vel=vel)

    b.eddy("moon", 3, 6, 74, centre=78, lo=66, hi=92), b.eddy("moon", 11, n - 10, 76, centre=78, lo=66, hi=92)
    if stage > 1:
        stabs = (["............x.x-", "..........x.x-.."] + ["......x-......x-", "......x-..x.x-.."] + ["x---------------"] * 2
                 + ["X-----x---------", "x-..............",] + ["............x.x-", "..........x.x-.."] + ["......x-......x-", "......x-..x.x-.."]
                 + ["x---------------", "X...x.x.x.x.X---"])
        stabs += ["......x-......x-", "......x-..x.x-..", "x---------------", "X...x.x.x.x.X---"] if stage == 3 else []
        stabs += ["X---------------", "................" if stage == 3 else "......x-..x.x-x-"]
        b.chords("brass", 1, stabs, 92 * vel, centre=70, lo=58, hi=82)
        b["violins"].mel(1, strings, tr=key, dyn=[x * vel for x in (84, 96, 90, 104, 98, 108)])
        drums("tamb", 54, ["xogoxogoxogoxogo"], 80)
    if stage == 3:
        drums("ride", 53, ["x...x...x...x..."], 84)
