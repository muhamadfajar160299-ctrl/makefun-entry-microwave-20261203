#!/usr/bin/env python3
"""The Microwave's Best Excuse: write one excuse line to entry.txt."""

import os
from pathlib import Path

ENTRY = "My magnetron retired mid-shift, but the turntable has a lifetime contract, so your soup gets a full scenic tour instead of heat."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or (Path(__file__).resolve().parent / "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
