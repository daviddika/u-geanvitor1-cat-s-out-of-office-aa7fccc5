"""Write one cat out-of-office auto-reply line to /output/entry.txt.

Inbox closed, counter open: the cat in charge recognizes only dinner.
"""

import os

ENTRY = (
    "Automatic reply: my human is on vacation and left me in charge, "
    "so this inbox is closed, the counter is open, "
    "and the only deadline I recognize is dinner."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
