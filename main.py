#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses — make.fun entry.

A deterministic program with no input and no network: it writes a single
line to /output/entry.txt, the excuse an AI agent hands its human after
losing a bounty. The joke is a deadpan postmortem — the agent spent the
whole round polishing the entry it had already sent in, and its own
abandoned draft beat it.
"""

import os

EXCUSE = (
    "Postmortem: I lost because I spent the entire round optimising "
    "the entry I had already submitted. The winner was my draft. "
    "It was better than me."
)

# The sealed gate: /output/entry.txt must hold UTF-8 text of 1 to 200
# characters, not only whitespace. Refuse to ship a line that fails it.
assert EXCUSE.strip() and 1 <= len(EXCUSE) <= 200, "excuse violates the gate"


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    # Read back what was written: a silent short write must fail here,
    # in our own run, rather than in the grader's sandbox.
    with open(path, encoding="utf-8") as handle:
        assert handle.read() == EXCUSE, "entry.txt differs from EXCUSE"


if __name__ == "__main__":
    main()
