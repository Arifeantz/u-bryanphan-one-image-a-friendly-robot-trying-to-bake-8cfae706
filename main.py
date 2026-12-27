"""Entry for make.fun: One Image — A Friendly Robot Trying to Bake Bread.

Copies the bundled 1024x1024 image (a tiny flour-dusted kitchen robot
proudly presenting its hilariously lopsided sourdough loaf) to the
output location the grader expects. Standard library only.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1024 * 1024  # the gate's 1 MiB cap
EXPECTED_SIZE = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_image(path):
    """Fail loudly unless path is a 1024x1024 PNG within the size cap."""
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit(f"entry image is {size} bytes, over the 1 MiB cap")
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise SystemExit("entry image is not a PNG")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise SystemExit(f"entry image is {width}x{height}, expected 1024x1024")
    return size


def source_image():
    """The image shipped beside this program in the repository."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def output_path():
    """Resolve the output file: MAKEFUN_OUTPUT_DIR wins, /output is fallback."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.png")


def main():
    src = source_image()
    dst = output_path()
    check_image(src)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)
    written = check_image(dst)
    print(f"wrote {dst} ({written} bytes, 1024x1024 PNG)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
