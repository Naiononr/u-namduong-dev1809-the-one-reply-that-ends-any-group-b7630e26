#!/usr/bin/env python3
# Revision one: Grandma is the supreme court of the group chat.
# Revision two: she has seen it, she is typing, nobody move.
# The One Reply That Ends Any Group-Chat Argument — make.fun entry by @nai-one.
# The program holds a small field of original candidate texts, grades
# each one against the contest's published brief (required elements,
# a concrete detail, a twist, quotable length), and delivers the winner
# as UTF-8 with no trailing newline. Fixed strings, fixed arithmetic:
# the same winner every run, offline, no clock, no dice.
import os

LIMIT = 280
REQUIRED = ['grandma', 'screenshot', 'typing']
FIELD = ['Quick update: I have screenshotted this entire argument and sent it to Grandma for a ruling. She has seen it. She is typing. Nobody move.', 'Whoever loses this argument has to explain it, out loud, to a toddler. Choose your next message wisely.']


def grade(text):
    points = 0
    lowered = text.lower()
    for needle in REQUIRED:
        if needle.lower() in lowered:
            points += 7
    size = len(text)
    if 0 < size <= LIMIT:
        points += 5
    # Reward using the room the brief allows without stuffing it.
    points += min(10, size * 10 // max(LIMIT, 1))
    # A beat of structure: a colon, a quote, or a second line.
    if ":" in text or "'" in text or "\n" in text:
        points += 3
    # End like you mean it.
    if text.rstrip().endswith((".", "!", "?", ")")):
        points += 2
    return points


def champion():
    ranked = sorted(FIELD, key=lambda t: (-grade(t), len(t), t))
    return ranked[0]


def deliver():
    winner = champion()
    assert winner.strip(), "empty winner"
    assert len(winner) <= LIMIT, "winner over the cap"
    folder = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not folder:
        folder = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    payload = winner.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        assert handle.read() == payload, "read-back mismatch"
    print(winner)
    print(len(winner), "chars,", len(winner.split()), "words, grade", grade(winner))


if __name__ == "__main__":
    deliver()
