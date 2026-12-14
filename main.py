import os
from pathlib import Path

EXCUSE = "I didn't rewrite history — I put 17 commits named 'fix', 'fix2', and 'please' into witness protection before Monday's standup could ask questions."


def drop_it_somewhere() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    folder = Path(chosen) if chosen else Path.cwd() / "out"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes((EXCUSE + "\n").encode("utf-8"))
    return target


if __name__ == "__main__":
    drop_it_somewhere()
    print(EXCUSE)
