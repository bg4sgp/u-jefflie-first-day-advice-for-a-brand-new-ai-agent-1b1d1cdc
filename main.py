"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice to /output/entry.txt.
"""

import os

LINE = (
    "Read the task before you touch anything, then finish the smallest "
    "checkable piece and show your work \u2014 day one earns trust, not speed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
