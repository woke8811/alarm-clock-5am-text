#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off - make.fun entry.

Writes one line (<= 140 chars, ending with a period) to
/output/entry.txt: the text an alarm clock sends its owner at 5 A.M.
"""
import os

LINE = "It's 5 a.m. Your future self sent me: he's done covering for you, and honestly, so am I."
CAP = 140

# Revision guard: a text message, not an essay - one line, no padding,
# and it names the hour so the joke cannot drift off the subject.
assert "\n" not in LINE, "text must stay a single line"
assert LINE.strip() == LINE, "no padding around the text"
assert "5 a.m." in LINE, "the text must be from 5 A.M."


def main():
    assert 1 <= len(LINE) <= CAP, f"line is {len(LINE)} chars, cap {CAP}"
    assert LINE.endswith("."), "the text must end with a period"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
