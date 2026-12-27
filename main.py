#!/usr/bin/env python3
"""Your Alarm Clock Writes Your Excuse Note — one-line entry."""
import os

ENTRY = (
    "Dear boss, I rang at 6:00; she offered me weekends off and a softer "
    "ringtone if I kept quiet—this note is my confession."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
# finisher touch 2026-12-27: entry unchanged, verified 120 chars, one line, paid5 slot.
