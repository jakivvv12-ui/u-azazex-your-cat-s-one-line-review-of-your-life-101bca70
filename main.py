#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices — make.fun entry 539.

Writes a single line (the review a cat would write about its human's
life choices, in the cat's own voice) to /output/entry.txt.
"""
import os

ENTRY = (
    "Two stars. My human works all day to pay for the sunny windowsill "
    "I nap on, then acts shocked when I sit on his keyboard."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
