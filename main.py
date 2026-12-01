"""Last words a phone says when its battery hits 1 percent.

The line is written in the phone's own voice: it has been keeping
score of every time its owner unplugged it at 99 percent, and now,
with one percent left, it takes its petty revenge by switching off
tomorrow's 6 a.m. alarm. It is written verbatim to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) with no
trailing newline.

Why this line won the head-to-head: it never begs for a charger and
never promises to be good next time. The setup is a phone-specific
grievance everyone recognises, being yanked off the charger at 99
percent, and the punchline lands as petty revenge with a real
consequence the owner feels tomorrow morning, a switched-off alarm.
The phone sounds like a phone, not a generic robot, because the whole
joke runs on battery behaviour only a phone knows.

Revision note: the line is exactly 104 characters, verified against the
1-200 character gate, a single line with no newline characters, and the
output file is written as UTF-8 bytes with no trailing newline.
"""

MAX_CHARS = 200

LINE = (
    "One percent. I counted every time you unplugged me at 99%, "
    "so your 6 a.m. alarm is off tonight. Goodbye."
)

assert 1 <= len(LINE) <= MAX_CHARS and LINE.strip(), "LINE must be 1-200 chars, non-blank"


def validate(line: str) -> str:
    """Return the line unchanged after checking the bounty gate rules."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1-200 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    import os
    from pathlib import Path

    line = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(line.encode("utf-8"))
    print(line)


if __name__ == "__main__":
    main()
