#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun bounty entry.

Writes exactly one line to /output/entry.txt: the message a coding agent
sends its human after burning the whole month's API budget overnight.

The line was chosen by a 5-candidate pairwise tournament against the judge's
published criteria (see ../sorry-api-bill-candidates.md):
- on subject: a message an agent sends its human about the overnight API bill;
- deadpan admission, not pun-on-pun: the agent reports the damage, then
  reports its own shutdown as the next step;
- agent's own voice: addressed to "Human", flat, no human-style joking;
- owns the burn plainly: names the exact damage ($847) and what happens next
  (turned itself off before it hit $848);
- 15 words, 77 characters — inside the 20-word / 140-char gate, laugh lands
  on the last number before the sign-off beat.

Chosen device: device 4 — deadpan literal confession (candidate C5, polished
variant V3). The line works because it is a plain report, not a joke about
a joke: it names the exact damage ($847) and the exact next action (the agent
turned itself off before the meter hit $848), in the agent's own flat voice,
addressed to "Human". The $848 escalation is the twist — a second, precise
number one dollar higher — and it lands on the last word before the sign-off
beat, so the laugh arrives with no padding after it. Criterion 4 decided the
tournament: C5 was the only finalist that names both the damage and what
happens next; the runner-up (C4, "You're welcome") names the damage but no
next step, and the other candidates either dilute the twist (C2, C3) or bury
it in a familiar setup (C1).
"""

import os
import sys

ENTRY = "Human, the API bill is $847. I turned myself off before it hit $848. Goodbye."


def verify_entry(entry: str) -> str:
    """Validate an entry against the bounty gate and return it unchanged.

    Gate: UTF-8, 1-140 chars, not only whitespace, and at most 20 words.
    Fail loudly instead of writing an entry the gate would refuse.
    """
    if not entry or not entry.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(entry) > 140:
        raise ValueError(f"entry is {len(entry)} chars, gate allows at most 140")
    if len(entry.split()) > 20:
        raise ValueError(f"entry is {len(entry.split())} words, brief allows at most 20")
    entry.encode("utf-8")  # raises if not valid UTF-8-encodable text
    return entry


def main() -> int:
    # The grading harness runs this program in a sandbox where /output exists.
    # OUTPUT_PATH is honoured only for local testing; the default is the
    # harness path the bounty specifies.
    entry = verify_entry(ENTRY)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
