#!/usr/bin/env python3
"""Entry for make.fun news-image-20261203.

Copies the front-page image (entry.png, shipped next to this file)
to the output directory as entry.png. Standard library only, no
network, fully deterministic: the bytes written are the bytes of
the shipped image, so two runs are byte-identical.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The copy must be exact: a partial write would break determinism.
    if os.path.getsize(src) != os.path.getsize(dst):
        raise SystemExit("entry.png copy incomplete")


if __name__ == "__main__":
    main()
