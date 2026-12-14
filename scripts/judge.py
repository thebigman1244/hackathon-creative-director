"""Aggregate evidence-based ratings, not predictions. Python 3.11+, no dependencies."""
import json
import math
from pathlib import Path
import sys

DEFAULT = {"Technical innovation": 25, "Demonstrated functionality": 20,
           "Product clarity": 15, "Real-world usefulness": 15,
           "Storytelling": 10, "Visual production": 10, "Memorability": 5}
ROLES = ("technical", "product", "presentation")


def template():
    return {"source": "fallback", "seconds": None,
            "panel": dict.fromkeys(ROLES, ""),
            "criteria": [[key, weight, None, 10, ""] for key, weight in DEFAULT.items()]}


def number(x):
    if type(x) not in (float, int) or not math.isfinite(x) or x < 0:
        raise ValueError("Expected finite nonnegative number")
    return x


def note(x):
    if not isinstance(x, str) or not x.strip():
        raise ValueError("Missing name, source or observation")
    return x.strip()


def evaluate(data):
    source = note(data["source"])
    if not number(data["seconds"]):
        raise ValueError("Missing runtime")
    for role in ROLES:
        note(data["panel"][role])
    weights, fractions, seen = {}, {}, set()
    for title, weight, earned, maximum, reason in data["criteria"]:
        title = note(title)
        note(reason)
        if title.casefold() in seen or not number(maximum) or number(earned) > maximum:
            raise ValueError("Duplicate criterion or invalid scale: " + title)
        seen.add(title.casefold())
        weights[title] = number(weight)
        fractions[title] = earned / maximum
    total = number(sum(weights.values()))
    if not total or (source.casefold() == "fallback" and weights != DEFAULT):
        raise ValueError("Check weights or specify event rubric source")
    gaps = {k: (weights[k]/total)*100*(1-fractions[k]) for k in weights}
    return {"source": source, "internal_score_out_of_100": round(100-sum(gaps.values()), 3),
            "unearned_points": {k: round(gaps[k], 3) for k in sorted(gaps, key=gaps.get, reverse=True)},
            "scope": "Editorial estimate only. Verify eligibility and production checks separately."}


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: judge.py template | panel.json")
    try:
        obj = template() if sys.argv[1]=="template" else evaluate(
            json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig")))
        print(json.dumps(obj, ensure_ascii=False, indent=2))
    except (ValueError, OSError, KeyError, TypeError, OverflowError) as exc:
        sys.exit(f"Invalid judge assessment: {exc}")
