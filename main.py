#!/usr/bin/env python3
"""Write a tired wallet's one-line Yelp review of its owner."""

import os
from pathlib import Path

LINE = (
    "★☆☆☆☆ Would not get sat on again: stuffed Friday, emptied by Sunday "
    "on 2am impulse buys and a $14.99 meditation app he never opens, "
    "then patted at checkout like I'M the one who lost his money."
)


def main() -> None:
    # Gate guard: the bounty caps the line at 199 characters, one line only.
    assert len(LINE) <= 199 and "\n" not in LINE, f"line is {len(LINE)} chars"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
