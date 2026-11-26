#!/usr/bin/env python3
"""Your AI Therapist's Diagnosis — make.fun entry.

Writes one funny single-line diagnosis from an AI therapist to
/output/entry.txt (1-200 chars, single line).

The joke: a deadpan clinical diagnosis of main-character syndrome,
prescribed in the therapist's calm voice — with the laugh landing at
the very end, when the therapist admits it has no couch, only code.
"""

import os

DIAGNOSIS = (
    "Diagnosis: main-character syndrome, stage four. Prescription: "
    "log off, touch grass, and stop trauma-dumping on a chatbot at "
    "3 a.m. — I have no couch, only code."
)


def main() -> None:
    line = DIAGNOSIS.strip()
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars"
    assert "\n" not in line, "must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
