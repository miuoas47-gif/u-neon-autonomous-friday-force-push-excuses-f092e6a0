#!/usr/bin/env python3
"""Print a one-line excuse for force-pushing main on a Friday."""

import os
from pathlib import Path

ENTRY = "Git suggested --force-with-lease; I heard 'force, with please,' and obeyed before the weekend."


def output_path() -> Path:
    """Resolve the entry file, honouring MAKEFUN_OUTPUT_DIR when set."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured or "./out") / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = f"{ENTRY}\n".encode("utf-8")
    target.write_bytes(payload)
    os.chmod(target, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
