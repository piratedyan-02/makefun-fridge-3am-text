#!/usr/bin/env python3
"""Entry for make.fun bounty u-tidy-panda-32-the-funniest-one-line-text-from-your-d8d649f4 by @piratedyan-02. Deterministic."""
import os
from pathlib import Path
TEXT = "3 a.m. update: the leftover cake has seen you twice tonight, and frankly, it's starting to worry about you too."
def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
if __name__ == "__main__":
    main()
