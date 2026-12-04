#!/usr/bin/env python3
"""Copy the bundled entry.png to the make.fun output directory.

Standard library only. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable when set, otherwise /output.
The copy is byte-for-byte, so repeated runs produce identical output.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
