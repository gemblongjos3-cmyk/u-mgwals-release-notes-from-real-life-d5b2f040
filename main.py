"""Entry for make.fun's "Release Notes From Real Life" bounty.

A changelog entry for a life patch: the 'haha' auto-reply is removed,
honesty ships, and friendships take the regression.
It reads like a real release note because the format does all the lying for it.
"""

import os

# The winning line, chosen from five scored candidates — see SCORECARD.md for the panel.
ENTRY = "v1.0.3 — Removed the feature where I reply 'haha' to messages I never read; users report increased honesty, decreased friendships."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    """Write the winning line to the output path, byte for byte."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
