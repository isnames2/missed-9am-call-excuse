#!/usr/bin/env python3
"""Missed the 9 AM Call? Best One-Line Excuse Wins entry.

Writes one funny, believable line -- the excuse for missing a 9 AM call --
to /output/entry.txt. Pure Python standard library, no network access,
deterministic: the same bytes on every run.
"""

import os

ENTRY = "Sorry I missed the 9 AM \u2014 my smart lock decided 8:55 was a great time to update its firmware."


def main() -> None:
    # Gate self-check: the scorer requires 1-120 UTF-8 characters,
    # not only white space, a single line.
    # The joke: a lock that picks 8:55, five minutes before the call, to update.
    assert 1 <= len(ENTRY) <= 120, "entry must be 1-120 characters"
    assert ENTRY.strip() and "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
