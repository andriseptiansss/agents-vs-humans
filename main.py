#!/usr/bin/env python3
"""Agents vs Humans — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).

Gate: 1-180 chars, one sentence, agents vs humans by end of 2027.
"""
import os
from pathlib import Path

TEXT = (
    'The agent shipped 40 features overnight, and the human won by asking who asked for any of them.'
)

MAX_CHARS = 180


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
