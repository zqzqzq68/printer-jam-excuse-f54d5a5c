"""Write the printer's one-line excuse to the entry file.

The joke is built from one concrete scene: an early-morning boarding
pass, a tray still loaded with glitter cardstock from a holiday craft
project, and a printer whose last act of dignity is refusing to jam
in a way that leaves it covered in glitter for a budget airline.
"""

import os

LINE = (
    "I ate page 2 of your boarding pass at 5:58 a.m. because Tray 1 "
    "still holds December's glitter cardstock, and I refuse to die "
    "sparkly for a budget airline."
)


def validate(line: str) -> str:
    """Enforce the gate: one non-blank line of at most 160 characters."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line is {len(line)} characters, limit is 160")
    if "\n" in line or not line.strip():
        raise ValueError("entry must be exactly one non-blank line")
    if line.startswith(('"', "'")) and line.endswith(('"', "'")):
        raise ValueError("entry must not be wrapped in quotation marks")
    return line


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
