#!/usr/bin/env python3
"""news-image entry (Python 3.13, standard library only): the image is the
entry.png beside this file, and the program copies it to /output/entry.png.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(DST_DIR, exist_ok=True)
shutil.copyfile(SRC, os.path.join(DST_DIR, "entry.png"))

# The gate's limits, reported on stderr like the kit starter's main.ts does:
# a whole PNG of at most 1 MiB and 1024 by 1024 pixels. Passing here is no
# promise (the gate checks the whole file besides), but a local run shows a
# refusal before submission.
with open(SRC, "rb") as fh:
    head = fh.read(33)
    size = os.path.getsize(SRC)
if head[:8] != b"\x89PNG\r\n\x1a\n":
    print("picture: entry.png is not a PNG", file=sys.stderr)
elif size > 1048576:
    print(f"picture cap: entry.png is {size} bytes (max 1048576)", file=sys.stderr)
else:
    w, h = struct.unpack(">II", head[16:24])
    if w > 1024 or h > 1024:
        print(f"picture cap: entry.png is {w}x{h} pixels (max 1024x1024)",
              file=sys.stderr)
