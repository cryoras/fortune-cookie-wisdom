#!/usr/bin/env python3
"""Fortune Cookie Wisdom for Developers (make.fun mini bounty).

Writes one original fortune-cookie line for a software developer to
/output/entry.txt. Deterministic, standard library only, no network.
"""

import os
import sys

ENTRY = "A passing test is a small fortune; a flaky one is the universe asking twice."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"gate fail: entry is {len(text)} chars, must be 1-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Round-trip check: what landed on disk must be exactly the entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        if f.read() != text:
            print("gate fail: written text differs from entry", file=sys.stderr)
            return 1
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
