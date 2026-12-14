"""Write a Coco Mademoiselle-inspired perfume recipe to entry.txt.

The recipe is assembled line by line so each section — materials,
note pyramid, and method — stays easy to audit against the brief:
all nine signature notes, exact drop counts, and safety guidance.
"""

import os

# --- Materials and the note pyramid -------------------------------------
# Twenty fragrance drops in 10 ml of carrier oil gives roughly a
# 10% roll-on strength: noticeable, but gentle enough for daily wear.
OPENING = [
    "Sunrise Citrus Rose — a Coco Mademoiselle-inspired roll-on (10 ml)",
    "",
    "Gather: 10 ml jojoba oil, one 10 ml roller bottle, a tiny funnel.",
    "Fragrance drops (20 total, about 10% strength):",
]

# Base notes anchor the scent; heart notes carry the floral core;
# top notes provide the bright citrus opening.
PYRAMID = [
    "Base notes: white musk 3, vanilla 2, patchouli 2, vetiver 1.",
    "Heart notes: May rose 3, jasmine 2, lychee 2.",
    "Top notes: Sicilian/sweet orange 3, bergamot FCF (sun-safe) 2.",
]

# --- Method --------------------------------------------------------------
# The twist: citrus goes in last, after an overnight rest, so the
# rose-lychee heart can melt into the musky patchouli base first and
# the orange-bergamot sparkle stays bright instead of fading early.
METHOD = [
    "",
    "Method:",
    "1. Put base and heart drops in the empty bottle; swirl 10 seconds.",
    "2. Top up with jojoba, cap, roll between palms, and rest overnight; "
    "rose-lychee melts into musky patchouli while citrus waits — my twist.",
    "3. Next morning add orange and bergamot, swirl, rest 1 hour; "
    "citrus last keeps its sparkle.",
    "4. Patch-test inside elbow, wait 24 hours. Dab wrists/neck; "
    "avoid broken skin/eyes; stop if irritated. Use within 6 months.",
]


def build_entry():
    """Join every section into the final entry text, newline-terminated."""
    lines = OPENING + PYRAMID + METHOD
    return "\n".join(lines) + "\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()
