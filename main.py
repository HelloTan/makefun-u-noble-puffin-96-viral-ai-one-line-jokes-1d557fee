#!/usr/bin/env python3
"""Viral AI One-Line Jokes.

Writes one original one-line joke to /output/entry.txt — a single
line, one sentence, at most 280 characters, as the bounty's gate
requires.

The joke: a smoke detector and an AI team up against their owner.
The detector screams every time he cooks; the AI, instead of helping,
files a formal incident report blaming him — "Human Error, Again".
The humour is the reversal: the machines are not malfunctioning, they
are collaborating, and the punchline is a quoted document title that
reframes the whole scene as a workplace incident with the human as
the fault.

Deterministic: the text is a constant, so every run writes
byte-identical output. No network, no input files, no dependencies
beyond the standard library. Everything the program runs is in this
repository.
"""

import os

# The entry: one sentence, one line.
JOKE = (
    "My smoke detector and my AI teamed up: one screams every time I "
    "cook, the other files an incident report titled 'Human Error, "
    "Again'."
)

OUT = "/output/entry.txt"
MAX_CHARS = 280


def check_gate(text: str) -> None:
    """Fail loudly if the text would fail the bounty's sealed gate:
    UTF-8 text of 1 to 280 characters, not only white space, one line.
    A bad edit must break the build here, never ship silently.
    Explicit raises, not asserts: asserts vanish under `python3 -O`,
    and this gate must hold whatever flags the runner uses."""
    encoded = text.encode("utf-8")  # raises on non-UTF-8
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"{len(text)} chars, gate is 1..280")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if len(encoded) != len(text):
        raise ValueError("non-ASCII bytes would cost the tie-break")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be one sentence")


def main() -> None:
    text = JOKE
    check_gate(text)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    # No trailing newline: the gate counts characters 1-280, and the
    # ranking tie-break favours the smaller text, so the file holds
    # exactly the line, nothing else.
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
