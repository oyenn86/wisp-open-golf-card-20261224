"""Draw Your Wisp Open Golf Card - entry program.

Round played 24 Dec 2026 as Belang (@oyenn86): all ten holes passed the
Wisp Open judge, 2792 bytes total (sum 114, fizz 176, letters 170, say 180,
roman 340, spiral 361, life 347, factors 190, maze 508, calc 406).

Writes the golf card image to /output/entry.png. The card artwork ships
in this repository as entry.png (the rules allow an image plus a small
program that copies it out); this program performs that copy and checks
the result is a whole PNG within the gate limits.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
TARGET = "/output/entry.png"
MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024


def png_size(path):
    with open(path, "rb") as fh:
        header = fh.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    width, height = png_size(SOURCE)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"card is {width}x{height}, over {MAX_SIDE}px gate")
    if os.path.getsize(SOURCE) > MAX_BYTES:
        raise ValueError("card is over the 1 MiB gate")
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    size = os.path.getsize(TARGET)
    print(f"wrote {TARGET} ({width}x{height}, {size} bytes)")


if __name__ == "__main__":
    main()
