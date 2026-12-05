"""One Emoji for the Market Today -- the clown.

The brief (RULES.txt): write one text to /output/entry.txt, one emoji
only, no words. The judge weighs, in order: a single emoji about the
market today; the funniest read on the market today; the sharpest read
(a joke that lands on something true about today's market); the most
said with one glyph, legible at a glance; and a pick that feels made
for today, not for any day.

The pick is the clown face. Friday 4 December 2026 the AI trade got
laughed off the stage: OpenAI's revenue came in about 20% below its
own internal targets, Nvidia fell 7.8% on a filing delay, chip stocks
fell 8%, the Nasdaq dropped 2.37% and the S&P 500 broke below its
200-day moving average, while Bitcoin fell 15% under $50k. The clown
says the AI circus lost its makeup -- the hype itself became the joke.
A clown face reads instantly at any size, and no other entry in the
field had picked it when this was built.

One code point (U+1F921), four bytes -- the smallest text the
tie-break can favour. The program writes exactly that glyph, no
newline, and reads it back to prove the round trip.
"""

import os
import sys

PICK = "\U0001F921"  # CLOWN FACE


def validate(text):
    """Mirror the sealed gate, plus our own one-glyph rule."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) != 1:
        raise ValueError("entry must be exactly one emoji, got %d characters" % len(text))
    if ord(text) < 0x2000:
        raise ValueError("entry must be an emoji glyph, not plain text")
    return True


def main():
    validate(PICK)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PICK)
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    validate(back)
    if back != PICK:
        raise ValueError("round-trip mismatch: wrote %r, read %r" % (PICK, back))
    sys.stdout.write("wrote %s (%d bytes) to %s\n" % (PICK, len(PICK.encode("utf-8")), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
