#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261206.

Copies the pre-drawn poster (entry.png, drawn fresh in this session by
draw_news.py) to /output/entry.png. Standard library only, no network.
Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(DST_DIR, "entry.png")

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    """Read width/height from a PNG's IHDR chunk (13 bytes after 8-byte sig)."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    return width, height


def main():
    problems = []
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        problems.append(f"picture cap: {size} bytes > {MAX_BYTES}")
    dims = png_size(SRC)
    if dims is None:
        problems.append("picture: entry.png is not a PNG")
    else:
        w, h = dims
        if w > MAX_SIDE or h > MAX_SIDE:
            problems.append(f"picture cap: {w}x{h} > {MAX_SIDE}x{MAX_SIDE}")
    for line in problems:
        print(line, file=sys.stderr)
    if problems:
        return 1
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({size} bytes, {dims[0]}x{dims[1]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
