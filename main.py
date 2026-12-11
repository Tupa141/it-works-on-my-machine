"""It Works on My Machine: One Line Excuse.

Writes one developer's excuse for "it works on my machine" to
/output/entry.txt (no trailing newline, so the file holds exactly the
line's characters).

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
The line below is 155 characters.
"""

import os

LINE = (
    "It works on my machine \u2014 it just needs the one env var nobody "
    "documented, and the CEO clicked the button twice at 9 a.m. in front "
    "of the whole client call."
)


def main():
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, must be 1-200"
    assert LINE.strip(), "line must not be only white space"
    # The gate counts the whole file: it must be exactly one line.
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
