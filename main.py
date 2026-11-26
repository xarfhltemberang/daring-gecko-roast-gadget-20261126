#!/usr/bin/env python3
"""Write the one-line gadget roast to /output/entry.txt.

The entry is a single original line, well under the 200-character cap,
with no trailing newline — exactly what the gate scorer expects.
"""

import os

ENTRY = (
    "My AirPods die mid-sentence so often that my friends assume "
    "I communicate in dramatic cliffhangers."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
