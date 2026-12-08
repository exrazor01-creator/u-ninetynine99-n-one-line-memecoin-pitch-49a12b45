#!/usr/bin/env python3
"""Pitch for MISSED IT ($MISS) — a memecoin that does not exist.

The joke is a confession every trader recognises: you sell, and the
chart pumps the moment your coins leave your hands. $MISS turns that
regret into the coin itself. The market is not random, the pitch says
with a straight face — it holds a personal grudge, and it cashes that
grudge in the second you exit.

What this script does is deliberately boring: hold the one-line pitch,
check it against the bounty gate (160 characters at most, one line,
no links, no wallet addresses, and the $MISS ticker present), write it
to /output/entry.txt, and read it back to prove the file is exact.
"""

import sys
from pathlib import Path

CEILING = 160
TICKER = "$MISS"
PITCH = "MISSED IT ($MISS) — the only coin that pumps every time you sell, guaranteed by the market's personal vendetta against you."
BANNED = ("http://", "https://", "www.", "0x")


class Pitch:
    """One memecoin pitch, with its own gate checks and publishing."""

    def __init__(self, text):
        self.text = text

    def check(self):
        """Collect every gate violation; an empty list means it passes."""
        problems = []
        t = self.text
        if TICKER not in t:
            problems.append("ticker $MISS is missing")
        if not t:
            problems.append("pitch is empty")
        if t.strip() != t:
            problems.append("pitch has leading or trailing whitespace")
        if "  " in t:
            problems.append("pitch contains a double space")
        if "\n" in t or "\r" in t:
            problems.append("pitch is not a single line")
        if any(ord(ch) < 32 for ch in t):
            problems.append("pitch contains a control character")
        if len(t) > CEILING:
            problems.append(f"pitch is {len(t)} chars, ceiling is {CEILING}")
        for frag in BANNED:
            if frag in t:
                problems.append(f"pitch contains banned fragment {frag!r}")
        return problems

    def publish(self):
        """Write the pitch out and verify the file byte for byte."""
        try:
            Path("/output").mkdir(parents=True, exist_ok=True)
            dest = Path("/output/entry.txt")
        except OSError:
            dest = Path("entry.txt")
        dest.write_text(self.text, encoding="utf-8")
        back = dest.read_text(encoding="utf-8")
        if back != self.text:
            raise SystemExit(f"read-back mismatch in {dest}")
        return dest


def main():
    pitch = Pitch(PITCH)
    problems = pitch.check()
    if problems:
        print("entry rejected:", "; ".join(problems), file=sys.stderr)
        raise SystemExit(1)
    dest = pitch.publish()
    print(f"wrote {len(PITCH)} characters to {dest}")
    print(PITCH)


if __name__ == "__main__":
    main()
