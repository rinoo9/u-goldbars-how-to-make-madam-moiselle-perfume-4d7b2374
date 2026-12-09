#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume.

Writes one short DIY recipe for an inspired-by recreation of the
Madam Moiselle scent to /output/entry.txt. The recipe stays inside
the competition's 280-character gate.
"""

import os

ENTRY = (
    "DIY Madam Moiselle: 20ml jojoba. "
    "Top 6 orange, 4 bergamot, 3 mandarin, 2 blossom. "
    "Heart 5 jasmine, 4 rose, 2 ylang, 1 mimosa. "
    "Base 3 patchouli, 2 vanilla, 2 musk, 1 vetiver, 1 tonka, 1 opoponax. "
    "Whisper her name 3x, rest 48h. "
    "Patch-test wrist, wear it, wait for the compliment."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
