"""Instruments specific to 月曳き. Use the played events, including their timing and velocity."""

import numpy as np

from studio.mix import chorus, comp, drive, eq, shimmer
from studio.render import PRE, SR

TAU = 2 * np.pi
LAYERS = dict(kick=.30, kick_909=0, snare=.62, bass=.40, slap=.48, taiko=.80, moon=0, marimba=.48)


def hit(name, t, vel, rng, key):
    # Two envelopes on the same pitch sweep. The low tail can also play alone under the water.
    if name.startswith("kick"):
        phase = TAU * (49 * t + 1.45 * (1 - np.exp(-t / .025)) + .55 * (1 - np.exp(-t / .002)))
        if name == "kick_909":
            return np.sin(phase) * (1 - np.exp(-t / .024)) * np.exp(-t / .092)
        body = np.tanh(2.1 * np.sin(phase) * np.exp(-t / .063))
        return body + .16 * rng.normal(size=len(t)) * np.exp(-t / .002)
    if name == "taiko":
        # Deep skin and a slower, inharmonic ring under the wood attack.
        phase = TAU * ((74 if key == 45 else 111) * t + .85 * (1 - np.exp(-t / .023)))
        return (np.sin(phase) + .32 * np.sin(1.53 * phase)) * np.exp(-t / .093)
    # Snare wires open a little after the head. Ghost strokes have less wire and pitch drop.
    skin = np.sin(TAU * (181 * t + vel * .81 * (1 - np.exp(-t / .009))))
    noise = eq(rng.normal(size=len(t)), [("hp", 1700), ("lp", 11500)])
    wire = noise * vel * (.65 + .45 * np.exp(-t / .008)) * np.exp(-t / .062)
    return skin * np.exp(-t / .047) + wire


def pluck(name, t, phase, vel, near):
    # The wood in the verse and the glass that answers it share a struck FM transient.
    if name in ("bass", "slap"):
        bite = np.exp(-t / (.048 if name == "slap" else .10))
        mod = (.19 + .68 * vel * bite) * np.sin(phase)
        return np.tanh(1.65 * np.sin(phase + mod)) * (.7 + .3 * np.exp(-t / .18))
    glass = name == "moon"
    ratio = 2.006 if glass else 3.02
    index = (.15 + 1.4 * near if glass else 1.25) * vel
    mod = np.sin(phase * ratio) * index * np.exp(-t / (.085 if glass else .026))
    ring = .24 * np.sin(phase * (2.01 if glass else 4.02)) * np.exp(-t / .115)
    return (np.sin(phase + mod) + ring) * np.exp(-t / (.48 if glass else .13))


def layer(x, *, part, near, sample):
    """Blend the recorded attack with the synthesised body at a fixed RMS ratio."""
    name = part.name
    rng = np.random.default_rng(134)
    drum = part.drum or name == "taiko"
    out = np.zeros(len(x))
    for index, (a, b, key, v, note) in enumerate(part.played):
        i = round((PRE + a) * SR)
        vel = v / 110
        dur = b - a
        # Ring into the gaps between sixteenths, never across a chord or a written stop.
        if name in ("bass", "slap") and .2 <= note.d <= .5:
            next_on = part.played[index + 1][0] if index + 1 < len(part.played) else b
            change = next(t + d for t, d, _ in part.section.chart if t <= note.t < t + d)
            space = min(next_on, part.section.time(change)) - b
            dur += np.clip(space - .033, 0, .11 if name == "bass" else .064)
        release = .16 if name == "moon" else .046
        length = .5 if drum else dur + release
        dst = out[i:i + round(SR * length)]
        t = np.arange(len(dst)) / SR
        if drum:
            tone = hit(name, t, vel, rng, key)
        else:
            phase = TAU * 440 * 2 ** ((key - 69) / 12) * t
            tone = pluck(name, t, phase, vel, near)
            tone *= np.clip((length - t) / release, 0, 1) ** 2
        attack = .00045 if part.drum else .0025
        dst += vel ** 1.6 * tone * np.minimum(1, t / attack) * np.minimum(1, (length - t) / .006)
    y = out[:, None]
    if sample:
        y = y + x * (sample * np.sqrt(np.mean(y * y) / (np.mean(x * x) + 1e-12)))
    else:
        y = np.repeat(y, 2, axis=1)
    if name == "moon":
        y = chorus(y, .48, rate=.32, depth=.0018, base=.019)
        return shimmer(eq(y, [("hp", 330), ("lp", 1400 * 2 ** (2.6 * near))]), .19)
    if name == "marimba":
        return chorus(y, .28, rate=.42)
    if name in ("bass", "slap"):
        y = eq(y, [("hp", 37), ("ls", 75, -2)])
    return np.tanh(y * (1.5 if name == "snare" else 1.15))


def amp(x, *, lead=False):
    """Drive the whole chord through one amp so the notes interact on the attack."""
    x = eq(x, [("hp", 105), ("pk", 820, 3, .8), ("lp", 5700)])
    x = drive(x, 23 if lead else 18)
    x = eq(x, [("hp", 100), ("pk", 180, 4.5, 1.3), ("pk", 730, -3, 1),
               ("pk", 1750, 2, 1.6), ("lp", 5200), ("lp", 5500)])
    return chorus(x, .28, rate=.35, depth=.0025) if lead else x


def bus(x):
    # The engine applies its own final high shelf and peak limiter after assembly.
    x = eq(x, [("hp", 28), ("ls", 81, -2.7), ("pk", 720, -1.3, .7), ("pk", 3200, .8, .8), ("hs", 6200, 1.9)])
    x = comp(x, -12, 1.6, .027, .095)
    return x * .58 + drive(x, 2.5) * .42
