#!/usr/bin/env python3
"""Ship the corgi astronaut ramen illustration to /output/entry.png."""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        source = os.path.join(os.getcwd(), "entry.png")

    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)

    if not os.path.isfile(source) or os.path.getsize(source) == 0:
        raise SystemExit("corgi ramen payload missing: shipped entry.png not found beside main.py")

    destination = os.path.join(output_dir, "entry.png")
    if os.path.abspath(source) != os.path.abspath(destination):
        shutil.copyfile(source, destination)
    return 0


if __name__ == "__main__":
    sys.exit(main())
