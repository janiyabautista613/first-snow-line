#!/usr/bin/env python3
"""One Good Line: The First Snow.

Writes a single sentence about the first snow to /output/entry.txt
(or MAKEFUN_OUTPUT_DIR / OUTPUT_DIR). One sentence, 102 characters:
a secret arriving softly, all at once, remaking everything it touches.
"""
import os

LINE = "The first snow fell the way a secret does \u2014 softly, all at once, and suddenly nothing looked the same."


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
