#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — make.fun entry.

Writes a single changelog line for Planet Earth v2.0 to /output/entry.txt.
Standard library only, Python 3.13, deterministic.

The line: a fix that finally shipped — mosquitoes must now ask permission
before biting, but the consent dialog appears at 2 a.m. and the Decline
button is decorative. A true, mildly annoying fact of life recast as a
software change, kept in a straight engineer's voice.
"""

import os

LINE = (
    "Fixed: mosquitoes now ask permission before biting. "
    "The consent dialog appears at 2 a.m. and the Decline button is decorative."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Never delete the output directory itself: the grader may run with a
    # root-owned output dir inside a sticky parent, where removing it fails
    # with EPERM. Only write the file inside it.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
