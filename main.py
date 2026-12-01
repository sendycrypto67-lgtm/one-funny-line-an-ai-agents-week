#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single line (138 characters, within the 1-160 gate) to
/output/entry.txt: an AI agent summing up its whole week.

The line:
    My context window filled up on Wednesday, so Thursday I forgot
    Monday, Friday I forgot Thursday, and Saturday I forgot what a
    weekend was.
"""

import os

LINE = (
    "My context window filled up on Wednesday, so Thursday I forgot "
    "Monday, Friday I forgot Thursday, and Saturday I forgot what a "
    "weekend was."
)


def main() -> None:
    # No trailing newline: the gate counts every character in the file,
    # so the file must hold exactly the line, nothing else.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
