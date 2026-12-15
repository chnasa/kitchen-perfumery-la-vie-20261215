"""Kitchen Perfumery entry: one inspired-by recipe, written deterministically."""

from pathlib import Path

# Every ingredient in grams. Concentrate 6.0 g + alcohol 24.0 g = 30.0 g.
INGREDIENTS = [
    ("blackcurrant", 0.6),
    ("pear", 0.9),
    ("iris", 0.7),
    ("jasmine", 0.8),
    ("orange blossom", 0.7),
    ("praline", 1.0),
    ("vanilla", 0.7),
    ("patchouli", 0.3),
    ("tonka bean", 0.3),
    ("perfumer's alcohol", 24.0),
]

ENTRY = """Blackcurrant-Pear over Praline Iris: inspired-by La Vie Est Belle, 30.0 g
Original, from public notes only, not the proprietary formula. Cosmetic-grade fragrance oils; 0.1 g scale.
Top: blackcurrant 0.6 g, pear 0.9 g. Heart: iris 0.7 g, jasmine 0.8 g, orange blossom 0.7 g. Base: praline 1.0 g, vanilla 0.7 g, patchouli 0.3 g, tonka bean 0.3 g. Perfumer's alcohol 24.0 g. Total 30.0 g.
1) Tare a beaker; weigh in base, then heart, then top, swirling 30 seconds. 2) Away from flames, in ventilated air, add alcohol slowly; swirl until clear. 3) Funnel into an amber spray bottle, cap, shake 10 seconds. 4) Macerate 14 days in the dark, shake daily 7 days, then leave alone; if cloudy, rest 2 more days.
Patch test: spray the inner elbow once, wait 24 hours, skip it if skin itches or reddens."""


TOP = ["blackcurrant", "pear"]
HEART = ["iris", "jasmine", "orange blossom"]
BASE = ["praline", "vanilla", "patchouli", "tonka bean"]


def validate() -> float:
    names = [name for name, _ in INGREDIENTS]
    assert len(names) == len(set(names)) == 10, names
    # Note groups keep the public-notes order: top, heart, base, alcohol.
    assert names == TOP + HEART + BASE + ["perfumer's alcohol"], names
    total = round(sum(grams for _, grams in INGREDIENTS), 1)
    assert total == 30.0, total
    concentrate = round(sum(g for _, g in INGREDIENTS[:-1]), 1)
    assert concentrate == 6.0, concentrate
    assert INGREDIENTS[-1][1] == 24.0, INGREDIENTS[-1]
    for name, grams in INGREDIENTS:
        # Weighable on a 0.1 g kitchen scale, nothing below 0.3 g.
        assert grams >= 0.3, (name, grams)
        assert abs(grams * 10 - round(grams * 10)) < 1e-9, (name, grams)
        assert f"{name} {grams:.1f} g" in ENTRY.lower(), name
    lowered = ENTRY.lower()
    for label in ("top:", "heart:", "base:"):
        assert label in lowered, label
    assert lowered.index("top:") < lowered.index("heart:") < lowered.index("base:")
    assert "macerate 14 days" in lowered
    # Mixing order in the steps mirrors the recipe: base, heart, top.
    step = lowered[lowered.index("1)"):]
    assert step.index("base") < step.index("heart") < step.index("top"), step
    # Alcohol safety stays in the entry, before the patch test.
    for phrase in ("away from flames", "ventilated air", "amber spray bottle"):
        assert phrase in lowered, phrase
        assert lowered.index(phrase) < lowered.index("patch test"), phrase
    # Patch test closes the entry: last line, nothing after it.
    last_line = ENTRY.strip().splitlines()[-1].lower()
    assert last_line.startswith("patch test:"), last_line
    assert lowered.count("patch test") == 1
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    return total


def main() -> None:
    total = validate()
    try:
        out = Path("/output")
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output")
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {out / 'entry.txt'} ({len(ENTRY)} chars, {total:.1f} g total)")


if __name__ == "__main__":
    main()
