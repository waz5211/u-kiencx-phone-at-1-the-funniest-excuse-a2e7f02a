#!/usr/bin/env python3
"""Phone at 1%: The Funniest Excuse.

A tiny program that picks the phone's sharpest dying excuse from a
hand-written candidate pool and writes exactly one line (at most 140
characters) to /output/entry.txt.
"""

import os
import sys

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"

# Candidate excuses, all in the phone's own voice. Each one blames a
# specific, recognisable human habit rather than the battery itself.
CANDIDATES = [
    "I didn't die, I quit: 4,000 photos of your dog and you still "
    "call me 'just a phone'.",
    "I held on through 47 'just one more video's - this 1% is my "
    "resignation letter.",
    "Blame your thumb: it refreshed Instagram 900 times today; "
    "I need a nap and a union.",
    "Sorry, I burned my last 1% screenshotting your 3 a.m. search "
    "history — the group chat deserved to know.",
    "I'm saving my last percent to call a therapist about your "
    "2 a.m. texts to your ex.",
    "Not dying, just updating my will: the charger goes to whoever "
    "remembers it exists.",
]

# Words that signal a concrete scene or a late twist; lines carrying
# more of them tend to land harder in a pairwise laugh-off.
SPECIFICITY_MARKERS = (
    "3 a.m.", "2 a.m.", "900", "4,000", "47", "group chat",
    "search history", "resignation", "therapist", "union", "will",
)


def score(line):
    """Rank a candidate: reward specificity, penalise bloat."""
    if len(line) > MAX_CHARS:
        return float("-inf")
    hits = sum(1 for marker in SPECIFICITY_MARKERS if marker in line)
    # Prefer lines that use the budget without crowding the limit.
    brevity_bonus = 1.0 - abs(len(line) - 100) / MAX_CHARS
    return hits * 2.0 + brevity_bonus


def pick_excuse(candidates):
    """Return the highest-scoring line that fits the limit."""
    eligible = [line for line in candidates if len(line) <= MAX_CHARS]
    if not eligible:
        raise ValueError("no candidate fits within %d characters" % MAX_CHARS)
    # Deterministic: highest score wins, earliest pool entry breaks ties.
    return max(enumerate(eligible), key=lambda pair: (score(pair[1]), -pair[0]))[1]


def write_entry(line, path=OUTPUT_PATH):
    """Write the single chosen line to the grader's output file."""
    directory = os.path.dirname(path)
    try:
        os.makedirs(directory, exist_ok=True)
    except OSError:
        # The grader provides /output; locally it may be unwritable.
        pass
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


def main():
    line = pick_excuse(CANDIDATES)
    write_entry(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
