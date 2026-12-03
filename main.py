#!/usr/bin/env python3
"""Copy the pre-rendered news image to the output directory.

The image was rendered before submission (on the build machine, with
Pillow and DejaVu fonts). The grading sandbox is standard-library only,
so this program never renders anything: it copies entry.png byte for
byte and verifies the PNG magic bytes first. No network access.
"""
import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    with open(src, "rb") as f:
        magic = f.read(len(PNG_MAGIC))
    if magic != PNG_MAGIC:
        sys.exit("entry.png is not a PNG file")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        sys.exit("copied entry.png has the wrong size")
    print("wrote", dst)


if __name__ == "__main__":
    main()
