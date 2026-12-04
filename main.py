"""Copy the finished news image to the output directory.

The entry image (assets/entry.png) is the deliverable: a 3 December 2026
news front page anchored on the Strait of Hormuz tanker strike. This
program only places a byte-for-byte copy at /output/entry.png so the
bundle checker can find it. No network access, stdlib only.
"""

import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      "assets", "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")


def main():
    if not os.path.isfile(SOURCE):
        print("error: source image not found: " + SOURCE, file=sys.stderr)
        print("hint: run from the repository root so assets/entry.png "
              "sits next to main.py", file=sys.stderr)
        return 1
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    print("wrote " + DEST + " (" + str(os.path.getsize(DEST)) + " bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
