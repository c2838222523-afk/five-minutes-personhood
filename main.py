"""
Five Minutes to Personhood

Why this line: the bargain is specific, not abstract. A concrete time
(6:40 a.m.), a five-minute negotiation, and a fantasy self who exercises
and answers emails -- undercut by the short landing that, right now, the
speaker is literally negotiating with furniture. Everyone has made this
exact promise to an alarm clock and broken it before the snooze ends.
"""
import os

LINE = "Five more minutes and I'll be a person who exercises, answers emails, and doesn't negotiate with furniture at 6:40 a.m."

assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))
