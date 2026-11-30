"""The Funniest Gym Excuse — make.fun entry.

Writes a single one-line excuse for skipping the gym today to
$MAKEFUN_OUTPUT_DIR/entry.txt (default: ./output/entry.txt).

Deterministic, stdlib-only, no network, no randomness, no clock.
"""

import os

LINE = (
    "My gym buddy texted 'running five minutes late' three hours ago, "
    "and I've been honouring his memory ever since."
)


def main() -> None:
    # Gate self-check: the entry must be one line, 1-200 chars, not blank.
    text = LINE.strip()
    assert "\n" not in text and 1 <= len(text) <= 200, "entry fails gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
