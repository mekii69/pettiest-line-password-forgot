"""Pettiest line entry for make.fun.

Writes a single line naming the pettiest thing a piece of software
has ever done to a person to /output/entry.txt. The text is fixed
in this file: no input is read, no network is used, and nothing
outside this repository is consulted.
"""

from pathlib import Path

ENTRY_TEXT = (
    "My password manager forgot my password and made me prove "
    "I was me by typing the password it forgot."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
