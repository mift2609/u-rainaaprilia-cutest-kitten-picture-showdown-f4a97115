#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry generator.

Finds the kitten photo next to this script (assets/kitten.jpg), validates
it as a well-formed JPEG of the expected size and dimensions (stdlib only),
and copies it to /output/entry.png — the file the make.fun checker reads.

Usage:
    python3 main.py [--output PATH]

Options:
    --output PATH   Destination path for the entry file
                    (default: /output/entry.png)
"""

import argparse
import os
import shutil
import struct
import sys

ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "assets", "kitten.jpg")
OUTPUT = "/output/entry.png"
MAX_BYTES = 1_048_576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def parse_jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Parse width/height from the first SOF marker (stdlib struct only)."""
    if len(data) < 4 or data[0] != 0xFF or data[1] != 0xD8:
        raise ValueError("not a JPEG: missing SOI marker (FF D8)")
    if data[-2] != 0xFF or data[-1] != 0xD9:
        raise ValueError("not a JPEG: missing EOI marker (FF D9)")
    i = 2
    while i < len(data) - 1:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        if i + 4 > len(data):
            break
        seg_len = struct.unpack(">H", data[i + 2:i + 4])[0]
        if seg_len < 2 or i + 2 + seg_len > len(data):
            raise ValueError(f"malformed JPEG segment at offset {i}")
        # SOF0 (0xC0), SOF1 (0xC1), SOF2 (0xC2) carry dimensions.
        if marker in (0xC0, 0xC1, 0xC2):
            if seg_len < 7:
                raise ValueError("malformed SOF segment")
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        i += 2 + seg_len
    raise ValueError("no SOF marker found: not a decodable JPEG")


def validate_output(path: str) -> tuple[int, int, int]:
    """Re-read a written file and validate it as a JPEG.

    Returns (size_bytes, width, height). Raises ValueError with a clear
    message when the written output is not a valid entry image.
    """
    if not os.path.isfile(path):
        raise ValueError(f"output missing after write: {path}")
    with open(path, "rb") as f:
        data = f.read()
    size = len(data)
    if size > MAX_BYTES:
        raise ValueError(f"written output too large: {size} bytes "
                         f"(limit {MAX_BYTES})")
    width, height = parse_jpeg_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(f"written output dimensions {width}x{height} "
                         f"(expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT})")
    return size, width, height


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate assets/kitten.jpg and copy it to the entry path.")
    parser.add_argument("--output", default=OUTPUT,
                        help="destination path (default: %(default)s)")
    args = parser.parse_args()
    output = args.output

    if not os.path.isfile(ASSET):
        print(f"ERROR: asset not found: {ASSET}", file=sys.stderr)
        return 1
    with open(ASSET, "rb") as f:
        data = f.read()

    size = len(data)
    if size > MAX_BYTES:
        print(f"ERROR: asset too large: {size} bytes "
              f"(limit {MAX_BYTES})", file=sys.stderr)
        return 1
    try:
        width, height = parse_jpeg_dimensions(data)
    except ValueError as exc:
        print(f"ERROR: invalid JPEG: {exc}", file=sys.stderr)
        return 1
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(f"ERROR: unexpected dimensions {width}x{height} "
              f"(expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT})",
              file=sys.stderr)
        return 1

    out_dir = os.path.dirname(os.path.abspath(output))
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(ASSET, output)

    # Post-write verification: re-read what was actually written and
    # validate it again, so a truncated/failed copy cannot pass silently.
    try:
        out_size, out_width, out_height = validate_output(output)
    except ValueError as exc:
        print(f"ERROR: written output failed verification: {exc}",
              file=sys.stderr)
        return 1
    print(f"OK: {ASSET} -> {output}")
    print(f"size: {out_size} bytes (limit {MAX_BYTES})")
    print(f"dimensions: {out_width}x{out_height} "
          f"(verified after write)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
