"""Last chorus, a whole tone up, everybody on the rope, and the moon in front of them all."""
from . import blocks, material as m
from .band import Band


def make():
    k = m.K3
    b = Band("final", "大サビ", [(m.CH_X, k)], loud=-12.8, near=1.0)
    b.sing(1, m.CHX, m.CHX_L, k, (104, 106, 104, 106, 108, 106, 108, 110, 108, 112, 108), m.LCHX, double=True)
    for c in m.CROWD_X:
        b.crowd(*c, k)
    b.crowd(17, m.H2, m.HOOK, k, vel=102)
    blocks.chorus(b, k, 3, vel=1.04, strings=m.STR_X)
    b.moon(1, m.A, k + 12, 88), b.moon(9, m.A2, k + 12, 92)
    b.moon(17, "|".join(m.H2.split("|")[:2]) + "|", k + 12, 92)
    b.fill(16, kind="snare"), b.fill(20)
    # Leave the last はなしたく suspended in the air. All hands land together on な.
    for name, part in b.parts.items():
        if name == "vocal":
            continue
        floor = -8 if part.mix.get("vocal") else -23
        b.ride(name, [(68.3, 0), (68.8, floor), (71.78, floor), (71.98, 0)])
    return b.s
