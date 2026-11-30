#!/usr/bin/env python3
"""Washing-machine one-liner entry.

Writes a single first-person line, in the washing machine's voice, to
/output/entry.txt (or to the path given as argv[1] / ENTRY_OUT).
Final line chosen by pairwise mock-judge (see BUILD-NOTES.md).
"""

import os
import sys

LINE = "Every coin you leave in your pocket is a bet, and I am the only slot machine in the house that never pays out."


def main() -> int:
    out = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
