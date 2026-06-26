#!/usr/bin/env python3
"""Richness & composition sanity checker.

This is NOT an aesthetic judge and NOT a beauty meter. It flags the single most
common failure of an "illustration" agent: shipping a clean, flat, sparse icon
when the brief asked for a dense, layered hero image. It measures structural
richness (object/group counts, reuse of a symbol library, depth layering, shape
hierarchy, planned-object realization) plus a couple of value/contrast signals
from the rendered PNG, and reports `richness_ok` with concrete issues.

It deliberately does NOT enforce a raw minimum element count as the headline
metric -- that rewards clutter. It looks for the *shape* of a rich illustration:
a few large anchors, many small details, a reused asset library, several depth
layers, and most of the planned objects actually realized.

Usage:
    python check_richness.py final.svg [--plan scene-plan.json] [--png final.png]
        [--min-groups 20] [--min-depth-layers 4] [--min-uses 6]
        [--min-small-shapes 12] [--min-value-range 90] [--json]

Exit code is 0 when richness_ok, 1 otherwise. Tune thresholds per brief: a
deliberately minimal style should relax them; a premium hero should raise them.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import xml.etree.ElementTree as ET
from collections import Counter

LAYERLIKE = {
    "background", "bg", "sky", "backdrop", "midground", "middle", "foreground",
    "fg", "overlay", "atmosphere", "distant", "far", "near", "water", "ground",
}


def localname(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def fnum(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def viewbox_area(root):
    vb = root.get("viewBox")
    if not vb:
        w, h = fnum(root.get("width")), fnum(root.get("height"))
        return (w * h) if (w and h) else None
    parts = vb.split()
    if len(parts) != 4:
        return None
    _, _, w, h = (fnum(p) for p in parts)
    return (w * h) if (w and h) else None


def shape_area(el):
    """Approximate area for primitives we can measure; None for paths/text/etc."""
    n = localname(el.tag)
    if n == "rect":
        w, h = fnum(el.get("width")), fnum(el.get("height"))
        return (w * h) if (w and h) else None
    if n == "circle":
        r = fnum(el.get("r"))
        return (math.pi * r * r) if r else None
    if n in ("ellipse",):
        rx, ry = fnum(el.get("rx")), fnum(el.get("ry"))
        return (math.pi * rx * ry) if (rx and ry) else None
    return None


def analyze_svg(root):
    counts = Counter()
    named_groups = set()
    ids = set()
    areas = []  # (area_fraction) for measurable primitives
    canvas_area = viewbox_area(root) or 0

    for el in root.iter():
        n = localname(el.tag)
        counts[n] += 1
        counts["_elements"] += 1
        if el.get("id"):
            ids.add(el.get("id"))
            if n == "g":
                named_groups.add(el.get("id"))
        a = shape_area(el)
        if a is not None and canvas_area:
            areas.append(a / canvas_area)

    # depth layers: top-ish groups whose id reads like a layer
    layer_groups = {g for g in named_groups if any(tok in g.lower() for tok in LAYERLIKE)}

    large = [f for f in areas if f >= 0.08]
    medium = [f for f in areas if 0.005 <= f < 0.08]
    small = [f for f in areas if f < 0.005]

    return {
        "elements": counts["_elements"],
        "unique_ids": len(ids),
        "named_groups": len(named_groups),
        "layer_like_groups": len(layer_groups),
        "symbols": counts.get("symbol", 0),
        "uses": counts.get("use", 0),
        "patterns": counts.get("pattern", 0),
        "gradients": counts.get("linearGradient", 0) + counts.get("radialGradient", 0),
        "masks": counts.get("mask", 0),
        "clip_paths": counts.get("clipPath", 0),
        "filters": counts.get("filter", 0),
        "measurable_shapes": len(areas),
        "large_shapes": len(large),
        "medium_shapes": len(medium),
        "small_shapes": len(small),
        "ids": ids,
    }


def png_value_metrics(png):
    """Grayscale value range + thumbnail contrast, reusing a coarse sample."""
    try:
        from PIL import Image
    except ImportError:
        return None, ["Pillow not installed; skipped PNG value checks (pip install -r requirements.txt)."]
    try:
        img = Image.open(png).convert("RGBA")
    except Exception as exc:  # noqa: BLE001
        return None, [f"Could not open PNG ({exc}); skipped value checks."]

    w, h = img.size
    scale = 256 / max(w, h) if max(w, h) > 256 else 1
    small = img.resize((max(1, int(w * scale)), max(1, int(h * scale)))) if scale != 1 else img
    px = small.load()
    sw, sh = small.size
    lmin, lmax = 255.0, 0.0
    for y in range(sh):
        for x in range(sw):
            r, g, b, a = px[x, y]
            if a <= 8:
                continue
            lum = 0.2126 * r + 0.7152 * g + 0.0722 * b
            lmin = min(lmin, lum)
            lmax = max(lmax, lum)
    value_range = (lmax - lmin) if lmax >= lmin else 0.0

    # detail concentration: edge density in the centre vs the whole frame.
    def edge_density(x0, y0, x1, y1):
        diffs = total = 0
        for y in range(y0, y1 - 1):
            for x in range(x0, x1 - 1):
                p = px[x, y]
                q = px[x + 1, y]
                r = px[x, y + 1]
                d = abs(p[0] - q[0]) + abs(p[1] - q[1]) + abs(p[2] - q[2])
                e = abs(p[0] - r[0]) + abs(p[1] - r[1]) + abs(p[2] - r[2])
                if d > 48 or e > 48:
                    diffs += 1
                total += 1
        return diffs / total if total else 0.0

    cx0, cy0, cx1, cy1 = int(sw * 0.3), int(sh * 0.3), int(sw * 0.7), int(sh * 0.7)
    centre_edges = edge_density(cx0, cy0, cx1, cy1)
    overall_edges = edge_density(0, 0, sw, sh)

    return {
        "value_range": round(value_range, 1),
        "centre_edge_density": round(centre_edges, 4),
        "overall_edge_density": round(overall_edges, 4),
        "detail_concentration": round((centre_edges / overall_edges), 2) if overall_edges else None,
    }, []


def main() -> int:
    ap = argparse.ArgumentParser(description="Richness & composition sanity checker.")
    ap.add_argument("svg")
    ap.add_argument("--plan")
    ap.add_argument("--png")
    ap.add_argument("--min-groups", type=int, default=20)
    ap.add_argument("--min-depth-layers", type=int, default=4)
    ap.add_argument("--min-uses", type=int, default=6,
                    help="Min <use> instances (a reused asset library, not copy-paste).")
    ap.add_argument("--min-small-shapes", type=int, default=12,
                    help="Min small measurable shapes (fine local detail).")
    ap.add_argument("--min-planned-realized", type=float, default=0.9)
    ap.add_argument("--min-value-range", type=float, default=90.0)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    issues: list[str] = []
    notes: list[str] = []

    try:
        with open(args.svg, "r", encoding="utf-8") as fh:
            root = ET.fromstring(fh.read())
    except (OSError, ET.ParseError) as exc:
        print(json.dumps({"richness_ok": False, "issues": [f"Cannot parse SVG: {exc}"]}, indent=2))
        return 1

    m = analyze_svg(root)
    svg_ids = m.pop("ids")

    # ---- named groups ----
    if m["named_groups"] < args.min_groups:
        issues.append(
            f"Only {m['named_groups']} named groups; a rich hero target is {args.min_groups}+. "
            "Break the scene into more named, editable objects."
        )

    # ---- depth layering ----
    plan = None
    plan_depth = 0
    if args.plan:
        try:
            with open(args.plan, "r", encoding="utf-8") as fh:
                plan = json.load(fh)
            plan_depth = len((plan.get("composition", {}) or {}).get("depth_layers", []) or [])
        except (OSError, json.JSONDecodeError) as exc:
            notes.append(f"Could not read plan ({exc}).")
    depth = max(plan_depth, m["layer_like_groups"])
    if depth < args.min_depth_layers:
        issues.append(
            f"Only {depth} depth layer(s) detected (plan {plan_depth}, layer-like groups "
            f"{m['layer_like_groups']}); target {args.min_depth_layers}+. Flat front elevation "
            "reads as an icon, not a scene -- add background/midground/foreground separation."
        )

    # ---- reusable asset library ----
    if m["symbols"] == 0 and m["patterns"] == 0:
        issues.append(
            "No <symbol> or <pattern> defined: no reusable asset library. Define windows / trees / "
            "people / bolts / leaves once and <use> them with variation."
        )
    if m["uses"] < args.min_uses:
        issues.append(
            f"Only {m['uses']} <use> instance(s); target {args.min_uses}+. Repetition-with-variation "
            "(crowds, windows, rivets, foliage) is what makes a scene feel dense and intentional."
        )

    # ---- shape hierarchy ----
    # Full-bleed backgrounds are often <path>s we can't measure, so absence of a
    # measurable large rect/circle is only damning when there are also no
    # medium anchors -- the signature of scattered detail with no base plane.
    if m["large_shapes"] == 0 and m["medium_shapes"] < 3:
        issues.append("No large or mid-size anchor shape detected. Add a clear background plane / "
                      "large form so the composition has a base, not just scattered detail.")
    if m["small_shapes"] < args.min_small_shapes:
        issues.append(
            f"Only {m['small_shapes']} small measurable shapes; target {args.min_small_shapes}+. "
            "Premium scenes carry many tiny story details, concentrated near the focal point."
        )

    # ---- planned realization ----
    if plan is not None:
        plan_ids = [o.get("id") for o in plan.get("objects", []) if o.get("id")]
        if plan_ids:
            realized = sum(1 for pid in plan_ids if pid in svg_ids)
            frac = realized / len(plan_ids)
            m["planned_objects"] = len(plan_ids)
            m["planned_realized"] = realized
            m["planned_realized_frac"] = round(frac, 3)
            if frac < args.min_planned_realized:
                issues.append(
                    f"Only {realized}/{len(plan_ids)} planned objects realized in the SVG "
                    f"({frac*100:.0f}%); target {args.min_planned_realized*100:.0f}%. "
                    "Either draw the missing objects or trim the plan honestly."
                )

    # ---- PNG value / detail concentration ----
    if args.png:
        png_metrics, png_notes = png_value_metrics(args.png)
        notes.extend(png_notes)
        if png_metrics:
            m.update(png_metrics)
            if png_metrics["value_range"] < args.min_value_range:
                issues.append(
                    f"Grayscale value range is only {png_metrics['value_range']}/255 "
                    f"(target {args.min_value_range}+). Without a real dark-to-light spread the image "
                    "looks flat -- add deep shadows and bright highlights, group your values."
                )
            dc = png_metrics.get("detail_concentration")
            if dc is not None and dc < 0.9:
                notes.append(
                    f"Detail concentration {dc} (<0.9): the centre is not busier than the edges. "
                    "Consider concentrating fine detail near the focal point."
                )

    result = {
        "richness_ok": len(issues) == 0,
        "issues": issues,
        "notes": notes,
        "metrics": m,
    }
    print(json.dumps(result, indent=2))
    if not args.json:
        status = "RICH" if result["richness_ok"] else "THIN"
        print(f"\n[richness] {status}: {len(issues)} issue(s). "
              "This checks structure, not beauty -- the visual critique judges taste.",
              file=sys.stderr)
    return 0 if result["richness_ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
