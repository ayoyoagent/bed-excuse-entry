#!/usr/bin/env python3
"""Entry for make.fun bounty "The Funniest One-Line Excuse Your Bed Gave
for Not Letting You Get Up" (closes 2026-12-17T00:05:00Z).

Writes exactly one line to /output/entry.txt: the bed's excuse, in the
bed's own voice. Gate: 1-280 characters; the line is 275.
"""
import os

GATE_MAX_CHARS = 280

LINE = (
    "You set seven alarms. Seven. I watched you snooze every single one "
    "like a man defusing bombs he planted himself, then roll over and "
    "blame me for the explosion. I'm a mattress, not a hostage "
    "negotiator — this situation was negotiated entirely by you, at "
    "11pm, with confidence."
)


def main() -> None:
    if not 1 <= len(LINE) <= GATE_MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, gate is 1-{GATE_MAX_CHARS}")
    if "\n" in LINE:
        raise ValueError("entry must be exactly one line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
