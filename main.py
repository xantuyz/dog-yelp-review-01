#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.

Writes a single one-line dog's Yelp review to entry.txt.
Stdlib only.
"""

import os
import sys

REVIEW = (
    "★★★★★ Dropped cheese landed beside my paw, still warm. "
    "I sniffed it once, then swallowed the evidence. "
    "Service was grate."
)


def main() -> int:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = REVIEW.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
