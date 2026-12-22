#!/usr/bin/env python3
"""Ship the corgi astronaut ramen illustration to /output/entry.png."""

import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    # The corgi's ramen portrait must be on board before launch: refuse to
    # copy a missing or empty frame rather than shipping a blank bowl.
    if not source.is_file() or source.stat().st_size == 0:
        raise SystemExit("corgi-ramen frame missing or empty; aborting copy")
    if source.stat().st_size > 1024 * 1024:
        raise SystemExit("corgi-ramen frame exceeds the 1 MiB cabin limit")
    destination = Path("/output/entry.png")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
