#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the entry text to /output/entry.txt (the grader's path) and to
entry.txt beside this file (local determinism check).
"""

import os

ENTRY = "Day 7 without water. My bottom leaf just filed for separation from the stem. I signed as witness."


def self_check():
    """Gate: max 20 words per competition.yaml, 1-140 chars, UTF-8, non-empty,
    and the written entry.txt must match ENTRY byte for byte (when readable —
    on the grader's read-only /bot the local copy may not exist)."""
    words = ENTRY.split()
    assert 1 <= len(words) <= 20, f"word count {len(words)} out of range"
    assert 1 <= len(ENTRY.encode("utf-8")) <= 140, "char count out of range"
    assert ENTRY.strip(), "entry is blank"
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
            assert f.read() == ENTRY, "entry.txt does not match ENTRY"
    except OSError:
        pass  # read-only /bot on the grader: local copy absent, skip match check


def main():
    # Grader path.
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    # Local copy, same bytes (optional: skipped on the grader's read-only /bot).
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass  # read-only /bot on the grader: local copy is optional
    self_check()


if __name__ == "__main__":
    main()
