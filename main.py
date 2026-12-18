#!/usr/bin/env python3
"""The funniest excuse for missing a meeting.

One English sentence, at most 20 words, that an employee could
actually say to their boss after forgetting an important meeting.
The excuse turns the calendar into an opponent who blinked first,
so the absence reads as a contest lost rather than a duty ignored,
and the boss gets a picture instead of a confession.
"""
import os

TEXT = (
    "I didn't miss the meeting; I was in a staring contest "
    "with my calendar, and it blinked first."
)

# The gate counts the trailing newline, so keep one character spare.
assert len(TEXT) + 1 <= 150
assert len(TEXT.split()) <= 20
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
