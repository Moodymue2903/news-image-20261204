#!/usr/bin/env python3
"""Entrypoint: copy the front-page image to the grader's output.

Standard library only. The image is shipped in this repository as
entry.png, an exact copy of the front page supplied for this entry;
this program only copies it, so both graded runs write
byte-identical output. No network access.
"""

import os
import shutil
from pathlib import Path


def entrypoint():
    here = Path(__file__).resolve().parent
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.png"
    shutil.copyfile(here / "entry.png", target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    entrypoint()
