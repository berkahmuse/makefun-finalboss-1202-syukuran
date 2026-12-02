"""Name the Final Boss entry for @syukuran.

Writes one boss name (33 characters) to /output/entry.txt.

The name: Vaelgorath, the Ending Made Flesh. The hard consonants carry
when spoken aloud, and the title does the final-encounter work in four
words: this is not another monster in the dungeon, it is the ending of
the game given a body, so beating it and finishing the story are the
same act. No backstory is needed and none is offered; the name is the
whole entry, exactly as the gate asks.

Deterministic by design: a constant name, no input, no network, no
randomness. main() checks the gate (UTF-8, 1-60 characters, one
non-blank line) before writing exactly those bytes, no trailing
newline, then reads the file back and compares.
"""

import os
import sys
from pathlib import Path

ENTRY = "Vaelgorath, the Ending Made Flesh"
MAX_CHARS = 60


def gate_ok(text: str) -> bool:
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if not text.strip():
        return False
    return "\n" not in text and "\r" not in text


def main() -> int:
    if not gate_ok(ENTRY):
        print(f"entry fails the gate: {len(ENTRY)} chars", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(ENTRY.encode("utf-8"))
    if target.read_bytes() != ENTRY.encode("utf-8"):
        print("entry.txt bytes differ from the entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
