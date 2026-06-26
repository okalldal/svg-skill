#!/usr/bin/env python3
"""One-shot QA: validate -> render -> inspect, consolidated into qa.json.

A convenience wrapper so the skill can run a single command per repair pass
instead of three. Writes <artifact>/qa.json and prints a compact summary.

Usage:
    python qa.py artifacts/<slug>/draft.svg \
        --plan artifacts/<slug>/scene-plan.json \
        --png  artifacts/<slug>/preview.png \
        --out  artifacts/<slug>/qa.json \
        --width 1600

Exit code is 0 only when validation and inspection both pass (no errors).
Warnings do not fail; they are listed for the repair loop to consider.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def run_json(cmd):
    """Run a subprocess and parse the leading JSON object from stdout."""
    proc = subprocess.run(cmd, capture_output=True, text=True)
    out = proc.stdout.strip()
    try:
        # scripts print a single JSON object (sometimes followed by stderr text)
        data = json.loads(out)
    except json.JSONDecodeError:
        data = {"ok": False, "errors": [f"Could not parse output: {out[:200] or proc.stderr[:200]}"]}
    return proc.returncode, data


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("svg")
    ap.add_argument("--plan")
    ap.add_argument("--png", required=True, help="Where to write the rendered preview.")
    ap.add_argument("--out", required=True, help="Where to write qa.json.")
    ap.add_argument("--width", type=int, default=1600)
    ap.add_argument("--max-elements", type=int, default=4000)
    ap.add_argument("--richness", action="store_true",
                    help="Also run check_richness.py and fold its findings in as warnings.")
    args = ap.parse_args()

    report = {"svg": args.svg, "steps": {}}

    # 1) validate
    vcmd = [sys.executable, os.path.join(HERE, "validate_svg.py"), args.svg, "--json",
            "--max-elements", str(args.max_elements)]
    if args.plan:
        vcmd += ["--plan", args.plan]
    _, vdata = run_json(vcmd)
    report["steps"]["validate"] = vdata

    # 2) render (only attempt if validation didn't hard-fail on parse)
    rcmd = ["node", os.path.join(HERE, "render_svg.mjs"), args.svg, args.png, "--width", str(args.width)]
    _, rdata = run_json(rcmd)
    report["steps"]["render"] = rdata

    # 3) inspect (only if a PNG was produced)
    if rdata.get("ok") and os.path.exists(args.png):
        icmd = [sys.executable, os.path.join(HERE, "inspect_png.py"), args.png, "--json"]
        _, idata = run_json(icmd)
    else:
        idata = {"ok": False, "errors": ["Skipped inspection: render did not produce a PNG."], "warnings": []}
    report["steps"]["inspect"] = idata

    # 4) richness (opt-in): structural "rich hero vs flat icon" sanity check.
    rich_data = None
    if args.richness and rdata.get("ok") and os.path.exists(args.png):
        rcmd2 = [sys.executable, os.path.join(HERE, "check_richness.py"), args.svg,
                 "--png", args.png, "--json"]
        if args.plan:
            rcmd2 += ["--plan", args.plan]
        _, rich_data = run_json(rcmd2)
        report["steps"]["richness"] = rich_data

    # ---- consolidate ----
    all_errors = (
        [f"[validate] {e}" for e in vdata.get("errors", [])]
        + ([f"[render] {rdata.get('error')}"] if not rdata.get("ok") else [])
        + [f"[inspect] {e}" for e in idata.get("errors", [])]
    )
    all_warnings = (
        [f"[validate] {w}" for w in vdata.get("warnings", [])]
        + [f"[inspect] {w}" for w in idata.get("warnings", [])]
        + ([f"[richness] {i}" for i in rich_data.get("issues", [])] if rich_data else [])
    )

    report["ok"] = len(all_errors) == 0
    report["errors"] = all_errors
    report["warnings"] = all_warnings

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=2)

    print(json.dumps({"ok": report["ok"], "errors": all_errors, "warnings": all_warnings}, indent=2))
    status = "PASS" if report["ok"] else "FAIL"
    print(f"\n[qa] {status}: {len(all_errors)} error(s), {len(all_warnings)} warning(s). Wrote {args.out}",
          file=sys.stderr)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
