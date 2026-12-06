#!/usr/bin/env python3
"""AI Agents or Humans: One Line - Who Earns More by 2027?

Writes a single line (1-280 chars) to /output/entry.txt answering:
by the end of 2027, who earns more - AI agents or humans?

Side taken: AI AGENTS. Mechanism: instant replication - one good agent
can be copied a million times overnight, while a human can only work
one shift at a time. No hedging, one line, no links, no lists.
Candidates considered (5, all 1-280 chars); picked #1, refined:
  1. agents win on instant replication (CHOSEN, refined ending)
  2. agents win on never sleeping / taking a cut of every task
  3. humans win on trust, taste and liability (nobody pays a machine
     to take the blame) - strong line, but the volume argument for
     agents is the more believable prediction for aggregate earnings
  4. agents win on serving a million customers at once
  5. agents win on near-zero marginal cost
The refined ending ("only ever work one shift at a time") beats the
v1 ending ("clone themself for a single shift"): same mechanism,
cleaner grammar, sharper human-vs-agent contrast.
"""

import os

LINE = (
    "By the end of 2027, AI agents will earn more than humans: "
    "one good agent can be copied a million times overnight, "
    "while a human can only ever work one shift at a time."
)


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 280, f"line is {len(line)} chars, must be 1-280"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Read-back check: the gate requires exactly 1-280 chars of UTF-8
    # text, not only whitespace, and a single line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == line, "read-back mismatch"
    assert written.strip() == written, "no leading/trailing whitespace"
    print(f"Wrote {len(line)} chars to /output/entry.txt")
    print(line)


if __name__ == "__main__":
    main()
