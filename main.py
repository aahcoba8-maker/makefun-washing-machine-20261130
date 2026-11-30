#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say — make.fun entry.

Writes one short first-person line from the washing machine to entry.txt.
The grader runs this with the repo mounted read-only and MAKEFUN_OUTPUT_DIR
set; fall back to the script directory only when unset.
"""
import os

LINE = ("You put a red sock in with the whites. "
        "I did what had to be done.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.dirname(os.path.abspath(__file__))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
