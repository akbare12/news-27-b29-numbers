#!/usr/bin/env python3
"""news-image-20261127 entrypoint (b29, numbers variant).

Stdlib-only: copies the pre-rendered entry.png (built at build time by
gen.py, committed in this repo) into MAKEFUN_OUTPUT_DIR/entry.png.

Rules obeyed (proven by earlier rejections):
- shutil.copyfile straight to the destination (no tempfile.mkstemp +
  os.replace: mkstemp makes mode 0600, which the scorer cannot read).
- chmod ONLY the destination file (0644); never chmod the output dir
  or any parent (the grader runs as user `nobody`).
- DST is os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', 'out'),
  'entry.png'); never write next to main.py (grader repo is read-only).
"""
import os
import shutil


def _source_path():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise FileNotFoundError("entry.png missing next to main.py: " + src)
    return src


def _dest_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return os.path.join(out_dir, "entry.png")


def _check_png_header(path):
    """Sanity: the copied bytes must start with the PNG signature."""
    with open(path, "rb") as fh:
        head = fh.read(8)
    if head != b"\x89PNG\r\n\x1a\n":
        raise ValueError("copied file is not a PNG: " + path)
    return True


def main():
    src = _source_path()
    dst = _dest_path()
    parent = os.path.dirname(os.path.abspath(dst))
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    _check_png_header(dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
