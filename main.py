import os

ENTRY = """SMOKY TOMATO WHITE-BEAN TOAST (serves 1, 12 min)
Beans on toast, upgraded: silky, smoky, properly saucy.
Need: 1x400g can cannellini beans (240g drained, keep liquid); 200g canned chopped tomatoes; 1 tbsp olive oil; 2 sliced garlic cloves; 1 tsp smoked paprika; 1/4 tsp chilli flakes; 1/2 tsp salt; 1 tsp sugar; 1 tsp vinegar/lemon; 2 thick bread slices; 20g grated hard cheese; optional 1 egg.
1. Medium heat: warm oil 30 sec; fry garlic 60-90 sec to pale gold, never brown.
2. Stir paprika + chilli 10 sec, add tomatoes, salt, sugar. Simmer 5 min until a spoon leaves a trail.
3. Add beans + 2 tbsp bean liquid; simmer 3-4 min. Mash 1/3 of beans in pan; stir in vinegar.
4. Meanwhile toast bread hard, 2-3 min. Optional: fry egg 2-3 min, white set, yolk runny.
5. Pile beans on toast, add cheese and egg. Eat at once.
Pro tip: mashed beans + starchy liquid make a creamy sauce, no cream needed, that grips toast instead of sliding off."""


def main() -> None:
    assert 600 <= len(ENTRY) <= 950, len(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
