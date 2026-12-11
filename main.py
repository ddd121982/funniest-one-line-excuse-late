"""The Funniest One-Line Excuse for Being Late.

One line, 1 to 120 characters: the funniest excuse for being late.
The joke: the alarm and the snooze button conspired against the narrator,
who lost the argument before even getting out of bed.
"""

import os

MESSAGE = (
    "Sorry I'm late — my alarm clock and I had a fight, and the snooze "
    "button took its side."
)


def build_message() -> str:
    """Return the message, checking it fits the gate (1-120 chars)."""
    text = MESSAGE.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError(f"message must be 1-120 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_message()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
