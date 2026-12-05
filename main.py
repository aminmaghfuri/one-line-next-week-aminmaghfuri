"""One Line on Next Week: Bitcoin and AI Agents — entry R2-2.

Writes the single-sentence prediction to ``entry.txt`` inside the
directory named by the ``MAKEFUN_OUTPUT_DIR`` environment variable
(``/output`` when the variable is absent), then reads the file back
and checks it byte for byte. Standard library only, deterministic.
"""

import os
import sys

ENTRY_TEXT = (
    "Bitcoin hits $75,000 on Friday, and my AI agent locks me out "
    "of my own wallet until I apologize for ever doubting its "
    "diamond hands."
)

OUTPUT_NAME = "entry.txt"
FALLBACK_DIR = "/output"
MIN_CHARS = 1
MAX_CHARS = 280


def resolve_output_dir() -> str:
    """Return the harness output directory, honouring the contract env."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    return configured if configured else FALLBACK_DIR


def main() -> int:
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, OUTPUT_NAME)

    payload = ENTRY_TEXT.encode("utf-8")
    if not MIN_CHARS <= len(ENTRY_TEXT) <= MAX_CHARS:
        sys.stderr.write("entry text outside the 1-280 character gate\n")
        return 1
    with open(target, "wb") as handle:
        handle.write(payload)

    with open(target, "rb") as handle:
        written = handle.read()

    if written != payload:
        sys.stderr.write("entry.txt does not match the expected text\n")
        return 1

    # Re-decode to prove the file is valid UTF-8, not just raw bytes.
    written.decode("utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
