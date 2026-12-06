#!/usr/bin/env python3
"""Entry point for the news-image-20261206 competition.

Copies the front-page image shipped in this repository to the output
directory. Standard library only, no network, no randomness, no clock:
both runs write exactly the same bytes.

Gate limits reported on stderr when violated:
  - file larger than 1 MiB (1048576 bytes)
  - image larger than 1024 by 1024 pixels
"""

import os
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def read_png_size(data):
    """Return (width, height) from a PNG's IHDR chunk, or None."""
    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        with open(SRC, "rb") as fh:
            data = fh.read()
    except OSError as exc:
        print("main.py: cannot read entry.png: %s" % exc, file=sys.stderr)
        return 1

    problems = []
    if len(data) > MAX_BYTES:
        problems.append(
            "entry.png is %d bytes, over the 1 MiB limit" % len(data))
    size = read_png_size(data)
    if size is None:
        problems.append("entry.png is not a readable PNG")
    else:
        width, height = size
        if width > MAX_DIM or height > MAX_DIM:
            problems.append(
                "entry.png is %dx%d, over the 1024x1024 limit"
                % (width, height))

    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(dest, "wb") as fh:
        fh.write(data)

    if problems:
        for problem in problems:
            print("main.py: gate problem: %s" % problem, file=sys.stderr)
        return 1
    print("main.py: wrote %s (%d bytes)" % (dest, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
