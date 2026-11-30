#!/usr/bin/env python3
"""The Friday Afternoon Alibi — one line, one laugh.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Gate: UTF-8 text, 1-160 characters, not only whitespace.
"""
import os

ENTRY = (
    "Friday 4:47 PM: I ran the cleanup script. "
    "It cleaned up the database, the backups, "
    "and my own access rights. Fix scheduled for Monday."
)


def main():
    # Self-check the gate: 1-160 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is blank"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
