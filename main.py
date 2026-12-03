#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown - entry program.

Writes the AI-generated kitten picture bundled with this entry to
/output/entry.png, the single image the judge compares two at a
time. The picture is a tiny cream kitten fast asleep, curled up
inside a vintage floral teacup on a knitted blanket, in warm
morning light.

Before writing, the program checks the bundled picture really is
a whole PNG inside the gate caps (at most 1024 by 1024 pixels and
at most 1 MiB), and that the output folder can be made, so a bad
asset or a missing folder fails loudly here instead of at the
sealed gate.
"""

import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "kitten.png")
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")

MAX_BYTES = 1048576
MAX_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def validate_picture(path):
    """Return (width, height, size) of the PNG at path, or raise.

    Reads only the 33-byte PNG header after checking the file
    size, so a truncated or oversized asset is caught before
    anything is written to /output.
    """
    if not os.path.isfile(path):
        raise ValueError("bundled picture is missing: %s" % path)
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise ValueError("picture is %d bytes, over the 1 MiB cap" % size)
    with open(path, "rb") as handle:
        head = handle.read(33)
    if len(head) < 33 or head[:8] != PNG_MAGIC:
        raise ValueError("picture is not a PNG file")
    if head[12:16] != b"IHDR":
        raise ValueError("picture has no PNG IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError("picture is %dx%d, over the 1024 cap" % (width, height))
    if width < 1 or height < 1:
        raise ValueError("picture has an empty dimension")
    return width, height, size


def write_entry():
    """Validate the bundled picture and copy it to /output/entry.png."""
    width, height, size = validate_picture(ASSET)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(ASSET, OUTPUT_PATH)
    os.chmod(OUTPUT_PATH, 0o644)
    return width, height, size


def main():
    width, height, size = write_entry()
    print("Wrote %s: %dx%d PNG, %d bytes" % (OUTPUT_PATH, width, height, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
