#!/usr/bin/env python3
"""Grade a produced artifact against an eval case's objective expectations.

This checks the *process and structure* goals that don't require taste:
deliverables present, plan written with enough objects, final SVG valid and
accessible, render not blank, named groups present, and planned ids realized.
Aesthetic quality is judged separately by the visual critique step.

Usage:
    python grade_artifact.py --case complex_toy_city --artifact path/to/artifacts/toy-city
    python grade_artifact.py --case complex_toy_city --artifact ... --cases evals/cases.json

Exit code is 0 when every expected check passes, 1 otherwise.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(os.path.dirname(HERE), "scripts")


def run_json(cmd):
    proc = subprocess.run(cmd, capture_output=True, text=True)
    try:
        return json.loads(proc.stdout.strip())
    except json.JSONDecodeError:
        return {"ok": False, "errors": [proc.stdout[:200] or proc.stderr[:200]]}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--case", required=True)
    ap.add_argument("--artifact", required=True)
    ap.add_argument("--cases", default=os.path.join(HERE, "cases.json"))
    args = ap.parse_args()

    with open(args.cases, "r", encoding="utf-8") as fh:
        cases = {c["name"]: c for c in json.load(fh)["cases"]}
    if args.case not in cases:
        print(f"Unknown case: {args.case}. Known: {', '.join(cases)}")
        return 1
    expect = cases[args.case]["expect"]
    art = args.artifact

    checks = []  # (label, passed, detail)

    def check(label, passed, detail=""):
        checks.append((label, bool(passed), detail))

    # required files
    for name in expect.get("required_files", []):
        p = os.path.join(art, name)
        ok = os.path.exists(p) and os.path.getsize(p) >= 16
        check(f"file:{name}", ok, "" if ok else "missing or empty")

    # scene plan object count + ids
    plan_path = os.path.join(art, "scene-plan.json")
    plan_objects = []
    plan = {}
    if os.path.exists(plan_path):
        try:
            with open(plan_path, "r", encoding="utf-8") as fh:
                plan = json.load(fh)
            plan_objects = plan.get("objects", [])
        except json.JSONDecodeError:
            check("plan:json-valid", False, "scene-plan.json is not valid JSON")
    min_obj = expect.get("plan_min_objects")
    if min_obj is not None:
        check(f"plan:>= {min_obj} objects", len(plan_objects) >= min_obj, f"got {len(plan_objects)}")

    min_depth = expect.get("min_depth_layers")
    if min_depth is not None:
        layers = (plan.get("composition", {}) or {}).get("depth_layers", []) or []
        check(f"plan:>= {min_depth} depth layers", len(layers) >= min_depth, f"got {len(layers)}")

    # validate final.svg (with plan cross-check)
    final_svg = os.path.join(art, "final.svg")
    vdata = {}
    if os.path.exists(final_svg):
        vcmd = [sys.executable, os.path.join(SCRIPTS, "validate_svg.py"), final_svg, "--json"]
        if os.path.exists(plan_path):
            vcmd += ["--plan", plan_path]
        vdata = run_json(vcmd)
        if expect.get("validate_ok"):
            check("validate:ok", vdata.get("ok"), "; ".join(vdata.get("errors", [])))
        if expect.get("has_title_desc"):
            stats = vdata.get("stats", {})
            check("a11y:title+desc", stats.get("has_title") and stats.get("has_desc"))
        if expect.get("min_named_groups") is not None:
            ng = vdata.get("stats", {}).get("named_groups", 0)
            check(f"structure:>= {expect['min_named_groups']} named groups", ng >= expect["min_named_groups"], f"got {ng}")
        if expect.get("plan_ids_present"):
            # validate_svg emits a warning when plan ids are missing
            missing = any("without a matching SVG id" in w for w in vdata.get("warnings", []))
            check("plan-ids:present", not missing, "some planned ids missing from SVG")
    else:
        check("validate:ok", False, "final.svg missing")

    # render not blank
    final_png = os.path.join(art, "final.png")
    if expect.get("render_not_blank"):
        if os.path.exists(final_png):
            idata = run_json([sys.executable, os.path.join(SCRIPTS, "inspect_png.py"), final_png, "--json"])
            blank = any("blank" in e for e in idata.get("errors", []))
            check("render:not-blank", not blank, "; ".join(idata.get("errors", [])))
        else:
            check("render:not-blank", False, "final.png missing")

    # ---- premium gates ----
    # load qa.json once for the visual-critique checks
    qa = {}
    qa_path = os.path.join(art, "qa.json")
    if os.path.exists(qa_path):
        try:
            with open(qa_path, "r", encoding="utf-8") as fh:
                qa = json.load(fh)
        except json.JSONDecodeError:
            pass
    vc = qa.get("visual_critique") or {}

    if expect.get("requires_visual_critique"):
        check("visual:critique-present", isinstance(vc, dict) and bool(vc),
              "qa.json has no visual_critique block")
        check("visual:passes", vc.get("passes") is True, "visual_critique.passes is not true")
        check("visual:no-major-issues", not (vc.get("major_issues") or []),
              f"{len(vc.get('major_issues') or [])} major issue(s)")

    vmin = expect.get("visual_score_min")
    if vmin is not None:
        score = vc.get("overall_score")
        try:
            ok = float(score) >= vmin
        except (TypeError, ValueError):
            ok = False
        check(f"visual:overall_score >= {vmin}", ok, f"got {score}")
        scores = vc.get("scores") or {}
        low = {k: v for k, v in scores.items() if isinstance(v, (int, float)) and v < 7.5}
        check("visual:no-category-below-7.5", not low,
              ", ".join(f"{k}={v}" for k, v in sorted(low.items())))

    if expect.get("requires_concept_tournament"):
        sheet = any(os.path.exists(os.path.join(art, p)) for p in
                    ("concepts/contact-sheet.png", "contact-sheet.png"))
        check("process:concept-tournament", sheet, "no concepts/contact-sheet.png")

    if expect.get("requires_thumbnail_review"):
        check("process:review-board", os.path.exists(os.path.join(art, "review-board.png")),
              "no review-board.png (multi-size review)")

    if expect.get("requires_critique_history"):
        ch = os.path.join(art, "critique-history.json")
        ok = os.path.exists(ch) and os.path.getsize(ch) >= 16
        n = 0
        if ok:
            try:
                with open(ch, "r", encoding="utf-8") as fh:
                    n = len(json.load(fh).get("iterations", []))
            except json.JSONDecodeError:
                ok = False
        minit = expect.get("min_iterations", 2)
        check(f"process:critique-history (>= {minit} iterations)", ok and n >= minit,
              f"got {n} iteration(s)" if ok else "missing/invalid")

    if expect.get("requires_richness"):
        rcmd = [sys.executable, os.path.join(SCRIPTS, "check_richness.py"), final_svg, "--json"]
        if os.path.exists(plan_path):
            rcmd += ["--plan", plan_path]
        if os.path.exists(final_png):
            rcmd += ["--png", final_png]
        for key, flag in (("min_groups", "--min-groups"), ("min_depth_layers", "--min-depth-layers"),
                          ("min_uses", "--min-uses"), ("min_small_shapes", "--min-small-shapes")):
            if expect.get(key) is not None:
                rcmd += [flag, str(expect[key])]
        rdata = run_json(rcmd)
        check("richness:ok", rdata.get("richness_ok"), "; ".join(rdata.get("issues", [])[:3]))

    passed = sum(1 for _, ok, _ in checks if ok)
    total = len(checks)
    print(f"\nEval: {args.case}  ({args.artifact})")
    for label, ok, detail in checks:
        mark = "PASS" if ok else "FAIL"
        line = f"  [{mark}] {label}"
        if detail and not ok:
            line += f"  -- {detail}"
        print(line)
    print(f"\nScore: {passed}/{total}")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
