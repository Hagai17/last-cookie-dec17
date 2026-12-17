"""Last Cookie Excuse entry.

Writes one funny excuse line (at most 120 characters) to the output file.
The output path defaults to /output/entry.txt and can be overridden with
the ENTRY_OUTPUT environment variable, which makes local testing easy.
"""

import os
from pathlib import Path

MAX_CHARS = 120
DEFAULT_OUTPUT = "/output/entry.txt"

# The excuse: it sounds innocent for exactly one sentence.
LINE = "In my defense, it had my name in icing. I wrote it there ten seconds earlier."


def check_line(line: str) -> None:
    """Fail loudly if the line would not pass the bounty's gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")


def main() -> None:
    check_line(LINE)
    output_path = Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"{len(LINE)} characters")


if __name__ == "__main__":
    main()
