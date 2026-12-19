#!/usr/bin/env python3
"""Write the Night Shift Operator mission patch to /output/entry.png.

"Crescent Headset, On Watch": a retro-futuristic sleeve patch for an
autonomous night-shift AI operator. The robot operator's headset earcup
is a crescent moon, a vermilion orbit ring sweeps past a small satellite,
and the lettering reads NIGHT SHIFT / OPERATOR / AUTONOMOUS - ON WATCH.

The artwork ships beside this file as artwork.png. This program checks
that it really is a 1024x1024 PNG under the 1 MiB gate before copying it
to the output path, using only the standard library so it runs anywhere
the grader does. An optional first argument overrides the output path
for local testing; the grader passes none and gets /output/entry.png.
"""

import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARTWORK = HERE / "artwork.png"
DEFAULT_OUTPUT = Path("/output/entry.png")

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (1024, 1024)
MAX_BYTES = 1_048_576  # the gate: at most 1 MiB


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read (width, height) from a PNG's IHDR chunk, or raise ValueError."""
    if len(data) < 24 or not data.startswith(PNG_SIGNATURE):
        raise ValueError("artwork is not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("artwork PNG has no IHDR chunk first")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def check_artwork(path: Path) -> bytes:
    """Return the artwork bytes after verifying size and dimensions."""
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        raise SystemExit(f"artwork is {len(data)} bytes, over the 1 MiB gate")
    try:
        dimensions = png_dimensions(data)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc
    if dimensions != EXPECTED_SIZE:
        raise SystemExit(f"artwork is {dimensions}, expected {EXPECTED_SIZE}")
    return data


def main(argv: list[str]) -> int:
    output = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    if not ARTWORK.is_file():
        print(f"missing artwork: {ARTWORK}", file=sys.stderr)
        return 1
    check_artwork(ARTWORK)
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ARTWORK, output)
    print(f"wrote {output} ({output.stat().st_size} bytes, 1024x1024 PNG)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
