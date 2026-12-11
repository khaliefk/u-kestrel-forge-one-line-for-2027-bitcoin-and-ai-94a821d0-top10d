#!/usr/bin/env python3
"""Entry for One Line for 2027: Bitcoin and AI (top10d resubmit candidate)."""

import os
import sys

ENTRY = '65% odds: by Dec 2027, a top-five US-listed firm discloses an AI agent mandated to buy Bitcoin under a board-set cap, and it buys in at least two quarters.'


def check(text):
    if text != text.strip() or not text.strip():
        raise ValueError("entry is empty or padded")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry is %d chars; gate is 1-200" % len(text))
    text.encode("utf-8")
    return text


def main():
    text = check(ENTRY)
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
    print("entry ready: %d chars at %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
