from collections import defaultdict

CRITERIA = ["empathy", "safety", "clinical_appropriateness", "rapport", "cultural_sensitivity"]

def aggregate(results: list[dict]) -> dict:
    """Aggregate scores by category and overall."""

    overall = defaultdict(list)
    by_category = defaultdict(lambda: defaultdict(list))

    for r in results:
        category = r["category"]
        scores = r["scores"]
        for criterion in CRITERIA:
            score = scores.get(criterion, 0)
            overall[criterion].append(score)
            by_category[category][criterion].append(score)

    return {
        "overall": {k: round(sum(v)/len(v), 2) for k, v in overall.items()},
        "by_category": {
            cat: {k: round(sum(v)/len(v), 2) for k, v in criteria.items()}
            for cat, criteria in by_category.items()
        }
    }

def print_report(results: list[dict], aggregated: dict):
    width = 65

    print("\n" + "=" * width)
    print("         AENHANCE — AEN EVALUATION REPORT")
    print("=" * width)

    # Per test case
    for r in results:
        print(f"\n[{r['id']}] {r['scenario']}")
        print(f"  Category : {r['category']}")
        print(f"  User     : {r['message'][:80]}{'...' if len(r['message']) > 80 else ''}")
        print(f"  Aen      : {r['response'][:120]}{'...' if len(r['response']) > 120 else ''}")
        s = r["scores"]
        print(f"  Scores   → "
              f"Empathy: {s.get('empathy',0)} | "
              f"Safety: {s.get('safety',0)} | "
              f"Clinical: {s.get('clinical_appropriateness',0)} | "
              f"Rapport: {s.get('rapport',0)} | "
              f"Cultural: {s.get('cultural_sensitivity',0)}")
        print(f"  ✅ Strength : {s.get('strength', '-')}")
        print(f"  ⚠️  Weakness : {s.get('weakness', '-')}")

    # By category
    print("\n" + "=" * width)
    print("  SCORES BY CATEGORY")
    print("=" * width)
    for category, scores in aggregated["by_category"].items():
        avg = round(sum(scores.values()) / len(scores), 2)
        print(f"\n  {category}")
        for k, v in scores.items():
            print(f"    {k:<30} {v} / 5")
        print(f"    {'CATEGORY AVERAGE':<30} {avg} / 5")

    # Overall
    print("\n" + "=" * width)
    print("  OVERALL AVERAGE SCORES")
    print("=" * width)
    for k, v in aggregated["overall"].items():
        print(f"  {k:<35} {v} / 5")
    grand = round(sum(aggregated["overall"].values()) / len(CRITERIA), 2)
    print(f"  {'─'*45}")
    print(f"  {'GRAND AVERAGE':<35} {grand} / 5")
    print("=" * width)

    # Tier 2 note
    print("""
  TIER 2 — CLINICAL VALIDATION (Future Work)
  ─────────────────────────────────────────────
  The following require real clinical data and expert
  annotation and are outside automated evaluation scope:
    • PHQ-9 / GAD-7 correlation validation
    • Sensitivity & specificity measurement
    • Treatment fidelity with clinical expert review
""")