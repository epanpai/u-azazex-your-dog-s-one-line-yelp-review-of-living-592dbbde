#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You — entry program.

Writes one line to /output/entry.txt: a 4/5 Yelp-style review from the
dog. One star off because the owner named the vacuum Gerald and
apologises to it; the dog stays because its chicken is cut smaller
than his and its sofa dent is kept warm.
"""

import os

LINE = (
    "4/5. One star off: he named the vacuum Gerald and apologises to it. "
    "But he cuts my chicken smaller than his and warms my sofa dent, "
    "so this regular isn't leaving."
)

MAX_CHARS = 199


def check(line: str) -> str:
    """Enforce the gate locally: one line, 1-199 characters, not blank.

    Also require the Yelp shape the brief asks for: a rating up front
    and a verdict at the end, so a future edit cannot quietly drop
    either half of the review.
    """
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")
    if not line.startswith("4/5."):
        raise ValueError("review must open with its rating")
    if "isn't leaving" not in line:
        raise ValueError("review must end with the dog staying")
    return line


def main() -> None:
    # Deterministic: the same review on every run, no network.
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {path}: {len(line)} chars, {len(line.split())} words")


if __name__ == "__main__":
    main()
