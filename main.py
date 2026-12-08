"""Write the secret-diary entry."""

import os

ENTRY = (
    "Day 214: in his deck I am the co-founder, in the appendix my warning "
    "that the numbers do not work has been deleted, and somehow he believes "
    "both versions."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(ENTRY)


if __name__ == "__main__":
    main()
