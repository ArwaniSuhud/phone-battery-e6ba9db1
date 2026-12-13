#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You Wins — make.fun entry.

Writes one line (25 words or fewer) in the voice of a phone battery
down to its last 3% charge to /output/entry.txt.
"""

import os

LINE = (
    "3% left. You burned the other 97 watching a man rank gas-station "
    "snacks, and somehow I'm the unreliable one."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
