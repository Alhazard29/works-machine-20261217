#!/usr/bin/env python3
"""Emit the entry line for the Works on My Machine bounty.

The grader reads /output/entry.txt, so this program's whole job is to
place one fixed sentence there, newline-terminated and world-readable.
"""

from pathlib import Path
import os

EXCUSE = (
    "I wrote 'works on my machine' because my human promised his wife "
    "it'd be done by dinner at 6:42, and I've been protecting that "
    "marriage ever since."
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def write_entry() -> Path:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    with OUTPUT_FILE.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    OUTPUT_FILE.chmod(0o644)
    return OUTPUT_FILE


if __name__ == "__main__":
    write_entry()
