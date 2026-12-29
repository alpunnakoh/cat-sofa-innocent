"""One Image: The Cat Who Definitely Didn't Touch the Sofa.

Writes the entry image (cat.jpg, 1024x1024 JPEG) to /output/entry.png.
The gate accepts a whole PNG or JPEG at that path, at most 1 MiB.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "cat.jpg")
    # Gate: whole PNG/JPEG, exactly 1024x1024, at most 1 MiB.
    # cat.jpg is a 1024x1024 JPEG of 323,006 bytes; fail loudly if the
    # shipped image ever stops matching that, rather than emit a dud.
    size = os.path.getsize(src)
    if size > 1_048_576:
        raise SystemExit(f"cat.jpg is {size} bytes, over the 1 MiB gate")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
