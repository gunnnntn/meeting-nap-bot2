#!/usr/bin/env python3
"""Write the chosen one-line excuse for dozing off in a meeting.

Output contract (program/v1): write one UTF-8 line (1-160 chars) plus a
trailing newline to /output/entry.txt. Fallbacks for local runs:
$MAKEFUN_OUTPUT_DIR/entry.txt, then ./entry.txt.
"""

import os
from pathlib import Path

LINE = "Sorry, I dozed off — please tell me I didn't volunteer for all three action items again."


def output_path() -> Path:
    graded = Path("/output")
    if graded.is_dir() and os.access(graded, os.W_OK):
        return graded / "entry.txt"
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    return Path.cwd() / "entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} outside 1-160"
    assert LINE.strip(), "line must not be only whitespace"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
