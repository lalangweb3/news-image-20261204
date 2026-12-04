"""news-image-20261204 entry program.

Reads the entry image ``entry.png`` from this repository's root and writes
a byte-identical copy to ``/output/entry.png``.

Deterministic by design: standard library only, no network, no randomness,
no timestamps. Two runs produce byte-identical output.
"""

import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")


def main() -> int:
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        shutil.copyfile(SOURCE, OUTPUT_PATH)
    except FileNotFoundError:
        print(f"error: entry image not found: {SOURCE}", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"error: could not write {OUTPUT_PATH}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
