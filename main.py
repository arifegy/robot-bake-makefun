#!/usr/bin/env python3
"""Publish the Robot Bake Bread entry image to the output directory.

Copies ``entry.png`` (located next to this script) to ``/output/entry.png``,
falling back to ``./output/entry.png`` when ``/output`` cannot be created or
written. The copied PNG is then verified: its IHDR header must report
1024x1024 dimensions and the file must be at most 1048576 bytes (1 MiB).

Exit code is 0 when the image is valid, nonzero otherwise.
Only the Python standard library is used.
"""

import shutil
import struct
import sys
from pathlib import Path

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1048576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def choose_output_path() -> Path:
    """Return the preferred output path, creating its directory if needed."""
    primary_dir = Path("/output")
    try:
        primary_dir.mkdir(parents=True, exist_ok=True)
        # Probe writability without leaving stray files behind on success paths
        # other than the entry image itself.
        probe = primary_dir / ".write-test"
        probe.write_bytes(b"")
        probe.unlink()
        return primary_dir / "entry.png"
    except OSError:
        fallback_dir = Path.cwd() / "output"
        fallback_dir.mkdir(parents=True, exist_ok=True)
        return fallback_dir / "entry.png"


def read_png_dimensions(path: Path) -> tuple[int, int]:
    """Read width and height from the PNG IHDR chunk."""
    with path.open("rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or not header.startswith(PNG_SIGNATURE):
        raise ValueError("file does not start with a valid PNG signature")
    # Bytes 8-11: IHDR chunk length, 12-15: chunk type, 16-19: width,
    # 20-23: height (all big-endian).
    chunk_type = header[12:16]
    if chunk_type != b"IHDR":
        raise ValueError(f"first PNG chunk is {chunk_type!r}, expected IHDR")
    ihdr_length = struct.unpack(">I", header[8:12])[0]
    if ihdr_length != 13:
        raise ValueError(f"IHDR chunk length is {ihdr_length}, expected 13")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main() -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    if not source.is_file():
        print(f"error: entry image not found at {source}", file=sys.stderr)
        return 1

    destination = choose_output_path()
    shutil.copyfile(source, destination)

    size = destination.stat().st_size
    try:
        width, height = read_png_dimensions(destination)
    except (OSError, ValueError) as exc:
        print(f"error: could not verify PNG: {exc}", file=sys.stderr)
        return 1

    print(f"source: {source}")
    print(f"output: {destination}")
    print(f"dimensions: {width}x{height} (expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT})")
    print(f"size: {size} bytes (limit {MAX_BYTES} bytes)")

    problems = []
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        problems.append(f"dimensions are {width}x{height}, not 1024x1024")
    if size > MAX_BYTES:
        problems.append(f"file size {size} bytes exceeds {MAX_BYTES} bytes")

    if problems:
        for problem in problems:
            print(f"invalid: {problem}", file=sys.stderr)
        return 1

    print("valid: entry.png is a 1024x1024 PNG within the 1 MiB limit")
    return 0


if __name__ == "__main__":
    sys.exit(main())
