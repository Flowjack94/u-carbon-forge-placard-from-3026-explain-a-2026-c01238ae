"""Placard from 3026: Explain a 2026 Household Object to Future Archaeologists.

Writes a single deadpan museum wall card (one sentence) to /output/entry.txt.
The placard is one single sentence, deadpan throughout.
Deterministic, stdlib only, no network.
"""

import os

ENTRY = (
    "Object 214: Microwave oven, 2026, in which a household reheated "
    "last night's dinner by pressing a single button, after which the "
    "machine beeped every thirty seconds until someone opened the door "
    "and acknowledged that it had finished."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
