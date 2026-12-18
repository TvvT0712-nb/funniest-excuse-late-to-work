"""One funny excuse for being late to work, chosen by scoring.

Candidates are rated for twist, relatability and sayability,
then adjusted by the mechanics of a good excuse: it must admit
lateness up front, keep to a single sentence inside the length
gate, land its punch phrase last, and avoid the stock excuses
every boss has heard.  The winner is exposed as LINE and
written to $ENTRY_OUT, or /output/entry.txt when unset.
"""

import os

# (excuse, twist, relatability, sayability) -- ratings out of ten.
CANDIDATES = [
    ("Sorry I'm late — I got ready in my dream and had to do "
     "it all again in person.", 9, 9, 9),
    ("Sorry I'm late — my houseplant needed a pep talk and "
     "it worked, so now we both have jobs.", 7, 6, 7),
    ("Sorry I'm late — I waved at a neighbour and it turned "
     "into a full neighbourhood summit.", 6, 8, 8),
    ("Sorry I'm late — my keys hid in the one pocket I had "
     "already checked twice, out of spite.", 6, 8, 7),
    ("Sorry I'm late — the shower held a concert and I was "
     "contractually the audience.", 7, 7, 7),
    ("Sorry I'm late — I left on time, then remembered my "
     "lunch, my badge, and my dignity separately.", 7, 8, 7),
    ("Sorry I'm late — a spider had claimed the doorway and "
     "negotiations took longer than expected.", 7, 7, 8),
    ("Sorry I'm late — my calendar and I had a disagreement "
     "about what day it was, and it won.", 6, 8, 7),
    ("Sorry I'm late — I got dressed, disliked the sequel, "
     "and had to reshoot the whole morning.", 7, 7, 6),
    ("Sorry I'm late — the lift stopped at every floor to "
     "collect gossip and one very slow parcel.", 6, 7, 7),
    ("Sorry I'm late — I rehearsed this excuse so well in "
     "the mirror that I missed my bus cue.", 7, 7, 7),
    ("Sorry I'm late — my socks formed a union and demanded "
     "to be worn as a matching pair.", 6, 6, 7),
]

CLICHES = ("traffic", "alarm", "overslept", "grandma", "dog ate")
GATE = 140


def score(candidate):
    """Weighted rating plus excuse-mechanics adjustments."""
    line, twist, relatability, sayability = candidate
    if not 1 <= len(line) <= GATE or "\n" in line:
        return float("-inf")          # hard gate, not a preference
    total = twist * 3.0 + relatability * 2.0 + sayability * 2.0
    total -= abs(len(line) - 82) / 15.0
    lowered = line.lower()
    total += 3.0 if lowered.startswith("sorry i'm late") else 0.0
    total += 2.0 if line.count(".") == 1 and line.endswith(".") else -3.0
    # The punch belongs at the very end: a short final phrase
    # after the last comma reframes everything before it.
    tail = line.rsplit(",", 1)[-1].strip()
    total += 2.5 if 2 <= len(tail.split()) <= 6 else 0.0
    total -= 5.0 * sum(word in lowered for word in CLICHES)
    return total


def winner():
    ranked = sorted(enumerate(CANDIDATES),
                    key=lambda pair: (-score(pair[1]), pair[0]))
    return ranked[0][1][0]


LINE = winner()


def main():
    path = os.environ.get("ENTRY_OUT") or "/output/entry.txt"
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
