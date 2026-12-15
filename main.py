"""Missed the 9 AM Call? Best One-Line Excuse Wins — make.fun entry.

Writes one short excuse for missing a 9 AM call to /output/entry.txt.
"""

import os

EXCUSE = (
    "Sorry I missed 9 AM: I was punctual in the wrong meeting and only "
    "realized at 'welcome to onboarding'."
)


def main() -> None:
    # Gate: the entry must be 1-120 UTF-8 characters, not only whitespace,
    # and a single line (no internal newlines).
    text = EXCUSE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 120, f"entry length {len(text)} outside 1-120"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
