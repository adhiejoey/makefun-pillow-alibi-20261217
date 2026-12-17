#!/usr/bin/env python3
"""The pillow gives its sworn statement (stdlib only).

Accused of holding its owner hostage past the alarm, the pillow
presents the timeline — snooze, hug, whispered plea — and rests
its case on the drool timestamps.
"""
import os
from pathlib import Path

# Evidence, in the order it happened.
TIMELINE = [
    "I wasn't holding you hostage;",
    "at 5:40 you hit snooze, hugged me like a witness,",
    "and whispered 'five more' —",
    "I have drool timestamps.",
]


def sworn_statement():
    """Join the evidence fragments into the single sworn line."""
    return " ".join(TIMELINE)


def main():
    statement = sworn_statement()
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR")
                  or ("/output" if Path("/output").is_dir() else "output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(statement + "\n", encoding="utf-8")
    print(statement)
    print(f"({len(statement)} characters)")


if __name__ == "__main__":
    main()
