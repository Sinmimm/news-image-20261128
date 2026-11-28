#!/usr/bin/env python3
"""news-image-20261128 entry: copy entry.png to the output directory.

The front page is drawn by compose_frontpage.py (stdlib + Pillow only) and
committed as entry.png beside this file. This program just copies it to
MAKEFUN_OUTPUT_DIR (or /output), the way the kit's starter does.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
OUT = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUT.mkdir(parents=True, exist_ok=True)
shutil.copyfile(SRC, OUT / "entry.png")
size = SRC.stat().st_size
print("copied entry.png (%d bytes) to %s" % (size, OUT / "entry.png"))
if size > 1048576:
    print("picture cap: entry.png is %d bytes (max 1048576)" % size,
          file=sys.stderr)
