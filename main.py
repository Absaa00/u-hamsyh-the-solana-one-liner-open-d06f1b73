#!/usr/bin/env python3
"""The Solana One-Liner Open.

Writes one line of copy pitching Solana as a network (what it does,
who it is for, what it enables) to /output/entry.txt, per the
program/v1 harness. Python standard library only, deterministic,
no network access.
"""

import os

LINE = (
    "On Solana, your payment settles before the barista finishes your "
    "coffee \u2014 thousands of transactions a second, for pennies, on one "
    "open network anyone can build on."
)


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry must be 1-200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
