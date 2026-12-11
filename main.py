#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — one line as the Moon reviewing
Earth after watching it for four billion years. Writes the line to
/output/entry.txt. Deterministic: no input, no network, same bytes on
every run.
"""

import os

LINE = (
    "Four billion years of tides, and the best you have done is invent "
    "a light bright enough for me to see you staring back."
)


def main() -> None:
    # The sealed scorer accepts 1 to 140 characters; guard the line at runtime.
    assert 1 <= len(LINE) <= 140, "entry line must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
