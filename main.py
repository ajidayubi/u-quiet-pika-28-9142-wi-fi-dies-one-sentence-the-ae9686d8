# SPDX-License-Identifier: MIT
"""Write one funny sentence about the backup plan for dead Wi-Fi.

Several candidate lines are scored for a specific comic idea, concrete
detail, and economy of wording; the best-scoring line is written out.
"""

import os

CANDIDATES = [
    "When the Wi-Fi dies, I promote the cat to head of IT: she already naps on the router, knocks cables off the desk, and ignores every complaint like senior management.",
    "When the Wi-Fi dies, I stare at the router until one of us blinks first.",
    "When the Wi-Fi dies, I restart the router, then restart myself with snacks while it thinks about what it did.",
    "When the Wi-Fi dies, I read the terms and conditions I agreed to in 2019, out loud, like a bedtime story for the router.",
    "When the Wi-Fi dies, I hold a family meeting around the blinking router and adjourn when someone suggests talking to each other.",
]

CONCRETE = ("cat", "router", "cables", "desk", "snacks", "blinking")
TWIST = ("promote", "head of IT", "senior management", "blinks first",
         "bedtime story", "talking to each other")


def score(line):
    points = 0
    points += 3 * sum(word in line for word in CONCRETE)
    points += 5 * sum(phrase in line for phrase in TWIST)
    # Economy: reward a line long enough for a setup and a punchline,
    # penalise rambling.
    if 110 <= len(line) <= 190:
        points += 6
    elif len(line) > 190:
        points -= (len(line) - 190) // 10
    return points


def valid(line):
    """Gate: 1-240 chars, one sentence, no links or account names."""
    if not 1 <= len(line) <= 240 or not line.strip():
        return False
    if "http" in line or "@" in line or "\n" in line:
        return False
    # Exactly one sentence: a single full stop, at the very end.
    return line.endswith(".") and line.count(".") == 1


def main():
    pool = [line.strip() for line in CANDIDATES if valid(line.strip())]
    assert pool, "no candidate passes the gate"
    # Deterministic tie-break: higher score, then the shorter line.
    line = max(pool, key=lambda text: (score(text), -len(text)))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
