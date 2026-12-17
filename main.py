#!/usr/bin/env python3
"""Write a beginner-friendly, original DIY perfume recipe to entry.txt.

The recipe is inspired by the publicly described note families of Libre
(lavender, citrus, white flowers, musk, vanilla and woods). It is an
original kitchen-perfumery formula, not the proprietary product formula.
All amounts are by weight in grams for one small 30 g bottle.
"""

import os
from pathlib import Path

# (ingredient, grams, note family, role in the blend)
INGREDIENTS = [
    ("Perfumer's alcohol (96% ethanol)", 24.75, "carrier", "dilutes and lifts the scent"),
    ("Lavender essential oil", 1.20, "top/heart", "the clean, aromatic signature"),
    ("Orange blossom / neroli oil", 0.75, "heart", "bright white-floral glow"),
    ("Mandarin essential oil (FCF if available)", 0.60, "top", "sparkling citrus opening"),
    ("Jasmine absolute, 10% dilution in DPG", 0.60, "heart", "soft, creamy floral depth"),
    ("Vanilla extract or vanillin solution, 10% in DPG", 0.45, "base", "warm sweetness"),
    ("Cedarwood essential oil", 0.45, "base", "dry woody structure"),
    ("Musk fragrance oil (skin-safe, IFRA-compliant)", 0.45, "base", "clean, soft staying power"),
    ("Petitgrain essential oil", 0.30, "top", "green, leafy citrus edge"),
    ("Ambroxan / ambergris accord, 10% dilution in DPG", 0.30, "base", "warm, radiant amber effect"),
    ("Blackcurrant bud absolute, 10% dilution in DPG", 0.15, "top", "tart, green-fruity accent"),
]

TOTAL_G = sum(grams for _, grams, _, _ in INGREDIENTS)
FRAGRANCE_G = TOTAL_G - INGREDIENTS[0][1]

# Sanity checks: a realistic small bottle, a sensible fragrance load,
# and every key inspired-by note present.
assert abs(TOTAL_G - 30.00) < 0.001, TOTAL_G
assert 0.10 <= FRAGRANCE_G / TOTAL_G <= 0.20, FRAGRANCE_G / TOTAL_G
recipe_text_lower = " ".join(name.lower() for name, _, _, _ in INGREDIENTS)
for key_note in (
    "lavender", "mandarin", "blackcurrant", "petitgrain",
    "orange blossom", "jasmine", "musk", "vanilla", "cedar", "ambergris",
):
    assert key_note in recipe_text_lower, key_note


def build_recipe() -> str:
    lines = [
        "Lavender After Light — a DIY inspired-by Libre perfume",
        "=" * 55,
        "",
        "An original, beginner-friendly recipe inspired by Libre's note",
        "families: lavender and citrus over orange blossom and jasmine,",
        "settling into musk, vanilla, cedar and a warm ambergris effect.",
        "It is not the proprietary Libre formula and is not affiliated",
        "with the brand — think of it as a kitchen-perfumery homage.",
        "",
        f"Makes: 1 small bottle, {TOTAL_G:.2f} g total "
        f"(about {FRAGRANCE_G / TOTAL_G:.0%} fragrance, eau de parfum strength)",
        "You need: a 0.01 g kitchen/jewellery scale, a clean glass beaker",
        "or jam jar, a spoon or glass rod, a small funnel, coffee filter",
        "paper, and a dark glass spray bottle (30 ml). Weigh everything —",
        "drops vary too much for a recipe this small.",
        "",
        "INGREDIENTS (all in grams)",
        "-" * 55,
    ]
    for name, grams, family, role in INGREDIENTS:
        pct = grams / TOTAL_G * 100
        lines.append(f"{grams:5.2f} g  ({pct:4.1f}%)  {name}")
        lines.append(f"               {family} — {role}")
    lines += [
        f"{TOTAL_G:5.2f} g  (100.0%)  TOTAL",
        "",
        "Note: lavender does double duty here, as it does in the",
        "inspiration — fresh and aromatic on top, floral in the heart.",
        "The diluted absolutes (jasmine, blackcurrant, ambergris accord)",
        "are weighed as the 10% dilution you buy, so the grams above are",
        "exactly what goes on the scale.",
        "",
        "METHOD",
        "-" * 55,
        "1. Put the beaker on the scale and tare it to zero. Add the base",
        "   notes first — musk, vanilla, cedarwood and ambergris accord —",
        "   taring between each addition. Thick materials go in first so",
        "   nothing precious is left clinging to a spoon.",
        "2. Add the heart: orange blossom, jasmine dilution, and half the",
        "   lavender (0.60 g). Swirl gently for 30 seconds.",
        "3. Add the top: the remaining lavender (0.60 g), mandarin,",
        "   petitgrain and blackcurrant dilution. Swirl again. It will",
        "   smell sharp and unfinished — that is normal at this stage.",
        "4. Pour in the perfumer's alcohol slowly, swirling as you go,",
        "   until the scale reads 30.00 g. Stir for a full minute.",
        "5. Cover tightly and label with the date. Macerate in a cool,",
        "   dark cupboard for 2-4 weeks: shake gently once a day for the",
        "   first week, then leave it alone. The citrus softens, the",
        "   lavender rounds out, and the vanilla-musk base knits together.",
        "6. If it looks cloudy or has sediment, chill it overnight and",
        "   filter through coffee filter paper into the spray bottle.",
        "   Otherwise funnel it straight in. Rest 2 more days, then wear.",
        "",
        "PATCH TEST & SAFETY",
        "-" * 55,
        "Patch-test first: spray once on the inner elbow, wait 24 hours,",
        "and do not use it if you get redness, itching or burning. Keep",
        "away from eyes, broken skin and flames (it is mostly alcohol),",
        "do not ingest, and check each supplier's IFRA/allergen guidance",
        "for your exact materials before wearing it regularly.",
        "",
        "WEARING NOTES",
        "-" * 55,
        "Expect a bright lavender-citrus opening, a white-floral heart,",
        "and a clean musky-vanilla dry-down with a dry cedar edge. Two",
        "sprays is plenty; if it feels too strong, next batch swap 1.00 g",
        "of the fragrance oils for 1.00 g more alcohol, and if the top",
        "fades too fast, add 0.15 g mandarin and take 0.15 g off the musk.",
        "Store the finished bottle away from sunlight and heat, and use",
        "it within about a year while the citrus is still lively. To make",
        "a double batch, simply double every gram amount to 60.00 g.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    recipe = build_recipe()
    # Final guard: the written entry must carry the full note story.
    for word in ("lavender", "orange blossom", "jasmine", "musk",
                 "vanilla", "cedar", "patch-test", "macerate"):
        assert word in recipe.lower(), word
    (output_dir / "entry.txt").write_text(recipe, encoding="utf-8")
    print(f"Wrote {output_dir / 'entry.txt'} ({len(recipe)} chars, {TOTAL_G:.2f} g recipe)")


if __name__ == "__main__":
    main()
