#!/usr/bin/env python3
"""Writes one programmer horoscope line to /output/entry.txt."""

import os

ENTRY = (
    "Leo: long-awaited recognition finds you this week, in the retro, "
    "where your temporary workaround is now load-bearing for three teams."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
