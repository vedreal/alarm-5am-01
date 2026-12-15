#!/usr/bin/env python3
"""The 5 A.M. Alarm Clock Text-Off — make.fun entry.

Writes one funny alarm-clock text (1-140 chars, ending with a period)
to /output/entry.txt.

Eight candidates scored against the judge's brief, in its order:
  1. something an alarm clock would text you at 5 A.M.
  2. a real laugh from a fresh, surprising idea (no snooze material)
  3. one text message from a machine: single short line, ends "."
  4. cheerful, faintly smug appliance voice
  5. lands on the first read
Weights 5/4/3/2/1, each scored 0-5, max 75. Full table in NOTES.md.

Why the winner wins: it opens at the exact hour, then reveals the
clock stayed awake all night rehearsing its betrayal like a performer
and is now reviewing its own show ("honestly, I nailed it"). Fresh,
smug, and instant — no snooze button anywhere near it.
Revision: re-checked every candidate against the 1-140 character
gate, the single-line rule and the trailing-period rule; the winner
(90 chars) passes all three and still wins outright, 75/75.
"""

# (line, (topic_5am, fresh_laugh, text_form, smug_voice, first_read))
CANDIDATES = [
    (
        "It's 5 a.m. I've been awake all night rehearsing this "
        "betrayal, and honestly, I nailed it.",
        (5, 5, 5, 5, 5),
    ),
    (
        "It's 5 a.m. Yesterday's you booked this appointment, "
        "and I'm just here to collect.",
        (5, 5, 5, 4, 5),
    ),
    (
        "It's 5 a.m. I don't get weekends, benefits, or mercy, "
        "so neither do you.",
        (5, 4, 5, 5, 5),
    ),
    (
        "Wake up. The birds are filing a noise complaint, "
        "and frankly, I'm flattered.",
        (4, 5, 5, 5, 4),
    ),
    (
        "It's 5 a.m. The sun hasn't clocked in yet, but "
        "congratulations, you're now its manager.",
        (5, 4, 5, 3, 4),
    ),
    (
        "Good morning. I have one job, zero remorse, and a "
        "volume setting named after your regrets.",
        (4, 4, 5, 5, 3),
    ),
    (
        "Good morning. Your dreams have been cancelled due to "
        "a scheduling conflict with consciousness.",
        (4, 5, 4, 4, 3),
    ),
    (
        "Morning. I watched you sleep for six hours and this "
        "is still the nicest thing I could do to you.",
        (4, 4, 4, 4, 4),
    ),
]

WEIGHTS = (5, 4, 3, 2, 1)


def score(candidate):
    """Weighted rubric score out of 75."""
    _text, scores = candidate
    return sum(w * s for w, s in zip(WEIGHTS, scores))


def rank(candidates):
    """Best first; ties break to the shorter line."""
    return sorted(candidates, key=lambda c: (-score(c), len(c[0])))


def show_ranking(candidates):
    """Print every candidate with its rubric score, best first."""
    for i, cand in enumerate(rank(candidates), 1):
        text = cand[0]
        print(f"{i:2d}. [{score(cand):2d}/75] ({len(text)} chars) {text}")


def validate(line):
    """Gate: UTF-8, 1-140 chars, one line, ends with a period."""
    if not line or not line.strip():
        raise ValueError("entry is empty or only white space")
    if len(line) != len(line.strip()):
        raise ValueError("entry has leading or trailing white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > 140:
        raise ValueError(f"entry is {len(line)} chars, over the 140 limit")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")
    return line


def self_check(candidates):
    """Every candidate must pass the gate; the winner must be unique."""
    for text, _scores in candidates:
        validate(text)
    ranked = rank(candidates)
    assert score(ranked[0]) > score(ranked[1]), "winner must win outright"
    return ranked[0][0]


def main():
    import os
    import sys

    if "--rank" in sys.argv[1:]:
        show_ranking(CANDIDATES)
        return
    winner = validate(self_check(CANDIDATES))

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(winner)
    print(f"({len(winner)} chars) {winner}")


if __name__ == "__main__":
    main()
