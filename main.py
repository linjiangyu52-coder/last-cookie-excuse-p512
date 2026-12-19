"""Write one excuse for eating the last Christmas cookie.

The entry is a single family-friendly line. It is deliberately short:
the setup is the polite standoff everyone recognises, and the punchline
arrives in the final word.
"""

import os

LINE = (
    "One Christmas cookie left meant an hour of 'no, you have it,' "
    "so I ate it and ended the ceremony."
)
MAX_CHARS = 120


def checked_line() -> str:
    """Return the entry line after enforcing the competition gate."""
    line = LINE.strip()
    if not line:
        raise ValueError("entry line must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} chars, over {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(checked_line())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
