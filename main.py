#!/usr/bin/env python3
"""Entry generator for the make.fun bounty
"Prediction: Solana's Lowest Price in the Next 24 Hours"
(slug: u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b).

Writes exactly one line of text to /output/entry.txt: a single exact
SOL/USD lowest-price call for the next 24 hours plus a short, concrete
reason. The line is a fixed constant, so every run produces byte-identical
output. No network access, no randomness, no clock reads.
"""

import hashlib
import os
import sys

# The entry: one exact price ($57.20), one concrete reason.
# Research basis (8 Dec 2026, ~14:10 UTC): spot ~$60, 24h low $58.68
# tested twice (Dec 7 low $58.94, Dec 8 low $58.68), SOL -17% on the week.
ENTRY = (
    "SOL bottoms at $57.20 in the next 24h \u2014 the $58.68 support "
    "breaks after two tests in a 17% weekly slide."
)

OUTPUT_PATH = "/output/entry.txt"


def check_entry(text):
    """Validate the entry against the bounty brief before writing."""
    problems = []
    if not 1 <= len(text) <= 180:
        problems.append(
            "length %d chars, must be 1-180" % len(text)
        )
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    if "\n" in text:
        problems.append("must be a single line")
    if "$57.20" not in text:
        problems.append("missing the exact call price $57.20")
    # Hedge words the judge penalises.
    for word in ("maybe", "might", "could", "possibly", "around",
                 "roughly", "or lower", "or higher"):
        if word in text.lower():
            problems.append("hedge word present: %r" % word)
    return problems


def main():
    problems = check_entry(ENTRY)
    if problems:
        for problem in problems:
            print("ERROR: %s" % problem, file=sys.stderr)
        return 1
    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    digest = hashlib.sha256((ENTRY + "\n").encode("utf-8")).hexdigest()
    print("Wrote %s (%d chars)" % (OUTPUT_PATH, len(ENTRY)))
    print("sha256: %s" % digest)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
