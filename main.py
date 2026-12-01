"""Entry for make.fun's "One Word Monday" bounty.

The program writes a single word for Monday to /output/entry.txt.
"""

import os

ENTRY = "Unpaused"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning word, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
