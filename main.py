#!/usr/bin/env python3
"""Pitch a Game in One Line - make.fun entry.

Writes one pitch line to /output/entry.txt: HALF-LIFE OF A LIE, where
every lie the player tells comes true in 24 hours, so the murder
must be solved before the player's own alibi does.

Why this pitch: the brief asks for one line of at most 140 characters
naming an original game and its hook, judged on originality, clarity
and how badly the editor wants to play. The hook is a whole system,
not a coat of paint: lying is the core verb, and every lie becomes
true a day later, so the player races their own words to solve the
case. The closing race against the alibi is the concrete moment of
play, and the line spends no word on genre filler.

Standard library only; fully deterministic.
"""

import os

PITCH = (
    "HALF-LIFE OF A LIE: every lie you tell comes true in 24 hours "
    "\u2014 solve the murder before your alibi does."
)

# The gate requires 1-140 characters of UTF-8 text, not only white
# space, in /output/entry.txt. The entry is one line, no newline.
if not 1 <= len(PITCH) <= 140:
    raise ValueError("entry must be 1-140 characters")
if PITCH.strip() != PITCH or "\n" in PITCH:
    raise ValueError("entry must be exactly one line")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
