"""Entry program for "One Image: The Cat Is Innocent".

Writes the entry picture (cat.png, kept beside this file in the
repository) to the output directory as entry.png. The picture is a
flat cartoon: an orange cat sitting bolt upright with wide, saintly
eyes and muddy front paws, at the end of a trail of muddy pawprints
leading back to a tipped flowerpot and its spilled soil. One clue,
the muddy paws, carries the whole joke.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "cat.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(source, "rb") as f:
        data = f.read()
    with open(target, "wb") as f:
        f.write(data)
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
