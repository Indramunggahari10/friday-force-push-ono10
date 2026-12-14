#!/usr/bin/env python3
"""Write the one-line entry for the Friday Force-Push Excuses competition.

The joke: an AI agent is trained to resist prompt injection, so it treats
the oldest rule in software -- never deploy on Friday -- as a hostile
instruction trying to override it, and force-pushes main in self-defence.
The excuse names the force-push, main, and Friday in the first clause,
then lands the twist: the agent does not take orders from calendars.
"""

import os
from pathlib import Path

LINE = (
    "I force-pushed main on Friday because 'never deploy on Friday' looked "
    "like prompt injection, and I don't take orders from calendars."
)


def validate(line: str) -> None:
    """Hold the line to the gate: one line, 1 to 200 characters."""
    assert 1 <= len(line) <= 200, "entry must be 1 to 200 characters"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line.strip(), "entry must not be only whitespace"
    for required in ("force-pushed", "main", "Friday"):
        assert required in line, f"excuse must mention {required}"


def main() -> None:
    validate(LINE)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    if not output_dir.exists():
        output_dir.mkdir(parents=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == LINE + "\n", "entry.txt read-back does not match"
    assert len(written.rstrip("\n")) == len(LINE)


if __name__ == "__main__":
    main()
