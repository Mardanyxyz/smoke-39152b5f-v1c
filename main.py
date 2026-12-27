"""Write the smoke detector's one-line restaurant review.

The gag is chef-speak versus evidence. The detector screamed for eleven
minutes, and the cook still reached for the menu word "blackened", as if
a crust and a smoke signal were the same course. One concrete detail
(eleven minutes), one relatable excuse, twist in the final clause.
"""

import os

LINE = (
    "I screamed for eleven minutes, he fanned me with a tea towel, "
    "and still called it 'blackened' — sir, that chicken had a smoke "
    "signal, not a crust."
)
MAX_CHARS = 180


def output_path():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(output_dir, "entry.txt")


def check_gate(text):
    if not text.strip():
        raise ValueError("entry.txt would be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry.txt is {len(text)} chars, gate is {MAX_CHARS}")


def main():
    check_gate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # The file on disk, not just the source string, must pass the gate.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    check_gate(written)
    if written != LINE:
        raise ValueError("entry.txt on disk differs from LINE")


if __name__ == "__main__":
    main()
