"""One-line excuse for being late to work.

The joke is a small workplace inversion: the bus ran so
late that the excuse itself reached the office first,
clocked in, and began the shift in its author's place.
Written as a single plain-text line to /output/entry.txt.
"""

import os

# Built in spoken beats: apology, cause, then the twist.
BEATS = (
    "Sorry I'm late:",
    "my bus was so delayed",
    "my excuse got here first, clocked in,",
    "and started my shift without me.",
)

MAX_CHARS = 140  # gate from the bounty kit


def build_line() -> str:
    line = " ".join(BEATS)
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"{len(line)} chars, gate is {MAX_CHARS}")
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(build_line())


if __name__ == "__main__":
    main()
