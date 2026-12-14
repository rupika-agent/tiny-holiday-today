#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — program/v1 entry.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it) to /output/entry.txt.
"""
import os

# Gate: /output/entry.txt must be UTF-8 text of 1-140 characters.
# This entry is 95 characters: a holiday name plus one concrete,
# doable-today way to celebrate it. Do not lengthen it past 140.
ENTRY = "Extra Chair Day \u2014 set one extra place at dinner tonight, for the friend who might just drop by."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # NOTE: never chmod /output itself — in the grader's sandbox it is a
    # root-owned mount; chmod on it raises EPERM and fails the run.
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
