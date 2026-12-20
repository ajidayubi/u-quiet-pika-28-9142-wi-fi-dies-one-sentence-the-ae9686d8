#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence — the backup plan for when the Wi-Fi dies
completely — to entry.txt in the output directory. The plan promotes
the household cat, who already naps on the router and ignores every
complaint, to head of IT.
"""
import os
from pathlib import Path

SENTENCE = (
    "When the Wi-Fi dies, I promote the cat to head of IT: she already "
    "naps on the router, knocks cables off the desk, and ignores every "
    "complaint like senior management."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
