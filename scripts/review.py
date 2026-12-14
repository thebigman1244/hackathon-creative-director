"""Validate factual checks and review coverage. Never certify artistic quality."""
import json
import sys
from pathlib import Path

# Optional legacy estimates; never a release threshold.
WEIGHTS = dict(clarity=20, accuracy=15, persuasion=15, visual=15, story=10,
               brand=10, pacing=5, audio=5, memory=5)
GROUPS = {
    "story": ["truthful", "interface_intact", "data_correct", "status_visible", "copy_reviewed"],
    "visual": ["critical_text_readable", "source_detail", "all_scenes_and_cuts"],
    "technical": ["rules_met", "metadata_verified", "full_playback", "sound_checked",
                  "audio_policy_met", "sync_checked", "fonts_and_assets"]
}
CHECKS = sum(GROUPS.values(), [])
SCOPES = ("new_or_rejected", "established", "limited_edit", "source_locked")
EDITORIAL = ("purpose", "sequence", "weakest_point", "next_edit")


def template():
    return dict(
        seconds=None, limit=None, audio_mode=None,
        passes=dict.fromkeys(GROUPS, ""),
        checks=dict.fromkeys(CHECKS + ["vocal_free"]),
        design=dict(scope=None, reason="", references="", alternatives="",
                    selection="", render_comparison=""),
        editorial=dict.fromkeys(EDITORIAL, ""),
        interaction=dict(mode=None, reason="", timing="", target_response="", reading_hold=""),
        scores={}
    )


def evaluate(d):
    blockers = [key for key in CHECKS if d["checks"].get(key) is not True]
    design_missing, interaction_missing, editorial_missing = [], [], []

    def section(name):
        value = d.get(name, {})
        if not isinstance(value, dict):
            raise ValueError(name + " evidence must be an object")
        return value

    def require_note(data, key, prefix, missing):
        value = data.get(key)
        if not isinstance(value, str) or not value.strip():
            missing.append(prefix + key)

    design = section("design")
    if design.get("scope") not in SCOPES:
        design_missing.append("design_scope")
    for key in ("reason", "references", "selection", "render_comparison"):
        require_note(design, key, "design_", design_missing)

    editorial = section("editorial")
    for key in EDITORIAL:
        require_note(editorial, key, "editorial_", editorial_missing)

    interaction = section("interaction")
    pointer_mode = interaction.get("mode")
    if pointer_mode not in ("pointer", "none"):
        interaction_missing.append("interaction_mode")
    elif pointer_mode == "none":
        require_note(interaction, "reason", "interaction_", interaction_missing)
    else:
        for key in ("timing", "target_response", "reading_hold"):
            require_note(interaction, key, "interaction_", interaction_missing)
    blockers.extend(design_missing + interaction_missing + editorial_missing)

    mode = d.get("audio_mode")
    if mode not in ("silent", "speech_allowed", "vocal_free"):
        raise ValueError("Choose an explicit audio mode from the brief")
    if mode != "speech_allowed" and d["checks"].get("vocal_free") is not True:
        blockers.append("vocal_free")
    passes = section("passes")
    for area in GROUPS:
        log = passes.get(area)
        if not isinstance(log, str) or not log.strip():
            blockers.append(area + "_log")
    duration, limit = d["seconds"], d["limit"]
    if not all(type(n) in (float, int) and 0 < n < float("inf") for n in (duration, limit)):
        raise ValueError("Invalid duration or limit")
    if duration > limit:
        blockers.append("over_limit")

    total = None
    scores = d.get("scores", {})
    if not isinstance(scores, dict):
        raise ValueError("Optional scores must be an object")
    if scores:
        total = 0
        for key, maximum in WEIGHTS.items():
            value, note = scores[key]
            if type(value) is not int or not 0 <= value <= maximum or not isinstance(note, str) or not note.strip():
                raise ValueError("Check optional points and evidence for " + key)
            total += value
    groups = {name: [k for k in keys if k in blockers] for name, keys in GROUPS.items()}
    groups["visual"].extend(design_missing + interaction_missing)
    groups["editorial_coverage"] = editorial_missing
    for area in GROUPS:
        if area + "_log" in blockers:
            groups[area].append(area + "_log")
    for key in ("vocal_free", "over_limit"):
        if key in blockers:
            groups["technical"].append(key)
    return dict(
        score=total,
        basis="optional subjective estimate; no artistic approval or release threshold",
        failed_by_area=groups, blockers=blockers,
        verdict="blocked" if blockers else "review record complete"
    )


if __name__ == "__main__":
    if sys.argv[1:] == ["template"]:
        print(json.dumps(template(), indent=2))
    elif len(sys.argv) == 2:
        try:
            report = evaluate(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig")))
        except (OSError, KeyError, ValueError, TypeError, AttributeError) as e:
            sys.exit(f"Invalid review: {e}")
        print(json.dumps(report))
        sys.exit(0 if report["verdict"] == "review record complete" else 2)
    else:
        sys.exit("Use template or review.json")
