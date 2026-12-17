#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM.

Writes exactly one sentence to /output/entry.txt: the message a smart
fridge would send to the family group chat after the fourth 2 AM door
opening. Python standard library only.
"""

from pathlib import Path

ENTRY = (
    "Family update \u2014 2 AM, fourth opening: the cheesecake hasn't "
    "changed since 1:52, his dignity expired at 1:59; the cheesecake "
    "is now in witness protection."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        # Local fallback when /output is not writable outside the harness.
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
