#!/usr/bin/env python3
"""The Moon files its review of Earth: four billion years of watching
tides, and one verdict about the lights below. This program writes that
single review line to /output/entry.txt. It reads nothing, reaches no
network, and writes the same bytes on every run.
"""

from pathlib import Path

HEAD = "Four billion years of tides, and the best you have done is "
TAIL = "invent a light bright enough for me to see you staring back."
REVIEW = HEAD + TAIL
CEILING = 140

DEST = Path("/output") / "entry.txt"


def publish():
    # The scorer only counts a review of 1 to 140 characters.
    assert 1 <= len(REVIEW) <= CEILING, "review must stay within 1-140 characters"
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    publish()
