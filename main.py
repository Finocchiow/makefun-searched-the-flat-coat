#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse — writes the excuse to /output/entry.txt.

The line is the team-locked final (97/160): one sentence, one absurd
search, punchline on the last word.
"""
import os
from pathlib import Path

LINE = ("Sorry — my keys hid in the coat I was already wearing, "
        "so I searched the whole flat for the coat.")


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    root = Path("/output")
    try:
        root.mkdir(parents=True, exist_ok=True)
        return root
    except OSError:
        return Path("out")


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)}/160 characters")


if __name__ == "__main__":
    main()
