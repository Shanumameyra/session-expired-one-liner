"""session-expired one-liner entry (Python 3, standard library only).

Writes the entry line held in line.txt to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR when set). Deterministic: no network, no
randomness, no time dependence -- every run writes exactly the same bytes.
"""

import os
from pathlib import Path

LINE_PATH = Path(__file__).resolve().parent / "line.txt"


def main() -> None:
    line = LINE_PATH.read_text(encoding="utf-8")
    # Gate mirror: the sealed scorer requires 1-199 characters of UTF-8
    # text, not only white space, on exactly one line.
    assert 1 <= len(line) <= 199, "entry must be 1-199 characters"
    assert line.strip(), "entry must not be only white space"
    assert "\n" not in line.rstrip("\n"), "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
