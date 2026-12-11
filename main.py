import os

ENTRY = """Weighed Saffron-Amber (original, from public notes—not the commercial formula). Perfumery supplier; 0.01g scale.
10.00g concentrate, base to top: ambroxan 20% in DPG 2.50 (ambergris); Amberwood F 1.20; ethyl maltol 10% in DPG 1.00 (sugar-cane, kept behind ambroxan); cedarwood Atlas 0.60; fir balsam abs. 50% 0.60; low-atranol oakmoss abs. 10% 0.20; DPG 1.20; Hedione 2.00 (jasmine air); jasmine sambac abs. 10% 0.50; saffron abs. 10% 0.20 (=0.02 neat: lifts, not medicinal).
Stir, warm-water bath till clear, rest 7 days dark. Dilute 2.00g concentrate + 8.00g perfumer's alcohol: 20% concentrate, ~9.6% neat aromatics—EDP. Macerate 3-4 weeks cool/dark; blotter weekly; wear when drydown is unchanged at two checks and saffron softens.
Safety: follow SDS and IFRA fine-fragrance limit in the final bottle; patch-test inner elbow 24-48h, stop if irritated; avoid broken skin/eyes. Flammable: ventilate, gloves, no flame/heat.
2 sprays chest/neck, don't rub. Store upright, cool, dark, dated."""


def main() -> None:
    # Revised: verify the weighed parts still sum to the stated 10.00g
    # concentrate before writing, so a typo can't ship an unbalanced recipe.
    parts = [2.50, 1.20, 1.00, 0.60, 0.60, 0.20, 1.20, 2.00, 0.50, 0.20]
    assert abs(sum(parts) - 10.00) < 1e-9, sum(parts)
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = "/output" if os.access("/", os.W_OK) or os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
