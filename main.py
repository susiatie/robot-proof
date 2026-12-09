#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one single sentence (at most 25 words, 1-250 chars) proving the
writer is human to /output/entry.txt (the file the sealed scorer reads)
and prints the same sentence to stdout. Revised: entry.txt now holds the
line with no trailing newline, so the file length is exactly the line
length. Standard library only.
"""

import os

LINE = "I once argued with a self-checkout machine for forty minutes, lost, and apologized to it — no robot has ever been that petty."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
