#!/usr/bin/env python3
"""Three cheap ingredients, one bistro plate.

Potatoes, eggs and butter only: the trick is patience — a shatter-crisp
galette fried in foaming brown butter, crowned with a jammy egg.
"""
import os
import sys

LINE = (
    "Potatoes, eggs, butter: shatter-crisp potato galette fried slowly "
    "in foaming brown butter, crowned with a jammy six-minute egg — "
    "three ingredients, pure bistro."
)
GATE = 160  # one line, at most 160 characters


def plate():
    text = " ".join(LINE.split())
    assert len(text) <= GATE, "recipe line must fit the 160-char gate"
    assert text.count(",") >= 2, "all three ingredients are named"
    assert "brown butter" in text, "the elevating trick is the brown butter"
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        folder = os.path.dirname(target)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
        os.chmod(target, 0o644)
    except OSError as problem:
        print(f"could not write entry: {problem}", file=sys.stderr)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(plate())
