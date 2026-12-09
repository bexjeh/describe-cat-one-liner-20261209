#!/usr/bin/env python3
"""Describe Your Cat in One Line - make.fun entry.

Writes one line describing a single, very specific cat to entry.txt
in the output directory. Standard library only, deterministic.
"""

import os

LINE = "Miso, my one-eyed ginger with a kinked tail, headbutts the bedroom door at 3:58 a.m. until it swings open, then eats the basil down to the stems, naps in the empty pot, and purrs over the wreckage."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
