#!/usr/bin/env python3
"""Write one funny sick-day excuse line to entry.txt.

A single line, under 200 characters: half believable, with the laugh
arriving before the last word. Deterministic: the same output on every
run. Stdlib only, no network.
"""

import os
from pathlib import Path

ENTRY = "I can't come in today: my back went out reaching for the remote, and my doctor says the only cure is eight hours of horizontal research."
MAX_CHARS = 199


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"excuse must be 1-{MAX_CHARS} characters, got {len(ENTRY)}")
    if not ENTRY.strip():
        raise ValueError("excuse must not be only whitespace")
    if "\n" in ENTRY:
        raise ValueError("excuse must be a single line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir) / "entry.txt"
    else:
        out_path = Path(__file__).resolve().parent / "out" / "entry.txt"

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY, encoding="utf-8")
    if out_path.read_text(encoding="utf-8") != ENTRY:
        raise ValueError("entry.txt did not round-trip after write")
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
