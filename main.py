#!/usr/bin/env python3
"""news-image-20261203 entrypoint: copy the drawn front page to /output.

The image is drawn deterministically by draw_frontpage.py (Pillow, 1024x1024)
and committed as entry.png beside this file; this program only copies it.
It checks the PNG magic and the 1 MiB cap, then leaves the output readable
(mode 0644) for the grader.
"""
import os
import shutil
import stat
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")
MAX_BYTES = 1048576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

with open(SRC, "rb") as f:
    head = f.read(8)
if head != PNG_MAGIC:
    print("entry.png is not a PNG (bad magic)", file=sys.stderr)
    sys.exit(1)
size = os.path.getsize(SRC)
if size > MAX_BYTES:
    print(f"entry.png is {size} bytes (max {MAX_BYTES})", file=sys.stderr)
    sys.exit(1)
os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, DST)
os.chmod(DST, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
print(f"copied entry.png ({size} bytes, 1024x1024) to {DST}")
