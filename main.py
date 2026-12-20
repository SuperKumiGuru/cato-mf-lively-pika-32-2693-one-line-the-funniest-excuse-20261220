#!/usr/bin/env python3  # Entry: practicing a sick voice so long I lose it, hence the real excuse
"""Write the funniest excuse for calling in sick to work."""

import os

ENTRY = (
    "I spent three hours in the dark practicing my sick voice until I genuinely couldn't speak normally anymore — that's literally my excuse today"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
