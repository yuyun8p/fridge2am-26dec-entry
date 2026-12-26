"""The smart fridge's 2 AM excuse for the missing snacks.

Idea: the fridge plays the loyal guard betrayed by the owner's own
'just checking' visit, so the guilt lands back on the human.
"""

import os

ENTRY = (
    "I guarded those leftovers since midnight. Your 2 AM "
    "'just checking' ate the evidence."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
