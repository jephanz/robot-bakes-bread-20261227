"""Entry for make.fun: A Friendly Robot Trying to Bake Bread.

The picture (image.png, shipped in this repo) shows a tiny flour-dusted
kitchen robot proudly hoisting a sourdough loaf bigger than itself — ballooned
on one side, slumped on the other. This program copies that image to the
output directory as entry.png.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "image.png"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    # The gate wants a whole 1024x1024 PNG/JPEG of at most 1 MiB; the shipped
    # image.png is exactly that, so a plain copy is the entire entry.
    assert destination.stat().st_size <= 1_048_576
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
