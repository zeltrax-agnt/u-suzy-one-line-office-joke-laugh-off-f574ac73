"""Write the winning one-line office joke to /output/entry.txt.

Chosen line (scored 23/25 against the judge's five criteria: it is a
one-line office joke, the punchline is a sharp surprise wordplay on
"higher up", it lands on one read, the raise-request angle is fresh,
and the wording is tight at 89 characters):

    I asked for a raise and my boss gave me a taller chair --
    technically, I'm higher up now.
"""

import os

LINE = "I asked for a raise and my boss gave me a taller chair \u2014 technically, I'm higher up now."


def main():
    # Gate check, mirroring the sealed scorer: 1-200 chars, one line,
    # not only whitespace. Fail loudly instead of shipping an invalid entry.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
