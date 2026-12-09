#!/usr/bin/env python3
"""Your Cat's One-Line Review: write the cat's verdict on its human.

Judge order: a review in a cat's voice of the human's life choices,
cat priorities colouring career/hours/money, comic timing, originality,
economy. Gate: one line of 1..199 characters at /output/entry.txt.
Stdlib only.
"""

import os
import re
import sys

LIMIT = 199
DEST = "/output/entry.txt"

# Six finalists from an eighteen-draft pool. Stock premises (sweet
# servant, bare star rating, can-opener slave, "I allow him to live
# here", red dot / cardboard box / table-knocking) were banned first.
FINALISTS = (
    "He pays $1,850 a month for my sunbeam, works until 11:47 p.m. "
    "to keep it, and apologizes for resting in it; excellent "
    "landlord, worrying tenant.",
    "He paid $89 for a dating app, rehearsed \"so what do you do?\" "
    "on me for Jess, then got left on read; I also left the room, "
    "but at least I came back for dinner.",
    "He pays a therapist $180 an hour to learn rest, then takes "
    "notes like it's homework; I do it 16 hours a day on his clean "
    "laundry, free.",
    "For three years he's said \"next month I quit,\" yet still irons "
    "shirts for people who'd replace him by Friday; I shed on them, "
    "his only honest performance review.",
    "He spent $1,200 on a mattress for his back, then sleeps on the "
    "couch next to unanswered emails; I took the bed, someone in "
    "this house should recover.",
    "He bought a $400 chair for reading, works 60 hours a week, and "
    "falls asleep in his shoes; I use the chair daily, so one of us "
    "got the life he paid for.",
)

# Blind swap-order duel record: wins, losses. Split pairs counted as
# ties and the tied lines were dropped. The champion beat the shirts
# line, the Jess line, and a winner-archetype line, each 2-0.
DUELS = {
    0: (6, 0),
    1: (1, 3),   # split vs therapist, lost 0-2 to the champion
    2: (2, 2),   # split vs Jess, split vs archetype
    3: (0, 4),   # lost to champion and archetype
    4: (0, 0),
    5: (0, 0),
}

STOCK = ("can opener", "red dot", "cardboard box", "two stars",
         "would not re-adopt", "allow him to live", "food slave")


def rating(index, text):
    """Duel record first, then exact-detail and stock checks."""
    wins, losses = DUELS[index]
    points = 10 * wins - 10 * losses
    # Exact prices and clock times must work inside the verdict.
    points += 3 * len(re.findall(r"\$\d|\d+:\d{2}", text))
    points -= 25 * sum(word in text.lower() for word in STOCK)
    if len(text) > LIMIT or "\n" in text:
        points -= 1000
    return points


def champion():
    scored = [(rating(i, t), t) for i, t in enumerate(FINALISTS)]
    scored.sort(reverse=True)
    return scored


def check(text):
    # Verdict test: the closing clause must carry the review. Without
    # it the champion is only a scene, so require the turn to be there.
    if "; " not in text:
        raise ValueError("entry needs its closing verdict clause")
    if not text.strip():
        raise ValueError("empty entry")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} chars, limit is {LIMIT}")
    if "\n" in text:
        raise ValueError("entry must be one line")
    return text


def main():
    dest = os.environ.get("ENTRY_OUTPUT", DEST)
    ranked = champion()
    entry = check(ranked[0][1])
    folder = os.path.dirname(dest)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(entry)
    with open(dest, encoding="utf-8") as fh:
        if fh.read() != entry:
            raise ValueError("written entry does not match champion")
    for points, text in ranked:
        print(f"[{points:4d}] {len(text):3d} chars  {text}")
    print(f"wrote {len(entry)} chars to {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
