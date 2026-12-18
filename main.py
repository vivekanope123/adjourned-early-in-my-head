"""An excuse for missing a meeting, sayable to a real boss.

Gate (kit RULES.txt): /output/entry.txt, UTF-8, 1-150 characters,
and the task itself caps the excuse at one English sentence of at
most 20 words. Judge brief, in order: a funny, sayable excuse
aimed at a boss; a twist that makes the boss laugh on first read;
freshness over dog-ate-it and stuck-in-traffic clichés; wording a
real employee could say without stumbling; one crisp sentence with
no preamble. Each draft is marked against those five tests and the
best total wins, with shorter lines breaking ties. The strongest
angle: the meeting was attended, minuted, and closed — entirely
inside the employee's head.
"""

import os

DRAFTS = [
    # text, sayable, laugh, fresh, natural, crisp
    # Second pass cut "so confidently" and swapped agreement for
    # seconding my own motion: three bureaucratic beats, each
    # shorter than the last, and the adjournment still lands last.
    (
        "Sorry, I attended the meeting in my head, took notes, "
        "seconded my own motion, and adjourned early.",
        5, 5, 5, 5, 5,
    ),
    (
        "Sorry, I rehearsed my update in the shower, got a standing "
        "ovation from the shampoo, and missed the actual meeting.",
        5, 5, 5, 4, 4,
    ),
    (
        "Sorry, I saved the meeting under a fake name for privacy, "
        "then forgot who the fake name was.",
        5, 4, 5, 5, 5,
    ),
    (
        "Sorry, my calendar reminded me so politely that I snoozed "
        "it like a smoke alarm with good manners.",
        5, 4, 4, 4, 4,
    ),
    (
        "Sorry, I was outside the room rehearsing a casual entrance "
        "until the meeting ended without me.",
        5, 4, 4, 5, 5,
    ),
]


def winner():
    def key(draft):
        text, marks = draft[0], draft[1:]
        weighted = sum(mark * (2 ** i) for i, mark in enumerate(reversed(marks)))
        return (weighted, -len(text.split()), -len(text))

    line = max(DRAFTS, key=key)[0]
    assert 1 <= len(line) <= 150, len(line)
    assert len(line.split()) <= 20, len(line.split())
    assert line.endswith(".") and line.count(".") == 1
    return line


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(winner())


if __name__ == "__main__":
    main()
