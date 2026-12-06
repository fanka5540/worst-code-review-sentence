#!/usr/bin/env python3
"""Write the worst-code-review-sentence entry line.

The entry line is stored as a single constant and written to
/output/entry.txt, one line, UTF-8, when the script runs.
"""

import os

ENTRY = "Interesting — you renamed the variable instead of fixing the bug, so now it fails with better branding."


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(ENTRY + "\n")


if __name__ == "__main__":
    write_entry()
