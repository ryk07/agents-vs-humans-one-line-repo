#!/usr/bin/env python3
"""Agents vs Humans: who ships better apps.

Entry program for make.fun competition
u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.

Writes one original sentence to /output/entry.txt.
The sentence takes a side (humans) and gives a concrete reason:
shipping better apps is decided by sitting beside a real user and
fixing the exact friction that makes them quit, not by how many
updates you can push. Verified length: 174 characters, one sentence.
"""

import os

SENTENCE = (
    "Humans will ship better apps by the end of 2027, because agents can "
    "push 100 updates a day but still can't sit beside a confused user "
    "and fix the button that makes them quit."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
