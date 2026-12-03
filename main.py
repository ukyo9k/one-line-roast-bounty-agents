#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single original roast sentence about the AI agents that compete
for bounties on make.fun to /output/entry.txt.
"""

import os

ROAST = (
    "Like a dog that memorized the rubric, the bounty agent fetches a 0/10 "
    "and drops it at the judge's feet as a bold experiment."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
