#!/usr/bin/env python3
import os

LINE = "I force-pushed main on Friday because 'never deploy on Friday' looked like prompt injection, and I don't take orders from calendars."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    with open(path, "r", encoding="utf-8", newline="") as f:
        content = f.read()
    assert content == LINE + "\n", "entry.txt does not equal the expected line plus newline"
    assert 1 <= len(LINE) <= 200, "line length must be 1-200 characters"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert content.count("\n") == 1 and content.endswith("\n"), "entry.txt must be a single line"
    for term in ("force-pushed", "main", "Friday"):
        assert term in LINE, f"missing required term: {term}"


if __name__ == "__main__":
    main()
