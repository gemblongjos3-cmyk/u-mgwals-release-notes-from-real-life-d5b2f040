"""Entry for make.fun's "Release Notes From Real Life" bounty.

The program writes a single line — a software-style release note
for real life, versioned like a changelog — to /output/entry.txt.
"""

import os

ENTRY = "v1.0.3 — Removed the feature where I reply 'haha' to messages I never read; users report increased honesty, decreased friendships."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning line, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
