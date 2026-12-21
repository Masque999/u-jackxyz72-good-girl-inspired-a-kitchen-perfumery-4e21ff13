import os

# Original kitchen recipe inspired only by the seven public notes.
# Amounts are fragrance oils/absolutes, weighed to 0.1 g.
INGREDIENTS = [
    ("almond", 0.6),
    ("coffee", 0.9),
    ("tuberose", 1.2),
    ("jasmine sambac", 1.0),
    ("tonka bean", 0.8),
    ("cacao", 0.7),
    ("vanilla", 0.8),
]
CARRIER_GRAMS = 24.0


def build_entry():
    lines = [
        "Good Girl, Inspired - Kitchen Perfume (30.0 g)",
        "Fragrance oils/absolutes, only these notes:",
    ]
    for name, grams in INGREDIENTS:
        lines.append(f"- {name}: {grams:.1f} g")
    lines.extend([
        f"- perfumer's alcohol (carrier only): {CARRIER_GRAMS:.1f} g",
        "Concentrate 6.0 g (20%). Tuberose/jasmine sambac form the bright floral heart, coffee/cacao the middle, almond/tonka bean/vanilla the sweet base.",
        "1. On a 0.1 g scale, tare a clean glass bottle between additions. Add vanilla, tonka bean, cacao, then tuberose, jasmine sambac, coffee and almond. Swirl 1 minute.",
        "2. Add alcohol slowly, cap, shake gently 2 minutes until clear. Label date and ingredients.",
        "3. Macerate cool and dark 3-4 weeks: shake 10 seconds daily in week 1, then twice weekly. If cloudy, rest 48 hours and decant clear liquid off sediment.",
        "Safety: flammable; no flames, keep from eyes/children. Patch test: 1 drop inside elbow, wait 24 hours. Do not use if red, itchy or burning, or on broken skin. Start with one spray.",
    ])
    return "\n".join(lines) + "\n"


def validate(text):
    assert 1 <= len(text) <= 1000, len(text)
    assert text.strip()
    for name, grams in INGREDIENTS:
        assert f"{name}: {grams:.1f} g" in text, name
    assert abs(sum(g for _, g in INGREDIENTS) - 6.0) < 1e-9
    assert abs(sum(g for _, g in INGREDIENTS) + CARRIER_GRAMS - 30.0) < 1e-9
    for phrase in ("Macerate", "3-4 weeks", "Patch test", "24 hours"):
        assert phrase in text, phrase


def main():
    text = build_entry()
    validate(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
