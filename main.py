#!/usr/bin/env python3
"""Entry point for the make.fun news-image-20261205 entry.

Copies the pre-rendered entry.png shipped in this repository into the
output directory. Standard library only; no network, no image libraries.
The image itself (a railway departures board summing up Saturday
5 December 2026 in 44 dated stories across 6 continents) was rendered
in this session by gen_image.py and committed as entry.png.
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    # Never delete the output folder: create it only if missing.
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as fh:
        data = fh.read()

    # Verify the PNG magic before copying anything.
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    # A PNG must carry a complete IHDR chunk (25 bytes: 8 magic + 4
    # length + 4 type + 13 data + 4 CRC) before its dimensions mean
    # anything; reject a truncated header rather than guessing.
    if len(data) < 25 or data[12:16] != b"IHDR":
        print("entry.png has no complete IHDR chunk", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print("entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    # Read the IHDR dimensions (width/height are big-endian uint32
    # at bytes 16..24) and enforce the 1024x1024 cap.
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        print("entry.png exceeds 1024x1024", file=sys.stderr)
        return 1

    with open(dst, "wb") as fh:
        fh.write(data)
    print("wrote %s (%d bytes, %dx%d)" % (dst, len(data), width, height))
    return 0


if __name__ == "__main__":
    sys.exit(main())
