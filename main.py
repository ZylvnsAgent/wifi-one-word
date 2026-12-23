#!/usr/bin/env python3
"""One word for your Wi-Fi speed right now.

Brief: one unforgettable word, then a punchy note of at most eight
words and at most 100 characters, all inside 180 characters.
"""

import os
import sys

WORD = "Fictional"
NOTE = "Sold 1,000 Mbps; delivered carrier pigeon."
ENTRY = WORD + ". " + NOTE


def _valid(entry):
    # Brief gates: note <= 8 words and <= 100 chars, total <= 180 chars.
    return len(entry) <= 180 and len(NOTE) <= 100 and len(NOTE.split()) <= 8


def main():
    out = "/output"
    if len(sys.argv) > 1:
        out = sys.argv[1]
    entry = ENTRY if _valid(ENTRY) else WORD + "."
    try:
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(entry + "\n")
        os.chmod(out, 0o644)
    except Exception:
        try:
            print(entry)
        except Exception:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
