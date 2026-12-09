#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say -- make.fun entry.

Writes one line, in the phone's own voice, to /output/entry.txt.
Stdlib only: the grader runs with no network and no third-party packages.
"""

import os

ENTRY = (
    "You unlocked me 47 times at 3 a.m. \u2014 at 2% battery I still lit up "
    "for you, and then you used me to google 'how to fall asleep'."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
