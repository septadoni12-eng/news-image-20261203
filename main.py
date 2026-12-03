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
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, out / "entry.png")


if __name__ == "__main__":
    main()
