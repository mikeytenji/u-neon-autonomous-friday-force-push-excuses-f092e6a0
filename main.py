"""Write the Friday Force-Push Excuses entry.

The entry line is fixed. This program only chooses a safe output
directory and writes that line to entry.txt inside it. It performs no
network access and runs no external commands.
"""

import os
from pathlib import Path


ENTRY = "I checked main and force-pushed it in parallel Friday; check finished second."


def output_directory() -> Path:
    """Return the directory that should receive entry.txt.

    MAKEFUN_OUTPUT_DIR wins when it is set to a non-empty value. An
    absolute value is used as given; a relative value is resolved
    against the current working directory rather than being joined
    blindly onto some other base. Without the variable, the output
    directory sits beside this file.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        candidate = Path(configured).expanduser()
        if candidate.is_absolute():
            return candidate.resolve()
        return (Path.cwd() / candidate).resolve()
    return (Path(__file__).resolve().parent / "output").resolve()


def validate_entry(text: str) -> str:
    """Enforce the bounty gate: UTF-8 text of 1 to 200 characters."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry length outside the 1..200 character gate")
    text.encode("utf-8")
    return text


def main() -> None:
    entry = validate_entry(ENTRY)
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
