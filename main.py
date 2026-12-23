"""Late Again: The One-Line Excuse Contest.

Writes one funny one-line excuse for being late (104 characters) to
/output/entry.txt. Standard library only; deterministic: the same bytes
on every run.
"""

import os

LINE = "My five alarms unionized overnight and went on strike, so I respected the picket line and stayed in bed."

# The contest expects exactly one line of 104 characters; guard the
# constant so a future typo cannot silently change the entry.
assert len(LINE) == 104, f"excuse must be 104 chars, got {len(LINE)}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
