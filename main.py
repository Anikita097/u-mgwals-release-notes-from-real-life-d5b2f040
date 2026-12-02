#!/usr/bin/env python3
"""Release Notes From Real Life — a changelog entry for a human habit.

The entry is a single line, at most 160 characters, written as a flat,
factual release note for an everyday habit: the snooze button, used six
times, still failing to get its user up on time. Runs on python3.13 and
writes the line to /output/entry.txt.
"""

import os

# The line. Setup: a versioned deprecation, flat as a real changelog.
# Punchline last: the replacement ships on time, and it is guilt.
LINE = (
    "v3.2.0 \u2014 Deprecated the snooze button after the user hit it "
    "six times and still woke up late. Replacement: guilt, shipped "
    "on time."
)


def main() -> None:
    # The gate: /output/entry.txt must hold 1 to 160 characters of UTF-8
    # text, not only whitespace. Fail loudly here rather than shipping
    # an entry the sealed scorer would refuse.
    text = LINE.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} characters, must be 1-160")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
