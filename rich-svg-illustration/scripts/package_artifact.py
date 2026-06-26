#!/usr/bin/env python3
"""Verify an artifact folder is complete and emit a manifest.

Run this as the final step. It checks that every required deliverable exists and
is non-trivial, AND that an explicit visual critique signed off on the image,
then writes manifest.json summarizing the artifact. A missing/empty required
file -- or a missing/failing visual critique -- makes this exit non-zero so the
skill knows it is not done.

The point of this gate: a passing mechanical harness means "the file is
technically drawable." It must NOT be mistaken for "the image is good." Packaging
therefore fails unless qa.json carries a passing `visual_critique` block (see
templates/visual-critique.schema.json). Use --no-require-visual only for rough
intermediate previews, never for a deliverable.

Usage:
    python package_artifact.py artifacts/<slug> [--json]
                               [--min-visual-score 8.5] [--no-require-visual]
"""
from __future__ import annotations

import argparse
import json
import os
import sys

REQUIRED = [
    "brief.md",
    "scene-plan.json",
    "final.svg",
    "final.png",
    "qa.json",
    "notes.md",
]
OPTIONAL = [
    "draft.svg",
    "preview.png",
    "contact-sheet.png",
    "review-board.png",
    "critique-history.json",
]

# A passing visual critique must clear all of these.
PASS_MIN_OVERALL = 8.5
PASS_MIN_CATEGORY = 7.5


def info_for(path):
    try:
        size = os.path.getsize(path)
        return {"exists": True, "bytes": size}
    except OSError:
        return {"exists": False, "bytes": 0}


def grade_visual_critique(vc, min_overall):
    """Return (passes, score, problems[]) for a visual_critique block.

    This is deliberately strict: it re-derives the pass verdict from the numbers
    rather than trusting a self-reported `passes: true`, so an over-optimistic
    critique cannot wave a weak image through.
    """
    problems = []
    if not isinstance(vc, dict):
        return False, None, ["qa.json has no `visual_critique` block (required). "
                             "A valid render is not enough -- look at the image and score it."]

    overall = vc.get("overall_score")
    try:
        overall = float(overall)
    except (TypeError, ValueError):
        overall = None
        problems.append("visual_critique.overall_score is missing or non-numeric.")

    if vc.get("passes") is not True:
        problems.append("visual_critique.passes is not true.")

    if overall is not None and overall < min_overall:
        problems.append(f"visual_critique.overall_score {overall} is below the {min_overall} bar.")

    scores = vc.get("scores")
    if not isinstance(scores, dict) or not scores:
        problems.append("visual_critique.scores is missing; per-category scoring is required.")
    else:
        low = {k: v for k, v in scores.items()
               if isinstance(v, (int, float)) and v < PASS_MIN_CATEGORY}
        if low:
            problems.append(
                "category score(s) below "
                f"{PASS_MIN_CATEGORY}: "
                + ", ".join(f"{k}={v}" for k, v in sorted(low.items()))
                + " -- recompose/repair rather than ship."
            )

    major = vc.get("major_issues") or []
    if major:
        problems.append(f"{len(major)} unresolved major_issue(s) in visual_critique.")

    decision = vc.get("decision")
    if decision not in (None, "E"):
        problems.append(
            f"visual_critique.decision is '{decision}' (not 'E'/ship) -- the critique "
            "itself says more work is needed."
        )

    passes = not problems
    return passes, overall, problems


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--min-visual-score", type=float, default=PASS_MIN_OVERALL,
                    help="Minimum visual_critique.overall_score to package (default 8.5).")
    ap.add_argument("--no-require-visual", action="store_true",
                    help="Skip the visual-critique gate (rough previews only, never a deliverable).")
    args = ap.parse_args()

    errors = []
    files = {}

    if not os.path.isdir(args.folder):
        print(json.dumps({"ok": False, "errors": [f"Not a directory: {args.folder}"]}, indent=2))
        return 1

    for name in REQUIRED:
        path = os.path.join(args.folder, name)
        meta = info_for(path)
        files[name] = meta
        if not meta["exists"]:
            errors.append(f"Missing required file: {name}")
        elif meta["bytes"] < 16:
            errors.append(f"Required file looks empty: {name} ({meta['bytes']} bytes)")

    for name in OPTIONAL:
        path = os.path.join(args.folder, name)
        meta = info_for(path)
        if meta["exists"]:
            files[name] = meta

    # ---- visual critique gate (the reason this skill exists) ----
    qa_summary = None
    visual = None
    qa_path = os.path.join(args.folder, "qa.json")
    qa = None
    if os.path.exists(qa_path):
        try:
            with open(qa_path, "r", encoding="utf-8") as fh:
                qa = json.load(fh)
        except (OSError, json.JSONDecodeError):
            errors.append("qa.json exists but is not valid JSON.")

    if qa is not None:
        # the mechanical harness verdict ("ok") and the vision verdict are distinct
        harness_ok = qa.get("ok")
        vc = qa.get("visual_critique")
        if not args.no_require_visual:
            vpass, vscore, vproblems = grade_visual_critique(vc, args.min_visual_score)
            for p in vproblems:
                errors.append(f"visual_critique: {p}")
        else:
            vpass, vscore = None, (vc or {}).get("overall_score") if isinstance(vc, dict) else None

        if harness_ok is False:
            errors.append("qa.json reports unresolved mechanical errors (ok=false). "
                          "Clear validation/render/inspection errors before packaging.")

        visual = {
            "passes": vpass,
            "overall_score": vscore,
            "decision": (vc or {}).get("decision") if isinstance(vc, dict) else None,
        }
        qa_summary = {
            "harness_ok": harness_ok,
            "visual_passes": vpass,
            "visual_overall_score": vscore,
            "open_issues": len((vc or {}).get("major_issues", []) or []) if isinstance(vc, dict) else None,
        }
    elif not args.no_require_visual:
        errors.append("qa.json is missing -- cannot confirm the visual critique gate.")

    manifest = {
        "ok": len(errors) == 0,
        "folder": args.folder,
        "errors": errors,
        "files": files,
        "qa": qa_summary,
        "visual": visual,
    }

    manifest_path = os.path.join(args.folder, "manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2)

    print(json.dumps(manifest, indent=2))
    if not args.json:
        status = "COMPLETE" if manifest["ok"] else "INCOMPLETE"
        print(f"\n[package] {status}: wrote {manifest_path}", file=sys.stderr)
        if not manifest["ok"]:
            print("[package] Packaging fails until every deliverable exists AND the visual "
                  "critique passes. A drawable SVG is not a finished image.", file=sys.stderr)
    return 0 if manifest["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
