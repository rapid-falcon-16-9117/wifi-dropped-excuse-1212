#!/usr/bin/env python3
"""Write the one-line Wi-Fi router excuse entry."""

import os
from pathlib import Path

LINE = "Log 9:03, red light blinking: I didn't quit — 4B's microwave just body-slammed my 2.4GHz signal."


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(LINE)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
