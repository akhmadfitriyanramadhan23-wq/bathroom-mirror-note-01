#!/usr/bin/env python3
"""Write one bathroom-mirror sticky note to /output/entry.txt.

Deterministic, standard library only. The note is 111 of the 140
characters the gate allows: short enough to read at a glance, with
the toothbrush accusation landing last. When /output is not writable
(local smoke test), falls back to ./output/entry.txt beside this file.
"""

import os

ENTRY = (
    "Morning, gorgeous \u2014 pillow hair and all. Coffee's on. "
    "And for the 214th morning running, that is MY toothbrush."
)


# Why this note, beat by beat. The reader is half awake, toothbrush
# already in hand, staring at the worst version of their own face, so
# the note opens by contradicting the mirror: "gorgeous" first, before
# any teasing, because the warmth has to land before the joke does.
# "Pillow hair and all" proves the writer actually saw this exact
# morning face and chose it anyway; a generic compliment could have
# been written for anyone, but pillow hair belongs to one person at
# one sink. The middle beat is pure care with no punchline attached:
# coffee already on means somebody got up first and thought of you,
# which is the whole emotional payload of a mirror note in three
# words. Then the turn. Every shared bathroom has one small, stupid,
# recurring crime, and the stolen toothbrush is the most universal of
# them: harmless, deniable, and somehow still happening after years.
# Counting it to the 214th morning turns a complaint into a history;
# nobody tallies a stranger's toothbrush, so the number quietly says
# this has been a shared sink for a long time and the writer is not
# actually going anywhere. The capital MY is how a real person writes
# on a sticky note when the pen has to do the shouting, and ending on
# the flat accusation instead of explaining the joke lets the reader,
# toothbrush in mouth, convict themselves. The three beats are paced
# for one bleary glance — compliment, coffee, caught — and nothing
# here needs unpacking at 7 a.m.

def main() -> None:
    text = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
