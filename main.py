"""One-Line Memecoin Pitch entry.

A made-up memecoin pitch, delivered with a completely straight face.

MISSED IT ($MISS) does not exist. Its pitch names the one experience
every trader recognises — selling, then watching the chart pump without
you — and blames it on the market holding a personal vendetta. The name
and the joke belong together: the coin is the regret itself, and the
promise is the curse every seller already believes in.

Pure Python standard library only.
"""

import os

MAX_CHARS = 160

LINE = (
    "MISSED IT ($MISS) — the only coin that pumps every time you sell, "
    "guaranteed by the market's personal vendetta against you."
)


def validate(line: str) -> None:
    """Validate the entry line against the bounty rules."""
    if not line:
        raise ValueError("LINE must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"LINE is {len(line)} chars, over the {MAX_CHARS}-char limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("LINE must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("LINE must not contain control characters")
    if line != line.strip():
        raise ValueError(
            "LINE must not have leading/trailing whitespace "
            "(single line, 1-160 chars, no trailing newline)"
        )
    if "$MISS" not in line:
        raise ValueError("LINE must name the coin ticker ($MISS)")


def main() -> None:
    validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written and confirm it is exactly the validated
    # line: the grader reads this file, so a partial or altered write must
    # fail loudly here instead of shipping a broken entry.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError(f"{path} does not contain the validated line")
    print(f"Wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
