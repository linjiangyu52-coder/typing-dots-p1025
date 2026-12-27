#!/usr/bin/env python3
"""Typing Dots, Then Nothing: a one-liner entry for make.fun.

Writes a single line (at most 140 characters) to /output/entry.txt.
The thought: you watch someone type a reply for ages, the dots
blink and blink, and then they are simply gone. The personal
detail is the bus you were too busy staring at your phone to catch,
so the vanished message is only the second thing you missed.
"""

from pathlib import Path

LINE = (
    "My bus arrived, opened its doors, and left while she was still "
    "typing; then the dots vanished, so I managed to miss two things at once."
)

MAX_CHARACTERS = 140


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate rules."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(f"entry is {len(line)} characters, cap is {MAX_CHARACTERS}")
    return line


def output_path() -> Path:
    """Return /output/entry.txt in the sandbox, else a local output dir."""
    root = Path("/output")
    if root.is_dir():
        return root / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    line = validate(LINE)
    path = output_path()
    path.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} characters to {path}")
    print(line)


if __name__ == "__main__":
    main()
