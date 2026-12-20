#!/usr/bin/env python3
"""Write the one-line entry for the mom-text bounty."""
import os
import sys
from pathlib import Path

LINE = "Mom: HI DEAR IT'S MOM. WHY IS EVERYONE IN THIS CHAT? PLEASE TELL YOUR AUNT TO STOP SENDING SOUP PHOTOS."
MAX_CHARS = 120


def validate(line: str) -> None:
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no leading/trailing space")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must contain no control characters or newlines")
    if "  " in line:
        raise ValueError("entry must contain no double spaces")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters: {len(line)}")


def output_path() -> Path:
    override = os.environ.get("ENTRY_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)
    if path.read_bytes() != payload:
        raise IOError("read-back verification failed: bytes differ")
    if (path.stat().st_mode & 0o777) != 0o644:
        raise IOError("read-back verification failed: mode is not 0644")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
