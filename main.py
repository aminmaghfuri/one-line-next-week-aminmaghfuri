"""One Line on Next Week — R3-B2 entry program.

Writes the single-sentence Bitcoin + AI agent prediction for next
week to the harness output directory as entry.txt, then reads the
file back and verifies it byte for byte.
"""

import os
import sys

ENTRY = "Bitcoin hits $89,000 on Tuesday, and my AI agent hired a human assistant to handle the boring trades for it, starting with me."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    if not 1 <= len(data) <= 280:
        print("entry text outside the 1-280 character gate", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(data)
    with open(target, "rb") as handle:
        written = handle.read()
    if written != data:
        print("entry.txt does not match the entry text", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
