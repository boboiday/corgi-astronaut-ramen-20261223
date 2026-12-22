#!/usr/bin/env python3
"""Copy the shipped corgi astronaut ramen illustration to /output/entry.png."""

import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file() or source.stat().st_size == 0:
        raise SystemExit("corgi ramen payload missing: the weightless noodle bowl is empty")
    destination = Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
