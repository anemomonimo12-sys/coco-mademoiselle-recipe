import os

ENTRY = 'Sunrise Citrus Rose - Coco Mademoiselle-inspired roll-on (10 ml)\n\nYou need: 10 ml jojoba oil, a 10 ml roller bottle, and a small funnel — 20 drops total (~10% strength).\nDrops of fragrance/essential oil:\nBase: white musk 3, vanilla 2, patchouli 2, vetiver 1.\nHeart: May rose 3, jasmine 2, lychee 2.\nTop: Sicilian/sweet orange 3, bergamot FCF (sun-safe) 2.\n\n1. Add base, then heart, to empty bottle; swirl 10 seconds.\n2. Fill with jojoba, cap, roll between palms. Rest overnight. My twist: hold the citrus back while rose-lychee melts into the musky patchouli base.\n3. Next morning add orange and bergamot, swirl, rest 1 hour. Citrus last keeps its sparkle bright.\n4. Patch-test on your inner elbow; wait 24 hours. Dab on wrists/neck, avoiding broken skin and eyes. Use within 6 months.\n'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
