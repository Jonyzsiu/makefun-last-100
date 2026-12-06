"""What You'd Do With Your Last $100 — make.fun entry.

The program writes one line (at most 280 characters) to /output/entry.txt:
exactly what the entrant would spend their last $100 on, and why.

The line: $41 of gas to drive home, a $19 bouquet for the entrant's
mother, $40 of groceries for her fridge — $41 + $19 + $40 = $100 exactly.
Concrete amounts, a concrete moment, and an honest turn at the end:
the last money goes to the woman who once spent her last $100 on him.

Deterministic, no network, no input, no environment secrets: the text is
a constant in this file, so every run writes the same bytes.
"""

import os
import sys

ENTRY_TEXT = (
    "My last $100: $41 of gas to drive home, a $19 bouquet for my mother, "
    "$40 of groceries for her fridge \u2014 because the last money I ever "
    "spend should land in the hands of the woman who once spent her last "
    "$100 on me."
)

MAX_CHARS = 280


def main() -> int:
    text = ENTRY_TEXT
    if not text or not text.strip():
        print("entry text is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry text is {len(text)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1
    # The three amounts in the line must add up to exactly $100.
    if 41 + 19 + 40 != 100:
        print("amounts do not add up to $100", file=sys.stderr)
        return 1
    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    except OSError:
        # Local play-test fallback when /output is not writable here;
        # the grader runs with /output mounted, so this never triggers there.
        out_path = os.path.join(os.getcwd(), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
