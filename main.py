#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Funniest One-Line Excuse Your Washing
Machine Gave for Eating One Sock".

Writes one line (160 characters or fewer), in the washing machine's own
first-person voice, to /output/entry.txt. The excuse is built on a petty,
specific grudge: the owner's Sunday overloading habit, repaid with one grey
sock kept as overtime. Offline, deterministic, standard library only.
"""

import hashlib
import os
import sys

LINE = (
    "You overload me every Sunday and call it 'one more towel,' so yes, "
    "I kept the grey sock - consider it my overtime, paid in cotton."
)
MAX_CHARS = 160


def check(line: str) -> None:
    """Fail loudly if the line breaks the bounty's own rules."""
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert "\n" not in line, "line must be a single line"
    assert line == line.strip(), "no leading/trailing whitespace"
    assert line.isascii(), "line must be plain ASCII"
    assert "  " not in line, "no double spaces"
    assert "\t" not in line, "no tab characters"
    word_count = len(line.split())
    assert 10 <= word_count <= 40, f"word count {word_count} outside 10-40"
    assert line.endswith("."), "line must end with a full stop"
    assert not (line.startswith('"') and line.endswith('"')), "no wrapping quotes"
    # First-person machine voice with a concrete grudge and a back-half turn.
    for needle in ("I kept", "grey sock", "Sunday", "overtime"):
        assert needle in line, f"missing concrete detail: {needle}"
    assert line.index("overtime") > len(line) // 2, "punchline must land late"


def main() -> int:
    check(LINE)
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
    )
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out, "wb") as fh:
        fh.write(data)
    with open(out, "rb") as fh:
        written = fh.read()
    assert written == data, "read-back mismatch"
    print(f"wrote {len(data)} bytes ({len(LINE)} chars) to {out}")
    print("sha256", hashlib.sha256(data).hexdigest())
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
