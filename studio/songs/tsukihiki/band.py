"""The players: patches, their place in the mix, and the way they turn chord symbols into patterns."""
from functools import partial

from studio import harmony as hm
from studio.mix import sweep
from studio.render import PRE
from studio.score import Section

from . import sound, vocal
from .song import CROWD, SINGER

BPM = 134
NINE, STD, ROOM = (128, 25), (128, 2), (128, 8)
VOICE = dict(expr=True, glide=40, gate=0.97, accent=0, human=(4, 0))
SUS = dict(expr=True, legato=True, human=(7, 4))
NOISE = dict(gate=1.0, accent=0, human=(0, 0))

PLAYERS = {
    # drums
    "kick": dict(patch=STD, drum=True, level=-7.3, rev=0, human=(0, 3), eq=[("hp", 950), ("lp", 8500)]),
    "kick_909": dict(patch=NINE, drum=True, level=-16.5, rev=0, human=(0, 2)),
    "snare": dict(patch=ROOM, drum=True, level=-7.8, rev=0.10, human=(3, 4),
                  eq=[("hp", 280), ("pk", 700, -3, 1), ("lp", 8500)]),
    "clap": dict(patch=NINE, drum=True, level=-15, rev=0.16, human=(5, 5), chorus=.46, width=1.5, eq=[("hp", 550)]),
    "rim": dict(patch=STD, drum=True, level=-16, pan=0.15, rev=0.2, human=(4, 5), eq=[("hp", 300)]),
    "hats": dict(patch=STD, drum=True, level=-15.5, pan=0.2, rev=0.05, human=(3, 6), eq=[("hp", 700), ("pk", 3600, -3, 2)]),
    "ride": dict(patch=STD, drum=True, level=-19, pan=-0.3, rev=0.12, human=(4, 6), eq=[("pk", 501, -8, 4), ("hp", 500)]),
    "cymbals": dict(patch=STD, drum=True, level=-13.5, pan=-0.12, rev=0.2, width=1.2, eq=[("hp", 300)]),
    "toms": dict(patch=ROOM, drum=True, level=-12, rev=0.13, human=(4, 5), width=1.2, eq=[("hp", 60), ("pk", 350, -3, 1)]),
    # hand percussion
    "conga": dict(patch=STD, drum=True, level=-18, pan=-0.35, rev=0.14, human=(5, 7), eq=[("hp", 150), ("pk", 400, -2, 1)]),
    "agogo": dict(patch=STD, drum=True, level=-22, pan=0.45, rev=0.2, human=(4, 6), eq=[("hp", 500)]),
    "shaker": dict(patch=STD, drum=True, level=-21, pan=0.4, rev=0.08, human=(5, 8), eq=[("hp", 2500)]),
    "tamb": dict(patch=STD, drum=True, level=-21, pan=-0.4, rev=0.1, human=(4, 7), eq=[("hp", 2000)]),
    "taiko": dict(patch=(0, 116), level=-11, rev=0.2, human=(4, 6), width=1.2, eq=[("hp", 130), ("pk", 300, -2, 1), ("pk", 2500, 3, 0.8)]),
    # low end
    "bass": dict(patch=(0, 34), level=-6, rev=0, human=(3, 4), gate=.87, duck=.32,
                 eq=[("hp", 160), ("pk", 730, -2, .9), ("lp", 3500)]),
    "slap": dict(patch=(8, 39), level=-6, rev=0, human=(3, 5), gate=.74, duck=.28,
                 eq=[("hp", 180), ("lp", 3200)]),
    "sub": dict(patch=(8, 80), level=-14, rev=0, human=(0, 0), gate=.95, eq=[("hp", 30), ("lp", 105)], duck=.48),
    # guitars and their Japanese cousin
    "cut": dict(patch=(0, 28), level=-15, drive=6, pan=-0.6, rev=0.1, human=(4, 7), strum=4, gate=0.8, eq=[("hp", 280), ("pk", 2600, 1.5, 1)]),
    "clean": dict(patch=(0, 26), level=-14, chorus=.36, pan=-0.45, rev=0.25, human=(5, 5), strum=9, eq=[("hp", 220), ("pk", 2300, -2, 1)],
                  delay=(0.75, 0.35, 0.3)),
    "wall_l": dict(patch=(0, 27), level=-8.7, pan=-.87, rev=.06, human=(6, 4), strum=5, gate=.91,
                   fx=[sound.amp], duck=.17),
    "wall_r": dict(patch=(12, 27), level=-8.7, pan=.87, rev=.06, human=(6, 4), strum=7, gate=.93,
                   fx=[sound.amp], duck=.17),
    "riff": dict(patch=(12, 27), level=-7, pan=.14, rev=.1, human=(4, 5), gate=.89, vib=14,
                 fx=[partial(sound.amp, lead=True)], delay=(.75, .26, .19)),
    "riff_low": dict(patch=(0, 27), level=-10, pan=-.32, rev=.08, human=(4, 5), gate=.85, fx=[sound.amp]),
    "shami": dict(patch=(0, 106), level=-12, pan=.42, rev=.14, human=(5, 6), drive=5,
                  eq=[("hp", 350), ("pk", 1200, -2, 1)], delay=(.5, .28, .26)),
    "solo_gtr": dict(patch=(0, 27), level=-5, pan=-.24, rev=.18, human=(5, 4), vib=25, glide=52, gate=.97,
                     fx=[partial(sound.amp, lead=True)], delay=(.75, .4, .32)),
    # keys
    "piano": dict(patch=(0, 0), level=-12, pan=.12, rev=.19, human=(5, 6), strum=3, width=1.45, chorus=.22,
                  eq=[("hp", 150), ("pk", 600, -3, .9), ("lp", 5800)], comp=(-20, 2.2), duck=.17),
    "marimba": dict(patch=(0, 12), level=-13, pan=.24, rev=.18, human=(3, 6), width=1.25, eq=[("hp", 720)],
                    delay=(.75, .32, .34), duck=.16),
    "organ": dict(patch=(0, 89), level=-16, rev=.2, human=(4, 4), width=1.5, chorus=.44, duck=.39,
                  eq=[("hp", 260), ("lp", 3600)]),
    "pad": dict(patch=(11, 51), push=-120, level=-17, rev=0.3, width=1.5, eq=[("hp", 220), ("pk", 450, -3, 0.8), ("lp", 9000)], duck=0.25, **SUS),
    "choir": dict(patch=(11, 89), push=-145, level=-16, rev=.4, width=1.5, chorus=.42,
                  eq=[("hp", 260), ("lp", 3500)], **SUS),
    # strings and brass
    "violins": dict(patch=(0, 48), level=-14, pan=-0.3, rev=0.3, vib=8, width=1.3, eq=[("hp", 250), ("pk", 2300, -2.5, 0.9)], **SUS),
    "cello": dict(patch=(0, 42), level=-14, pan=0.25, rev=0.3, vib=16, eq=[("hp", 80), ("pk", 250, -2, 1)], **SUS),
    "brass": dict(patch=(11, 81), level=-14, pan=.26, rev=.15, human=(4, 5), gate=.74, width=1.35,
                  eq=[("hp", 220), ("pk", 1300, -2, .9), ("lp", 4000)], drive=4, chorus=.46, duck=.28),
    # noises
    "sea": dict(patch=(0, 122), level=-17, rev=0.1, width=1.5, eq=[("hp", 150), ("lp", 7000)], **NOISE),
    "creak": dict(patch=(2, 124), level=-26, pan=-0.4, rev=0.5, chorus=.6, eq=[("hp", 200)], **NOISE),
    "bubbles": dict(patch=(5, 122), level=-20, pan=0.3, rev=0.4, width=1.4, eq=[("hp", 250)], **NOISE),
    "reverse": dict(patch=(0, 119), level=-15, rev=0.2, eq=[("hp", 400)], **NOISE),
    "riser": dict(patch=(12, 122), level=-19, rev=0.2, width=1.4, **NOISE),
    # voices
    "vocal": dict(patch=(1, 81), level=-1.4, rev=0.2, push=0, comp=(-17, 2.8, 0.008, 0.12),
                  eq=[("hp", 130), ("pk", 480, -1.5, 0.9), ("pk", 950, -1.5, .8), ("hs", 6800, 3.5)], **VOICE),
    "double": dict(patch=(1, 81), level=-13, rev=0.12, push=9, comp=(-18, 3), eq=[("hp", 250), ("pk", 2800, -1.5, 1)], **VOICE),
    "harmony": dict(patch=(1, 81), level=-10.5, pan=-0.28, rev=0.22, push=6, comp=(-18, 2.8),
                    eq=[("hp", 200), ("pk", 2700, -2.5, 0.8), ("lp", 9500)], **VOICE),
}
for _i, (_pan, _push) in enumerate(((-0.65, 14), (0.65, 20), (-0.25, 8), (0.3, 24)), 1):
    PLAYERS[f"crowd{_i}"] = dict(patch=(1, 81), level=-12.5, pan=_pan, rev=0.26, comp=(-18, 3), eq=[("hp", 220), ("pk", 2700, -2, 0.8)],
                                 **VOICE | dict(human=(9, 3), glide=60), push=_push)
SINGING = {"double": dict(keep=0.5, vib=0.10, rate=5.9, scoop=0.4), "harmony": dict(keep=0.2, vib=0.09, rate=5.0, scoop=0.5),
           "crowd1": dict(keep=0.42, vib=0.05, rate=5.7, scoop=0.9), "crowd2": dict(keep=0.6, vib=0.04, rate=4.8, scoop=1.1),
           "crowd3": dict(keep=0.28, vib=0.05, rate=5.2, scoop=0.7), "crowd4": dict(keep=0.7, vib=0.03, rate=6.1, scoop=0.8)}
CROWD_SINGERS = (*CROWD, SINGER)
CROWD_OCTAVE = (0, 0, -12, 0)           # the third one hauls an octave below


def shift(chart, key):
    """Transpose a chart, keeping the lengths."""
    out = []
    for bar in chart.strip(" |").split("|"):
        cs = (c.partition(":") for c in bar.split())
        out.append(" ".join(hm.transpose(c, key) + sep + d for c, sep, d in cs))
    return " | ".join(out)


class Band:
    """A Section with players that appear when they are first called. near: how close the moon is, 0 to 1."""

    def __init__(self, name, title, segments, *, loud=-14, space="plate", soft=0.0, near=0.0, wet=1.0, gap=0.0):
        chart = " | ".join(shift(c, k) for c, k in segments)
        bars = chart.count("|") + 1
        self.s = Section(name, title=title, bars=bars, tempo=BPM, space=space, loud=loud, chart=chart, wet=wet, gap=gap,
                         bus=[sound.bus])
        self.beats, self.soft, self.near, self.parts = 4 * bars, soft, near, {}

    def __getitem__(self, name):
        return self.parts.get(name) or self.use(name)

    def use(self, name, **over):
        """Call a player, with changes to the preset."""
        if name.startswith("moon"):
            kw = self._moon(name) | over
        else:
            kw = PLAYERS[name] | over
        p = self.parts[name] = self.s.part(name, kw.pop("patch"), **kw)
        if name in sound.LAYERS:
            p.mix["fx"].append(partial(sound.layer, part=p, near=self.near, sample=sound.LAYERS[name]))
        if name in ("vocal", "double", "harmony") or name.startswith("crowd"):
            p.mix["vocal"] = True
            if name == "vocal":
                p.mix.update(lead=True, tune=vocal.phrasing(self.s), singer=vocal.blend(self.soft, self.s))
                p.mix["fx"].insert(0, vocal.lead_fx(self.s, p))
            else:
                p.mix["singer"] = CROWD_SINGERS[int(name[5]) - 1] if name.startswith("crowd") else vocal.blend(self.soft)
                p.mix["tune"] = vocal.delivery(**SINGING[name])
                if name == "crowd1" and self.s.name.startswith("pre"):
                    # The second harmonic of の can overwhelm the unison call.
                    p.mix["eq"].append(("pk", 1050, -4, 3))
                if name == "double":
                    p.mix["fx"].insert(0, vocal.double)
        if name in ("reverse", "riser", "taiko", "sea", "creak", "bubbles"):
            p.mix["ignore"] = True
        return p

    def _moon(self, name):
        """The same glassy synth all through the song: far away it is dark, narrow and wet, close up bright, wide and dry."""
        n = self.near
        return dict(patch=(11, 98) if name == "moon" else (1, 98), level=-19 + 8.5 * n - (6 if name == "moon_body" else 0), pan=0.35 * (1 - n),
                    rev=0.55 - 0.36 * n, width=0.6 + 0.9 * n, human=(5 - 4 * n, 5 - 4 * n), delay=(0.75, 0.45, 0.5 - 0.3 * n),
                    eq=[("hp", 350), ("lp", 1100 * 2 ** (3.2 * n))])

    def moon(self, bar, tune, key, vel=88):
        self["moon"].mel(bar, tune, tr=key, vel=vel)
        self["moon_body"].mel(bar, tune, tr=key, vel=vel)

    def trim(self, **db):
        """Move the levels of players that are already there."""
        for name, v in db.items():
            self.parts[name].mix["level"] += v

    # ---- harmony -------------------------------------------------------------------------------------------------------
    def chord(self, t):
        return next((c for c in self.s.chart if c[0] - 1e-6 <= t < c[0] + c[1] - 1e-6), self.s.chart[-1])

    def end(self, t):
        c = self.chord(t)
        return c[0] + c[1]

    def _steps(self, bar, pats, step=0.25):
        """-> (time, character, length with its ties); one pattern to a bar, in the order given"""
        text, out = "".join(pats).replace(" ", ""), []
        if len(text) * step % 4:
            raise ValueError(f"{self.s.name}: pattern of {len(text)} steps does not fill whole bars")
        for i, c in enumerate(text):
            if c == "-" and out:
                out[-1][2] += step
            elif c not in ".-":
                out.append([4 * (bar - 1) + i * step, c, step])
        return out

    def chords(self, name, bar, pats, vel=80, centre=64, lo=52, hi=78, grow=0.0):
        """Chord rhythm. X x o g: accent to ghost; O and i split the chord like a montuno, the outer octave against the inside."""
        p, prev = self[name], None
        w, steps = dict(X=1.16, x=1.0, o=0.8, g=0.5, O=1.1, i=0.82), self._steps(bar, pats)
        for t, c, d in steps:
            prev = hm.voicing(self.chord(t)[2], prev, centre=centre, lo=lo, hi=hi)
            vs = sorted(prev)
            notes = [vs[-1], vs[-1] - 12] if c == "O" else vs[:-1][-2:] if c == "i" else vs
            v = vel * w[c] * (1 + grow * (t - steps[0][0]) / (steps[-1][0] - steps[0][0] + 1))
            for n in notes:
                p.add(t, min(d, self.end(t) - t), n, min(124, v))
        return p

    def power(self, bar, pats, vel=88):
        """Root, fifth and octave on both guitars, cut at the chord changes."""
        w = dict(X=1.12, x=1.0, o=0.82)
        for t, c, d in self._steps(bar, pats):
            r, q, _ = hm.parse(self.chord(t)[2])
            tones = hm.Q[q][0]
            low = 40 + (r - 40) % 12
            if 1 in tones:                                  # a flat ninth above: leave the root to the bass, play the tritone
                left, right = (low + 4, low + 10), (low + 10, low + 16)
            else:
                five = next((k for k in (7, 6, 8) if k in tones), 7)
                left, right = (low, low + five, low + 12), ((low, low + five) if low > 47 else (low + 12, low + 12 + five))
            for name, notes in (("wall_l", left), ("wall_r", right)):
                for n in notes:
                    self[name].add(t, min(d, self.end(t) - t), n, vel * w[c])

    def bassline(self, bar, pats, vel=94, floor=28, name="bass", grow=0.0):
        """R r root, 8 octave, 5 fifth, 7 seventh, 3 third, a/A half a step below/above the next root, g ghost."""
        p, steps = self[name], self._steps(bar, pats)
        for t, c, d in steps:
            r, q, b = hm.parse(self.chord(t)[2])
            low = lambda pc: floor + (pc - floor) % 12
            root, tones = low(b), hm.Q[q][0]
            find = lambda *ks: next((k for k in ks if k in tones), 0)
            nxt = low(hm.parse(self.chord(self.end(t))[2])[2]) if self.end(t) < self.beats else root
            n = {"R": root, "r": root, "g": root, "8": root + 12, "5": low(r) + find(7, 6, 8), "7": low(r) + find(10, 11, 9, 7),
                 "3": low(r) + find(4, 3, 5), "a": nxt - 1, "A": nxt + 1}[c]
            v = vel * {"R": 1.08, "g": 0.45, "r": 0.9}.get(c, 0.95) * (1 + grow * (t - steps[0][0]) / (steps[-1][0] - steps[0][0] + 1))
            p.add(t, min(d, self.end(t) - t) * (0.5 if c == "g" else 1), n, min(124, v))

    def eddy(self, name, bar, bars, vel=78, centre=72, cell=(0, 2, 1, 3, 2, 4), lo=58, hi=86, step=0.25, grow=0.0, group=3):
        """An arpeggio that turns in threes against the four of the bar."""
        p, prev, last = self[name], None, None
        a, n = 4 * (bar - 1), round(4 * bars / step)
        for i in range(n):
            t = a + i * step
            if self.chord(t) != last:
                last = self.chord(t)
                prev = sorted(hm.voicing(last[2], prev, centre=centre, lo=lo, hi=hi))
            k = cell[i % len(cell)]
            p.add(t, step, prev[k % len(prev)] + 12 * (k // len(prev)), (vel + 14 * (i % group == 0)) * (1 + grow * i / n))

    def hold(self, name, bar, bars, dyn, centre=66, lo=55, hi=80, pick=None, vel=84):
        """Sustained, voice-led chords; pick takes single voices, and common tones are tied."""
        p, prev, a, z = self[name], None, 4 * (bar - 1), 4 * (bar - 1 + bars)
        for t, d, sym in self.s.chart:
            if not a - 1e-6 <= t < z - 1e-6:
                continue
            prev = hm.voicing(sym, prev, centre=centre, lo=lo, hi=hi)
            for n in (prev if pick is None else [prev[i] for i in pick]):
                tied = next((m for m in p.notes if m.p == n and abs(m.t + m.d - t) < 1e-6), None)
                if tied:
                    tied.d += min(d, z - t)
                else:
                    p.add(t, min(d, z - t), n, vel)
        p.dyns.append((a, z, [float(x) for x in dyn]))

    # ---- rhythm --------------------------------------------------------------------------------------------------------------
    def grid(self, name, bar, bars, key, pats, vel=96):
        """One pattern per bar, in turn."""
        pats = [pats] if isinstance(pats, str) else pats
        for i in range(bars):
            self[name].grid(bar + i, pats[i % len(pats)], key, vel)

    def congas(self, bar, bars, vel=88):
        self.grid("conga", bar, bars, 62, ["o.ogX.ogo.ogX...", "o.ogX.ogo.o.X.o."], vel)
        self.grid("conga", bar, bars, 63, ["......x.......x.", "......x......x.x"], vel)
        self.grid("conga", bar, bars, 64, ["..........x....x", "...x......x....."], vel)

    def matsuri(self, bar, bars, vel=96, pats=("X..x..x.X.x.x.xx", "X..x..x.X..xx.x.")):
        """The festival drum, low skin and high skin."""
        for i in range(bars):
            for k, c in enumerate(pats[i % len(pats)]):
                if c != ".":
                    self["taiko"].add(4 * (bar - 1 + i) + k / 4, 0.5, 45 if c == "X" else 52, vel * (1.15 if c == "X" else 0.85))

    def crash(self, bar, beat=0.0, vel=100, key=49, d=3):
        self["cymbals"].add(4 * (bar - 1) + beat, d, key, vel)

    def fill(self, bar, beat=2.0, kind="toms", vel=1.0):
        """Two beats that lead into the next bar."""
        t = 4 * (bar - 1) + beat
        if kind == "toms":
            for o, k, v in ((0, 38, 96), (.25, 48, 84), (.5, 48, 92), (.75, 38, 92), (1, 45, 98), (1.25, 45, 84), (1.5, 41, 106), (1.75, 41, 96)):
                self["snare" if k == 38 else "toms"].add(t + o, .25, k, v * vel)
        elif kind == "snare":
            for i in range(8):
                self["snare"].add(t + i / 4, .25, 38, (62 + 6.5 * i) * vel)
        else:
            for o, v in ((0, 104), (.75, 96), (1.5, 108)):
                self["snare"].add(t + o, .25, 38, v * vel)
                self["toms"].add(t + o, .25, 41, v * vel)

    def swell(self, bar, vel=95):
        """Reversed cymbal that peaks on the first beat of a bar (key 60 of this patch peaks after 1.40 s)."""
        t = 4 * (bar - 1)
        start = self.s.beat(self.s.time(t) - 1.4014)
        self["reverse"].add(start, self.s.beat(self.s.time(t) + 0.03) - start, 60, vel)

    def riser(self, a, z, vel=90, lo=500, hi=9000):
        """White noise that opens up from beat a to beat z."""
        p = self["riser"]
        p.add(a, z - a, 60, vel)
        p.curve(11, [(a, 10), (z - 0.05, 120), (z, 0)])
        u, v = self.s.time(a) + PRE, self.s.time(z) + PRE
        p.mix["fx"].append(lambda x: sweep(x, [(0, lo), (u, lo), (v, hi)], res=1.5))

    def noise(self, name, bar, bars, vel=80, pitch=60, shape=(0.2, 1, 0.6)):
        a, z = 4 * (bar - 1), 4 * (bar - 1 + bars)
        if name == "sea":                       # one note is one wave of five seconds: let a new one come in every two bars
            for i in range(0, bars, 2):
                self[name].add(a + 4 * i, 12, pitch + (0, -5, 2, -3)[i // 2 % 4], vel)
        else:
            self[name].add(a, z - a, pitch, vel)
        self[name].curve(11, [(a + (z - a) * i / (len(shape) - 1), 127 * v) for i, v in enumerate(shape)])

    def filter(self, name, points):
        """Low-pass ride: [(beat, Hz), ...]"""
        ts = [(self.s.time(b) + PRE, f) for b, f in points]
        self[name].mix["fx"].append(lambda x: sweep(x, ts, res=0.9))

    def ride(self, name, points):
        """Level ride: [(beat, dB), ...]"""
        self[name].mix["fx"].append(vocal.ride(self.s, points))

    # ---- voices ----------------------------------------------------------------------------------------------------------------
    def sing(self, bar, tune, words, key, dyn, low=None, double=False, soft=0.9):
        lead = self["vocal"]
        first = len(lead.notes)
        lead.mel(bar, tune, tr=key, lyric=words, dyn=dyn)
        vocal.timing(self.s, lead.notes[first:])
        if double:
            self["double"].mel(bar, tune, tr=key, lyric=words, dyn=dyn)
        if low:
            self["harmony"].mel(bar, low, tr=key, lyric=words, dyn=[x * soft for x in dyn])

    def crowd(self, bar, tune, words, key, voices=(1, 2, 3, 4), vel=100, beat=0.0):
        for i in voices:
            self[f"crowd{i}"].mel(bar, tune, tr=key + CROWD_OCTAVE[i - 1], lyric=words, vel=vel, beat=beat)
