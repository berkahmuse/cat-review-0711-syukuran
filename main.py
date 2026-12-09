#!/usr/bin/env python3
"""Write one deterministic cat-review line for the make.fun gate."""
import os
from pathlib import Path

ENTRY = (
    "★★★★☆ My tenant pays rent on my sunny window and the bed I own, "
    "comes home late, sleeps till noon; keeping him anyway — "
    "nobody opens a can like he loves me."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
