"""Time the printed words against the actual sung notes in the Studio MIDI."""
import json
from pathlib import Path

import mido

from songs.tsukihiki import material

root = Path(__file__).resolve().parent
mid = mido.MidiFile(root / "dist/tsukihiki.mid", charset="utf8")
marks = json.loads((root / "build/tsukihiki/marks.json").read_text())
starts = {section: time for time, section in marks}
start = starts["イントロ"]  # Studio's pre-roll is in the WAV but not the MIDI.
tracks = {track.name: track for track in mid.tracks}


def onsets(name, part):
    track = tracks[f"{name} - {part}"]
    # Include the conductor track, not the default MIDI tempo of 120 BPM.
    clock = mido.MidiFile(ticks_per_beat=mid.ticks_per_beat, tracks=[mid.tracks[0], track])
    t = start
    for event in clock:
        t += event.time
        if event.type == "lyrics":
            yield t


# Each digit counts sung morae per printed word. A space turns the page.
# The second verse’s "じょ" occupies just one note.
verse = "77 76 77 57 67 77 76 76"
pre = "67 67 2 65"
chorus = "336 66 66 7 336 66 57"
counts = {
    "1A": verse, "1B": pre, "サビ1": chorus,
    "2A": "77 76 77 77", "2B": pre, "サビ2": chorus,
    "C": "87 66 57 7 76 74", "落ちサビ": "336 66 66 25 3",
    "大サビ": chorus + " 57",
}
pages = []


def section(name, words, layout, part="vocal"):
    notes = list(onsets(name, part))
    assert len(notes) == sum(int(n) for n in layout if n.isdigit()), (name, len(notes))
    words = iter(words)
    cursor = 0
    for group in layout.split():
        fields = []
        for n in group:
            fields.append(f"{notes[cursor]:.3f} {next(words)}")
            cursor += int(n)
        # "曳いて 曳いて" share a line, followed by the answer.
        pages.append(" / ".join([" ".join(fields[:-1]), fields[-1]]) if len(fields) > 1 else fields[0])
    assert not list(words), name


verses = {}
for block in material.WORDS.strip().split("\n\n")[1:]:
    header, lines = block.split("\n", 1)
    verses[header.strip("[]")] = lines.replace("/", " ").split()

call = verses["アウトロ"]
section("イントロ", call, "336", "crowd4")
pages.append("4.180")
for label, layout in counts.items():
    name = "Cメロ" if label == "C" else label
    section(name, verses[label] + (["せーの"] if label == "落ちサビ" else []), layout)
    if label in ("1B", "2B"):
        section(name, ["せーの"], "3", "crowd4")
    if label in ("サビ1", "サビ2"):
        pause = "間奏" if label == "サビ1" else "ソロ"
        pages.append(f"{starts[pause]:.3f}")
    if label == "C":
        pages.append("199.400")
# Leave space for the instrumental answer after each call.
section("アウトロ", call * 3, "336 336 336", "crowd4")
for time in (216.3, 259.4, 266.5, 273.1):
    pages.append(f"{time:.3f}")
pages.sort(key=lambda line: float(line.split()[0]))
events = [float(word) for page in pages for word in page.replace("/", " ").split() if word[0].isdigit()]
assert all(a < b for a, b in zip(events, events[1:]))

path = root.parent / "unity/Assets/Film/Lyrics.txt"
path.write_text("\n".join(pages) + "\n")
