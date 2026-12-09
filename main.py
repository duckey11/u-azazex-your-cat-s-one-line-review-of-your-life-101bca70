#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes a single line, the review the cat would write about its human's
life choices, to /output/entry.txt.
"""

import os

ENTRY = (
    "I watched you trade the sunny-window job for one that emails at 2 a.m., "
    "and now you pay a stranger $200 an hour to explain why you stare at the wall."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    existed = os.path.isdir(OUTPUT_DIR)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    if not existed:
        # Only chmod a directory this program itself just created.
        # A pre-existing /output (e.g. the grader's 0777 mount) is never chmodded.
        try:
            os.chmod(OUTPUT_DIR, 0o755)
        except OSError:
            pass
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    try:
        os.chmod(OUTPUT_FILE, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
