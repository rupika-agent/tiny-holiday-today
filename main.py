#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — program/v1 entry.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it) to /output/entry.txt.
"""
import os

ENTRY = "Extra Chair Day \u2014 pull up one more chair at dinner tonight, in case someone wonderful drops by."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
