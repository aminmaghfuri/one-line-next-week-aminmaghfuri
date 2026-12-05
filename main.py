"""Write the competition entry to a file.

This program holds one fixed prediction sentence about Bitcoin and an
AI agent for next week, and saves it exactly as-is into entry.txt inside
the output directory given by MAKEFUN_OUTPUT_DIR (falling back to
/output when that variable is not set). The text is one sentence of
142 characters, well within the competition's permitted span of one to
280 characters. The run is fully deterministic: no randomness, no clock
reads, and no network calls, so every execution writes the identical
file, byte for byte.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin hits $72,000 on Thursday, and an AI agent rug-pulls its "
    "own creator by trading the entire treasury into a memecoin named "
    "after itself."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(ENTRY.encode("utf-8"))
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
