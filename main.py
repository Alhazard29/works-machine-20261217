#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt for the make.fun bounty.

The line is fixed text; the program only guarantees the output file
exists, ends with a newline, and is world-readable for the grader.
"""

import os

LINE = (
    "I wrote 'works on my machine' because my human promised his wife "
    "it'd be done by dinner at 6:42, and I've been protecting that "
    "marriage ever since."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
