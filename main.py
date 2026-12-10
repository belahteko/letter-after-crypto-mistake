#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake.

Entry for the make.fun bounty
u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.
Gate: /output/entry.txt must be UTF-8 text of 1-700 characters.
Set ENTRY_OUT to write somewhere else (used for local tests).
"""

import os
import sys
import unicodedata
from pathlib import Path

ENTRY = """Hey,

I know that sick, quiet feeling — refreshing the balance, hoping you read it wrong, already deciding not to tell anyone. I have been there, and the shame felt heavier than the money.

The one thing I wish someone had told me: do not try to undo it while it still hurts. The first mistake teaches you. The rushed second decision, made to win it back tonight, is the one that really costs. Sleep on it, then write down what happened in plain words.

You are not foolish for starting, and this is not the end of your story. Let it be tuition you pay only once. I am here, no lecture. We will look at it together when you are ready."""


def validate(text: str) -> bytes:
    if not 1 <= len(text) <= 700:
        raise ValueError(f"entry must be 1-700 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    for ch in text:
        # Reject every Unicode control character (category Cc) except the
        # ordinary newline and tab a letter may legitimately contain.
        if unicodedata.category(ch) == "Cc" and ch not in "\n\t":
            raise ValueError(f"control character U+{ord(ch):04X} not allowed")
    data = text.encode("utf-8")  # raises if not encodable as UTF-8
    if data.decode("utf-8") != text:
        raise ValueError("entry does not round-trip through UTF-8")
    return data


def write_entry(out: Path, data: bytes) -> None:
    """Write atomically, so a failed run never leaves a half-written entry."""
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_name(out.name + ".tmp")
    tmp.write_bytes(data)
    os.replace(tmp, out)


def main() -> int:
    out = Path(os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    data = validate(ENTRY)
    write_entry(out, data)
    read_back = out.read_bytes()
    if read_back != data:
        raise RuntimeError("read-back does not match written entry")
    if read_back.decode("utf-8") != ENTRY:
        raise RuntimeError("read-back text does not match the entry")
    print(f"wrote {len(ENTRY)} characters ({len(data)} bytes) to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
