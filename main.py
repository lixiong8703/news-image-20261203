#!/usr/bin/env python3
"""news-image-20261203 entry (Python 3.13, standard library only).

Copies the front-page image this repository holds to /output/entry.png.
The image itself (entry.png) is the entry: a 1024x1024 editorial front page
drawn in code with PIL from verified 3 December 2026 reporting — Warren
Buffett dies at 96; Kim Jong Un in Beijing; 224 dead in the Mauritania
migrant-boat disaster; India's Lok Sabha passes the Delimitation Bill.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

SRC_NAME = "entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    """Width/height from a PNG IHDR, or None when the file is not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SRC_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, SRC_NAME))
    # The gate refuses a picture past its limits; report them on stderr so a
    # local run shows it before submission (the copy happens either way).
    problems = []
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        problems.append(f"picture cap: {SRC_NAME} is {size:,} bytes (max {MAX_BYTES:,})")
    dims = png_size(src)
    if dims is None:
        problems.append(f"picture: {SRC_NAME} is not a PNG")
    elif dims[0] > MAX_SIDE or dims[1] > MAX_SIDE:
        problems.append(
            f"picture cap: {SRC_NAME} is {dims[0]}x{dims[1]} pixels (max {MAX_SIDE}x{MAX_SIDE})"
        )
    if problems:
        print(f"main.py: copied {SRC_NAME} ({size:,} bytes), but the gate refuses it:", file=sys.stderr)
        for line in problems:
            print(f"  {line}", file=sys.stderr)


if __name__ == "__main__":
    main()
