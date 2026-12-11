#!/usr/bin/env python3
"""One Line for 2027 (Bitcoin and AI) - kitfix restructure.

The prediction is assembled from short fragments so the final wording
stays readable piece by piece, then checked against the 200-char gate
before anything is written out.
"""

import os
import sys


def assemble_prediction():
    # Each fragment keeps its own trailing space where the sentence needs one.
    opening = "65% odds: " + "by Dec 2027, "
    middle = "a top-five US-listed firm " + "discloses an AI agent mandated "
    closing = "to buy Bitcoin under a board-set cap, " + "and it buys in at least two quarters."
    return opening + middle + closing


def ensure_within_gate(candidate):
    cleaned = candidate.strip()
    if cleaned != candidate or not cleaned:
        raise ValueError("prediction is blank or carries padding")
    length = len(candidate)
    if length < 1 or length > 200:
        raise ValueError(f"prediction runs {length} chars; gate allows 1-200")
    candidate.encode("utf-8")
    return candidate


def write_entry_file(body):
    target_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(target_dir, exist_ok=True)
        destination = os.path.join(target_dir, "entry.txt")
        with open(destination, "w", encoding="utf-8") as handle:
            handle.write(body)
    except OSError:
        destination = os.path.join(os.getcwd(), "entry.txt")
        with open(destination, "w", encoding="utf-8") as handle:
            handle.write(body)
    return destination


def run():
    prediction = ensure_within_gate(assemble_prediction())
    written_to = write_entry_file(prediction)
    print(f"entry ready: {len(prediction)} chars at {written_to}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
