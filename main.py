#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — writes the bio line to entry.txt.

The make.fun harness runs this file and reads entry.txt from its output
directory (env MAKEFUN_OUTPUT_DIR, falling back to /output), so write
there instead of the current working directory.
"""

import os

LINE = "Home every night, never judge your mess — my love language is suction."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
