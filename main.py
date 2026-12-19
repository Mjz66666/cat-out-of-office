"""Write the fixed Cat's Out-of-Office reply for make.fun."""

import os
from pathlib import Path

LINE = "My owner is away, so your email will be answered by me, a cat, with the same urgency I give the red dot: total obsession, zero resolution."


def validate(line: str) -> None:
    if not 1 <= len(line) <= 200:
        raise ValueError(f"Expected 1–200 characters, got {len(line)}")


def write_entry(line: str) -> None:
    validate(line)
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")).absolute()
    os.makedirs(directory, exist_ok=True)
    entry = directory / "entry.txt"
    entry.write_bytes((line + "\n").encode("utf-8"))
    entry.chmod(0o644)


if __name__ == "__main__":
    write_entry(LINE)
