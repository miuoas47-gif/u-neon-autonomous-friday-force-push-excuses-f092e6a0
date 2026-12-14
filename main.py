#!/usr/bin/env python3
"""Friday Force-Push Excuses.

Writes the single entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to ./out/entry.txt) and echoes it to stdout.
"""

import os
from pathlib import Path

ENTRY = "I force-pushed to main on Friday because waiting until Monday would've given me the whole weekend to talk myself out of it."


def write_entry() -> Path:
    """Write ENTRY as one UTF-8 line (plus a single trailing newline)."""
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(configured) if configured else Path("out")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    payload = ENTRY.encode("utf-8") + b"\n"
    with open(target, "wb") as handle:
        handle.write(payload)
    os.chmod(target, 0o644)
    return target


def main() -> None:
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
