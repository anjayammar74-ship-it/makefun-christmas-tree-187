#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Writes the tree's single complaint line to /output/entry.txt, the exact
path and format the competition gate reads (UTF-8, 1-200 characters).
Standard library only, no stdin, no network.
"""

import os

LINE = (
    "Twenty-four nights I've held 214 bulbs, 37 glass balls and a star "
    "that leans left, and at 6:04 a.m. you thank Santa for the bike "
    "under me."
)


def main() -> None:
    # Gate guard: the line must stay one line inside the 200-char cap.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
