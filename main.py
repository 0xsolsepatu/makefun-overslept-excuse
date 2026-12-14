#!/usr/bin/env python3
"""Write one oversleeping excuse to the make.fun output file."""

import os
from pathlib import Path

LINE = "Sorry, my cat slept on my phone at 6:30 and butt-snoozed my alarm—she looked very pleased with herself."


def main() -> None:
    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
