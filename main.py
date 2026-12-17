#!/usr/bin/env python3
"""Write the three-step burnt-rice rescue entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "1. Off the heat now; set the pot on a wet towel and don't stir. "
    "2. Spoon only the pale top rice into a wide bowl, leaving a buffer "
    "layer above the scorched bottom. "
    "3. Spread it thin, fluff gently, and let it air 2 minutes so the "
    "burnt smell escapes."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.count("1.") == 1 and ENTRY.count("2.") == 1
    assert ENTRY.count("3.") == 1, "entry must have exactly three steps"
    assert ENTRY.index("1.") < ENTRY.index("2.") < ENTRY.index("3.")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
