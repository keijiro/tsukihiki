"""The singer: pitch, consonants and dynamics of each phrase, and the sound of the voice in the mix."""
from functools import partial

import numpy as np
from scipy import signal
from scipy.ndimage import gaussian_filter1d, uniform_filter1d

from studio.mix import db, drive, eq, reverb, shimmer, throw
from studio import voicevox
from studio.render import PRE, SR
from studio.voicevox import FPS

from .song import SINGER

WHISPER, BREATHY = SINGER + "（ヒソヒソ）", SINGER + "（セクシー）"
TAKE = "tsukihiki-2"        # raise it when tune() changes
LEAD_TAKE = "pull-1"
CLOSE_TAKE = "-short2"
voicevox.BREATH = 0.2        # an eighth rest at 134 BPM is a breath here, and starts a new phrase


SOUNDS = ("a", "i", "u", "e", "o", "A", "I", "U", "E", "O", "N", "cl")
LONGEST = dict(s=7, sh=8, ts=7, ch=7, h=6, hy=7, f=6, k=6, ky=7, t=6, p=5, z=6, j=6)       # frames, inside a phrase


def ease(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def tune(q, score, *, keep, vib, rate, scoop, level, mode=None):
    """Set consonant lengths, pitch and energy before VOICEVOX sings a phrase."""
    # An eighth note is twenty frames here, and an s can take twelve of them from the vowel before it. Give some back.
    for a, b in zip(q.phonemes, q.phonemes[1:]):
        spare = b.frame_length - LONGEST.get(b.phoneme, b.frame_length)        # consonants only: a long vowel stays where it is
        if a.phoneme in SOUNDS and a.phoneme != "cl" and spare > 0:
            a.frame_length += spare
            b.frame_length -= spare
    slots, end = [], 0
    for ph in q.phonemes:
        start, end = end, end + ph.frame_length
        if ph.phoneme in SOUNDS:
            slots.append((start, end, ph.phoneme))
    keys = [p for _, _, p in score if p is not None]
    words = "".join(m for _, m, p in score if p is not None)
    pull = words.startswith("ひいてひいて")
    release = words.startswith("はな")
    raw = 69 + 12 * np.log2(np.maximum(q.f0, 1) / 440)
    volume = np.maximum(q.volume, 0)
    pitch, bend, voiced = np.full(len(raw), float(keys[0])), np.zeros(len(raw)), np.array(q.f0) > 0

    # An opening consonant of two or three frames is lost behind the drums: borrow time from the rest before it.
    pause, onset = q.phonemes[:2]
    if pause.phoneme == "pau" and onset.phoneme in ("k", "t", "f", "h", "s", "ts"):
        want = 7 if onset.phoneme in ("k", "t") else 8
        if onset.frame_length < want < pause.frame_length:
            a = slots[0][0]
            pause.frame_length -= want - onset.frame_length
            onset.frame_length = want
            volume[a - want:a] = np.maximum(volume[a - want:a], np.linspace(0.01, 0.09, want))

    for i, ((a, b, sound), key) in enumerate(zip(slots, keys, strict=True)):
        before = slots[i - 1][1] if i else 0
        fresh = a - before >= 15
        last = i == len(slots) - 1 or slots[i + 1][0] - b >= 15
        pitch[(before + a) // 2 + 1:] = key
        t = (np.arange(b - a) + 0.5) / FPS
        left = (b - a) / FPS - t
        if fresh:
            bend[a:b] -= scoop * (1 - ease(t / 0.11))
        phase = rate * t + 0.10 * t ** 2
        bend[a:b] += vib * np.sin(2 * np.pi * phase) * ease((t - 0.30) / 0.45) * ease(left / 0.12)
        if last:
            bend[a:b] -= 0.35 * (1 - ease(left / 0.16))
        if sound == "cl":
            continue
        voiced[a:b] = True
        # The teacher's vowels differ by more than 15 dB. Bring them together, keep a little of the shape.
        body = volume[a:b]
        target = 0.17 * (max(np.median(body), 0.03) / 0.17) ** 0.35 * level
        hold = ease(t / 0.04) * ease(left / (0.11 if last else 0.04))
        body += hold * (target * (0.95 + 0.12 * np.sin(np.pi * t / (t + left))) - body) * 0.85

        if mode:
            # Push into an ascending vowel, relax on repeated notes. A small catch
            # separates the two pulls even though the first て runs to the beat.
            leap = key - keys[i - 1] if i else 0
            gain = 1.0
            if leap >= 3:
                bend[a:b] += .27 * np.exp(-((t - .068) / .045) ** 2)
                gain = 1.1
            elif leap == 0 and i:
                gain = .90
            if pull and i in (0, 3, 9) and words[i] == "ひ":
                bend[a:b] -= (1.25 if i == 3 else .55) * (1 - ease(t / .105))
                gain = 1.16
            if pull and i in (2, 5):
                bend[a:b] -= (.95 if i == 2 else .48) * (1 - ease(left / .105))
                body *= .45 + .55 * ease(left / (.14 if i == 2 else .085))
            if release and i in (1, 2):
                bend[a:b] -= .8 * (1 - ease(t / .085))
                gain = 1.18
            if mode == "verse":
                # Short, percussive vowels with a lighter pickup.
                gain *= .86 if fresh else 1
                body *= 1.12 - .26 * ease(t / .17)
            if last:
                if mode == "close" and t.size < .30 * FPS:
                    # Keep a voiced centre even on the short で and て before a rest.
                    body *= 1.08 * (.55 + .45 * ease(left / .065))
                    continue
                fall = 1.45 if mode == "close" else .85
                bend[a:b] -= fall * (1 - ease(left / .125))
                body *= .28 + .72 * ease(left / (.24 if mode == "close" else .13))
            if t.size > .55 * FPS:
                # Open out, then thin to a thread as the vibrato speeds up.
                body *= 1 + .16 * np.sin(np.pi * 1.4 * t / (t + left))
                body *= 1 + .055 * np.sin(2 * np.pi * phase) * ease((t - .25) / .3)
            body *= gain

    pitch = gaussian_filter1d(pitch, (.031 if mode == "close" else .026) * FPS)
    detail = gaussian_filter1d(np.clip(raw - pitch, -1, 1), 1.5)
    pitch += gaussian_filter1d(bend, 1) + keep * detail
    q.f0 = np.where(voiced, 440 * 2 ** ((pitch - 69) / 12), 0).tolist()
    q.volume = volume.tolist()


def delivery(**kw):
    """-> the (version, edit) pair for mix["tune"]"""
    kw = dict(keep=0.28, vib=0.16, rate=5.4, scoop=0.5, level=1.0) | kw
    version = TAKE + (LEAD_TAKE if "mode" in kw else "")
    if kw.get("mode") == "close":
        version += CLOSE_TAKE
    return version + repr(sorted(kw.items())), partial(tune, **kw)


def timing(section, notes):
    """Move syllable boundaries in beats, preserving rests and phrase endings."""
    for prev, note in zip(notes, notes[1:]):
        if abs(prev.t + prev.d - note.t) > .001 or min(prev.d, note.d) < .3:
            continue
        delta = 0
        if section.name.startswith("verse"):
            delta = .058 if note.t % 1 else -.025
        elif section.name == "bridge":
            delta = .075 if note.d >= 1 else -.035
        elif section.name.startswith("pre"):
            delta = .045 if note.t % 1 else 0
        else:
            # Hold back the second pull. Rush the last four syllables into ない.
            beat = note.t % 32
            if beat <= 6:
                delta = {.5: -.045, 1: .04, 2: .08, 2.5: .03, 3: -.03, 6: .045}.get(beat, 0)
            if note.t >= 53 and 5 < note.t % 16 < 8:
                delta = -.05
        prev.d += delta
        note.t += delta
        note.d -= delta


def phrasing(section):
    """Follow the arc of the lyric. Preserve the backing voices' original takes."""
    def select(start):
        beat = round(section.beat(start - PRE))
        name = section.name
        if name.startswith("verse"):
            mode, vib, rate, scoop = "verse", .21, 5.7, .85
        elif name == "bridge" or (name == "quiet" and beat < 37):
            mode, vib, rate, scoop = "close", .33, 4.65, 1.2
        elif name.startswith("pre"):
            mode, vib, rate, scoop = "rise", .34, 5.1, .95
        elif name == "quiet":  # せえの
            mode, vib, rate, scoop = "call", .12, 5.8, 1.6
        else:
            mode, vib, rate, scoop = "belt", .38 if name == "final" else .29, 5.25, 1.15
            if beat >= 48:
                scoop = 1.8
        return delivery(mode=mode, vib=vib, rate=rate, scoop=scoop, keep=.43, level=.9)
    return select


def blend(amount, section=None):
    """Mix breath from the softer styles into the clear one: 0 = clear, 1 = close to the ear."""
    def f(start, render):
        clear = render(SINGER)
        close = False
        if section:
            beat = section.beat(start - PRE)
            close = (section.name == "bridge" and (beat < 15 or beat > 47)) or (section.name == "quiet" and beat < 15)
            if section.name == "quiet" and beat > 37:
                return clear
        if not amount:
            return clear
        soft = render(WHISPER if close else BREATHY)
        n = max(len(clear), len(soft))
        clear, soft = (np.pad(x, (0, n - len(x))) for x in (clear, soft))
        # Two styles share the pitch curve but not the phase: cross over in frequency instead of adding them up.
        cut = signal.butter(2, 1500, "lowpass", fs=SR, output="sos")
        top = clear - signal.sosfiltfilt(cut, clear)
        breath = soft - signal.sosfiltfilt(cut, soft)
        if close:
            # Let the whisper take over the release, leaving a pitched core.
            tail = ease((np.arange(n) - n + .72 * SR) / (.38 * SR))
            if section.name == "quiet" and beat > 7:
                tail *= .3
            return clear * (.84 - .48 * tail) - .30 * top + (.85 + .52 * tail) * breath
        return clear - amount * .8 * top + amount * .75 * breath
    return f


def tame(x):
    """Pull back 2.2-4.5 kHz only while it dominates the vowel."""
    dry = x[:, 0]
    band = signal.sosfiltfilt(signal.butter(2, [2200, 4500], "bandpass", fs=SR, output="sos"), dry)
    n = int(0.05 * SR)
    whole, bright = uniform_filter1d(dry ** 2, n), uniform_filter1d(band ** 2, n)
    excess = np.clip((bright - 0.10 * whole) / (whole + 1e-4), 0, 0.3)
    y = dry - band * uniform_filter1d(1.3 * excess, n)
    # Keep the whisper airy but take the edge off isolated S sounds.
    air = signal.sosfiltfilt(signal.butter(2, 5700, "highpass", fs=SR, output="sos"), dry)
    hiss = uniform_filter1d(air ** 2, n // 2)
    reduction = np.clip((hiss - .2 * whole) / (whole + 1e-4), 0, .35)
    return np.repeat((y - air * reduction)[:, None], 2, axis=1)


def lead_fx(section, part):
    """Close centre, moving double, and word-length sends into the gaps."""
    def f(x):
        x = tame(x)
        x = .74 * x + .26 * drive(x, 4)
        close = section.name in ("bridge", "quiet")
        wide = eq(spread(x), [("hp", 450), ("lp", 6500)])
        x += (.12 if close else .2) * wide
        spans = []
        notes = part.notes
        for i, note in enumerate(notes):
            end = note.t + note.d
            gap = i + 1 == len(notes) or notes[i + 1].t - end >= .49
            if section.name == "quiet" and end > 37:
                continue
            if gap or note.d >= 1.5:
                # Include the consonant on a short word, just the release on a hold.
                e = section.time(end) + PRE
                spans.append((e - .38, e))
        if close:
            x = shimmer(x, .19, "hall")
        if section.name == "quiet":
            # Pull an airy reverse tail into the last solo せえの. Stop just before the S.
            i = round((PRE + section.time(38)) * SR)
            length = round(.82 * SR)
            seed = eq(x[i:i + length], [("hp", 650), ("lp", 5500)])
            swell = reverb(seed[::-1], "plate")[:length][::-1]
            fade = np.sin(np.linspace(0, np.pi, length)) ** 1.8
            x[i - length:i] += .56 * swell * fade[:, None]
        if spans:
            x = throw(x, spans, .75 * 60 / section.bpm(0), .48, .62 if close else .49, tone=(550, 4900), tuck=.84)
        return x
    return f


def spread(x):
    """Two short, slowly moving delays: a wide double from one take."""
    t = np.arange(len(x)) / SR
    y = np.empty_like(x)
    for c, (d, r) in enumerate(((0.013, 0.31), (0.021, 0.43))):
        y[:, c] = np.interp(t - d - 0.0011 * np.sin(2 * np.pi * r * t + c * 2), t, x[:, 0], left=0)
    return y


def double(x):
    """Keep the second take solid in mono, put the drifting delays in the sides."""
    wide = spread(x)
    return x + .68 * (wide - wide.mean(axis=1, keepdims=True))


def ride(section, points):
    """Gain automation in dB: [(beat, dB), ...]"""
    def f(x):
        ts, gs = [section.time(b) + PRE for b, _ in points], [g for _, g in points]
        return x * db(np.interp(np.arange(len(x)) / SR, ts, gs))[:, None]
    return f
