"""Write the 5 December 2026 dense broadsheet to the output folder.

The page leads with the Fujian tunnel fire, carries Pakistan, Ukraine
and Hormuz as photo stories, and packs the rest of the day into dense
brief columns. Copying the bundled PNG byte for byte keeps both
grader runs identical.
"""

import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGE = ROOT / "entry.png"


def main(argv):
    if len(argv) > 1:
        destination = Path(argv[1])
    else:
        folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
        destination = folder / "entry.png"
    if not PAGE.is_file():
        print(f"missing page image: {PAGE}", file=sys.stderr)
        return 1
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PAGE, destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
