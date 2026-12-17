"""Biscuits for the Incident Call.

Writes the most polite one-line message to leave after
wiping the production database by mistake to
/output/entry.txt, as the program/v1 harness expects.
The line is 180 characters, inside the 200-character gate.
"""

import os

LINE = (
    "Please forgive me \u2014 I deleted production, entirely my fault and no excuses. "
    "I'll restore every backup row by row, hold the pager all night, and bring "
    "biscuits to the incident call."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    assert "\n" not in LINE, "the apology must stay on one line"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local run outside the grader sandbox: write beside this file.
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
