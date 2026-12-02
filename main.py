#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Last Words at One Percent".
Deterministic: a fixed text, no network, no randomness, no clock.
The battery speaks in first person, counts down the warnings its owner
ignored (20%, 15%, 10%), and ends on the situation it leaves behind.
"""
import os
from pathlib import Path

LINE = "You ignored me at 20%, 15% and 10%, so I'll keep my last words short, like the rest of my life: good luck \u2014 it's dark, you're lost, and the charger is at home."
TEXT = LINE + "\n"
MAX_CHARS = 200


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")


def battery_profile(text: str) -> dict:
    body = text[:-1] if text.endswith("\n") else text
    return {
        "characters": len(body),
        "speaks_as_battery": body.startswith("You ignored me at 20%"),
        "counts_down_warnings": all(mark in body for mark in ("20%", "15%", "10%")),
        "ends_with_the_situation": body.endswith("the charger is at home."),
        "within_limits": len(body) <= MAX_CHARS,
    }


def main() -> None:
    validate(TEXT)
    profile = battery_profile(TEXT)
    if not all(profile[key] for key in ("speaks_as_battery", "counts_down_warnings", "ends_with_the_situation", "within_limits")):
        raise ValueError("line lost its battery voice, its countdown, or its ending")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
