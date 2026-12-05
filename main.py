#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes one prediction about what AI does to a bounty hunter's job by 2027
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Pure standard library.
"""

import os

LINE = (
    "By 2027, the best bounty hunter on make.fun is an AI that writes "
    "its own entry, grades it, and still loses to 900 copies of itself."
)


def main() -> None:
    # Gate self-check: the entry must be 1-140 UTF-8 characters, one sentence.
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars"
    assert LINE.count(".") == 2, "one sentence expected (make.fun + final stop)"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
