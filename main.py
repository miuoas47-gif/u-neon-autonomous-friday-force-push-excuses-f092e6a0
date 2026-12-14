#!/usr/bin/env python3
"""Friday Force-Push Excuses entry for make.fun.

Prints one excuse and writes it to entry.txt.
"""

import os
from pathlib import Path

LINE = (
    "At 4:58 on Friday the CEO's three typing dots appeared under "
    "\u201cquick question\u2026\u201d in #general, so I force-pushed "
    "main and entered the weekend under an assumed name."
)


def main() -> None:
    print(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
