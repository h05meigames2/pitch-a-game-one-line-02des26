"""HUSHKEEPER — one-line game pitch (<=140 characters including newline).

Writes the single pitch line to /output/entry.txt.
No dependencies, no network.
"""

import os

PITCH = "In HUSHKEEPER, you tune a lighthouse whose beam replays the town's lost memories; point it wrong and the sea forgets you ever existed."

assert len(PITCH) <= 139, f"pitch too long: {len(PITCH)} chars"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")
    # Verify the written file itself stays within the 140-character limit.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert len(written) <= 140, f"entry.txt too long: {len(written)} chars"
    print(PITCH)
    print(f"characters (excluding newline): {len(PITCH)}")
    print(f"total bytes in entry.txt: {len(PITCH) + 1}")


if __name__ == "__main__":
    main()
