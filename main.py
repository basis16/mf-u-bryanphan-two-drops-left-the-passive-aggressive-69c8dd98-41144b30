#!/usr/bin/env python3
"""Two Drops Left: the passive-aggressive coffee machine note.

One family-friendly line, at most 180 characters, taped to the shared
coffee machine after someone left two drops in the pot. Several
candidates were drafted; the winner below was picked for the sharpest
polite sting, the clearest wording and the quickest laugh: it thanks
the culprit, reframes the two drops as an art exhibit, and lands the
request inside the joke instead of scolding.
"""
import os
import sys

CANDIDATES = (
    "Thank you to whoever left two drops. We've put them on display as "
    "'Coffee, Minimalist Period.' Next time, please brew enough for the "
    "rest of the gallery.",
    "Lovely news: the pot now offers a two-drop tasting flight. If you'd "
    "like a full cup tomorrow, brewing a full pot remains available.",
    "Thank you to whoever left two drops: we now have a coffee-scented "
    "exhibit. Next time, the brew button also makes actual coffee.",
    "Whoever left two drops, thank you for your generosity. The rest of "
    "us will be sharing them in shifts, one molecule at a time.",
)

# The chosen note: polite on the surface, pointed underneath, and it
# still asks for the one thing the office actually wants. Every draft
# was held to the same 180-character gate before the winner was picked.
assert all(1 <= len(c) <= 180 for c in CANDIDATES)
ENTRY = CANDIDATES[0]


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    out = argv[0] if argv else "/output/entry.txt"
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {out} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
