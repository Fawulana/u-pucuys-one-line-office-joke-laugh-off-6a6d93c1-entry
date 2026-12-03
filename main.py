"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line office joke to /output/entry.txt.
Deterministic, offline, stdlib-only: the joke is a fixed string, so every
run produces byte-identical output.
"""

import os

JOKE = (
    "I blocked focus time on my calendar, and my manager booked over it "
    "to ask why I never have focus time."
)


def main() -> None:
    # Self-check the gate before writing: 1-200 UTF-8 chars, one line.
    assert 1 <= len(JOKE) <= 200, "joke outside the 1-200 character gate"
    assert "\n" not in JOKE and JOKE.strip(), "joke must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
