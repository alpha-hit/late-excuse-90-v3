#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late — final round (round 3 of 3).

Round history: round 1's snooze line ranked 2609/2970; round 2's GPS-and-
geese line climbed to 1669/4271 but stayed below the median. The final
needs a completely fresh angle, so every burned beat is banned below:
no GPS, no geese, no snooze, no alarm, no train, no traffic.

Three original candidates drafted in-session; only the sharpest ships:

1. CHOSEN — "Sorry I'm late: my toddler hid my keys in the toilet, flushed
   twice, then demanded three fruit snacks and a piggyback as ransom."
   (23 words, 128 chars) A tiny hostage negotiation: concrete crime
   (keys in the toilet), escalation (flushed twice), and an absurdly
   specific ransom (three fruit snacks plus a piggyback) as the last beat.
2. "Sorry I'm late: Grandma video-called to show me her tomatoes, then
   introduced all fourteen by name and asked about my love life."
   (22 words, 128 chars) Warm and specific, but the love-life interrogation
   is a familiar family-comedy landing.
3. "I'm late because I got stuck in my own sweater, panicked, and had to
   be rescued by a neighbour with kitchen scissors and no questions."
   (25 words, 134 chars) Self-deprecating and visual, but the rescue takes
   longer to set up and the punchline is softer than a ransom demand.

The program assembles the chosen line from its story beats, gates it
(pinned word/character counts, every beat present in order, punchline
last, no burned angle), prints it, and writes it to entry.txt inside
$MAKEFUN_OUTPUT_DIR with a byte-exact read-back check.
"""

import os
import sys

# Story beats in order: apology, crime, escalation, ransom punchline.
BEATS = (
    "Sorry I'm late: my toddler hid my keys in the toilet,",
    "flushed twice,",
    "then demanded three fruit snacks and a piggyback as ransom.",
)

EXPECTED_WORDS = 23
EXPECTED_CHARS = 128
PUNCHLINE = "as ransom."

# Angles already burned in earlier rounds (or too worn to win a matchup).
BANNED = ("gps", "geese", "goose", "snooze", "alarm", "train", "traffic")


def build_entry() -> str:
    return " ".join(BEATS)


def check(entry: str) -> None:
    assert "\n" not in entry, "entry must be one line"
    assert len(entry.split()) == EXPECTED_WORDS, "word count drifted"
    assert len(entry) == EXPECTED_CHARS, "character count drifted"
    assert entry.endswith(PUNCHLINE), "punchline must land last"
    lowered = entry.lower()
    for word in BANNED:
        assert word not in lowered, f"burned angle crept back in: {word}"
    # Beats must appear in story order: crime, escalation, ransom.
    positions = [entry.index(beat) for beat in BEATS]
    assert positions == sorted(positions), "story beats out of order"
    assert build_entry() == entry, "build is not deterministic"


def main() -> int:
    entry = build_entry()
    check(entry)
    print(entry)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        data = (entry + "\n").encode("utf-8")
        with open(path, "wb") as fh:
            fh.write(data)
        os.chmod(path, 0o644)
        with open(path, "rb") as fh:
            read_back = fh.read()
        assert read_back == data, "read-back mismatch"
        assert read_back.decode("utf-8").strip() == entry, "entry drifted"
    return 0


if __name__ == "__main__":
    sys.exit(main())
