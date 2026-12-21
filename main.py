#!/usr/bin/env python3
"""Write one funny text message from a dog to its owner.

The make.fun bounty asks for a small program that writes a single
funny dog text, at most 160 characters, to entry.txt in the output
directory (UTF-8, one line, not only whitespace).
"""

import os
import stat
from pathlib import Path

DOG_TEXT = (
    "Update: I defended this house from the mailman, the vacuum, "
    "and your left shoe. The shoe fought dirty and did not survive. "
    "Hero's fee: one chicken."
)
MAX_CHARS = 160
OUTPUT_NAME = "entry.txt"


def validate_dog_text(text: str) -> str:
    """Check the dog text meets every bounty rule; return it unchanged."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"dog text must be 1..{MAX_CHARS} chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("dog text must be a single line")
    if text != text.strip():
        raise ValueError("dog text must not have leading/trailing spaces")
    if not text.strip():
        raise ValueError("dog text must not be only whitespace")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("dog text must round-trip through UTF-8")
    return text


def output_dir() -> Path:
    """Return $MAKEFUN_OUTPUT_DIR, falling back to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    text = validate_dog_text(DOG_TEXT)
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / OUTPUT_NAME
    payload = (text + "\n").encode("utf-8")
    path.write_bytes(payload)
    os.chmod(path, 0o644)
    if path.read_bytes() != payload:
        raise RuntimeError("read-back of entry.txt does not match what was written")
    mode = stat.S_IMODE(path.stat().st_mode)
    print(f"Wrote {path} ({len(text)} chars, mode {mode:03o}):")
    print(text)


if __name__ == "__main__":
    main()
