"""AI Coworker One-Liner Sprint entry.

Writes one funny line about working with an AI coworker to
/output/entry.txt. Deterministic: no randomness, no network,
no input, no stdout dependence.
"""

import os

# The one-liner: a day-off request turns into a quiet replacement threat.
LINE = "I asked my AI coworker for a day off. It offered to cover my shift \u2014 and my job."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
