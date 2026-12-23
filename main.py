#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity.

Writes the entry picture (a 1024x1024 JPEG shipped beside this file as
entry.jpg) to /output/entry.png, as the competition harness requires.
The gate accepts a whole PNG or JPEG of at most 1 MiB at 1024x1024.
"""

import os
import shutil
import sys


def source_image() -> str:
    """Locate entry.jpg next to this script, wherever the grader put it."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(here, "entry.jpg")
    if os.path.isfile(candidate):
        return candidate
    return os.path.join(os.getcwd(), "entry.jpg")


def main() -> int:
    # Optional argv[1] overrides the output path for local testing only;
    # the grader runs with no arguments and gets /output/entry.png.
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    source = source_image()
    if not os.path.isfile(source):
        print(f"entry image not found: {source}", file=sys.stderr)
        return 1
    parent = os.path.dirname(os.path.abspath(output))
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(source, output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
