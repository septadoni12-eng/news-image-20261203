#!/usr/bin/env python3
"""Entry program for news-image-20261203 (Python 3.13, standard library only).

Copies the committed entry image to the output directory the grader
specifies: /output by default, or $MAKEFUN_OUTPUT_DIR outside the
grader. The source path is derived from this file's own location, so
the program works from any working directory. The copy is byte-exact
and deterministic: both grader runs write identical bytes.
"""
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 10 * 1024 * 1024


def fail(msg):
    print(f"news-image-20261203: error: {msg}", file=sys.stderr)
    raise SystemExit(1)


def main():
    if not SRC.is_file():
        fail(f"source image missing: {SRC}")
    data = SRC.read_bytes()
    if data[:8] != PNG_MAGIC:
        fail(f"{SRC} is not a PNG file (bad magic bytes)")
    if len(data) == 0 or len(data) > MAX_BYTES:
        fail(f"{SRC} has unexpected size {len(data)} bytes")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, out / "entry.png")


if __name__ == "__main__":
    main()
