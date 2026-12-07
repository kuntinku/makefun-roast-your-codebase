#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — make.fun entry.

Writes a single funny sentence to /output/entry.txt: a brutally honest
roast of a messy codebase, built on one specific, instantly recognizable
flaw — the same thing implemented 47 different ways, every one of them
still in production.
"""

import os

ENTRY = (
    "This repo has 47 ways to do the same thing, each written by "
    "someone convinced the other 46 were wrong, and all of them still "
    "in production."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
