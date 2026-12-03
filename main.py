#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan -- make.fun entry.

Writes one short plan to /output/entry.txt (or $ENTRY_OUTPUT when set).
One routine per day, five minutes or less, no equipment, at your desk.
The output is fixed text, so every run writes the same bytes.
"""

import os

TITLE = (
    "Seven-Day Desk-Break Plan -- 5 min/day, no equipment, at your desk."
)

SAFETY = "Move slowly; breathe 4s in, 6s out; stop if it hurts."

DAYS = [
    "Mon 09:30 -- Neck & shoulders: slow rolls 5x each way; ear to "
    "shoulder, 15s/side; chin tucks 8x, hold 5s.",
    "Tue 10:30 -- Eyes: gaze 20 ft away 20s; slow blinks 10x; warm "
    "palms over eyes 20s; near-far focus 5x.",
    "Wed 14:00 -- Posture: sit tall, feet flat; squeeze blades 5s, "
    "6x; arms wide, chest open 15s; stand, hands on hips, arch "
    "10s.",
    "Thu 11:00 -- Hands & wrists: fingers wide 5s, 5x; wrist "
    "circles 10x each way; palms together 15s; shake hands 10s.",
    "Fri 15:30 -- Back & hips: seated twist 15s/side; chair "
    "cat-cow 6x; march in place 30 steps; ankle circles 10x.",
    "Sat 10:00 -- Legs & circulation: calf raises 12x; seated leg "
    "lifts 8x/leg, hold 3s; ankle circles 10x; walk to refill "
    "water, 2 min.",
    "Sun 17:00 -- Breathing reset: sit tall, shoulders down; in "
    "4s, hold 4s, out 6s, 5x; unclench jaw; shake arms; slow neck "
    "roll each way.",
]


def build_entry() -> str:
    lines = [TITLE, SAFETY, ""] + DAYS
    return "\n".join(lines) + "\n"


def main() -> None:
    text = build_entry()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
