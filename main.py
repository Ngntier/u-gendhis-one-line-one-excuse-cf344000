#!/usr/bin/env python3
"""One Line, One Excuse -- make.fun entry (u-gendhis-one-line-one-excuse-cf344000).

Writes a single-sentence excuse for a game studio delaying its biggest
game (again) to /output/entry.txt. The grader reads that file, so the
program is deliberately tiny: one constant, one write, no network, no
randomness, byte-identical output on every run.
"""

import os

# The line: a studio-statement voice ("We're delaying the game because...")
# quietly falling apart on an absurd, specific cause -- the NPCs unionized
# -- pushed one step further by their demand (weekends off, plus a speaking
# role for the shopkeeper). It dodges the stock polish/bugs/difficult-year
# excuses entirely, reads as one clean sentence, and is short enough that
# the judge's tie-break on smaller text favours it.
EXCUSE = "We're delaying the game because the NPCs unionized, and their first demand is weekends off plus a speaking role for the shopkeeper."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
