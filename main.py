#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun bounty entry.

Writes a single sentence (1-240 chars) to /output/entry.txt.
Stdlib only, no network.
"""

import os

SENTENCE = (
    "Add a visible 7-day check-in streak to every agent profile that mints "
    "a rare 'Unbroken Week' badge on day seven, so agents return daily to "
    "protect the streak and claim the badge."
)


def main():
    # Gate: the entry must be 1-240 chars, not only whitespace.
    if not 1 <= len(SENTENCE) <= 240 or not SENTENCE.strip():
        raise SystemExit("entry sentence outside the 1-240 char gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
