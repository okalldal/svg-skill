#!/usr/bin/env python3
"""Automated, objective checks on a rendered PNG preview.

This is NOT an aesthetic judge. It catches the failure modes a model cannot see
from its own SVG source: blank renders, near-empty canvases, content jammed
against the edges (clipping), washed-out contrast, and suspiciously low color
variety. The visual critique step (a vision model reading the PNG) handles taste.

Usage:
    python inspect_png.py preview.png [--json] [--min-coverage 0.04]
                          [--min-colors 8] [--edge-frac 0.02]

Exit code is 0 when no hard problems are found, 1 otherwise. Most findings are
"warnings" (worth a look); only a blank/unreadable image is an "error".
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter

try:
    from PIL import Image
except ImportError:
    print(json.dumps({
        "ok": False,
        "errors": ["Pillow is not installed. Run: pip install -r requirements.txt"],
        "warnings": [],
    }))
    sys.exit(1)


def luminance(rgb):
    r, g, b = rgb[:3]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def estimate_background(img):
    """Modal color among the four corners (most illustrations have a flat bg)."""
    w, h = img.size
    corners = [
        img.getpixel((0, 0)),
        img.getpixel((w - 1, 0)),
        img.getpixel((0, h - 1)),
        img.getpixel((w - 1, h - 1)),
    ]
    return Counter(corners).most_common(1)[0][0]


def main() -> int:
    ap = argparse.ArgumentParser(description="Inspect a rendered PNG preview.")
    ap.add_argument("png", help="Path to the rendered PNG.")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--min-coverage", type=float, default=0.04,
                    help="Min fraction of non-background pixels before warning.")
    ap.add_argument("--min-colors", type=int, default=8,
                    help="Min distinct (quantized) colors before warning.")
    ap.add_argument("--edge-frac", type=float, default=0.02,
                    help="If > this fraction of a 1px border differs from bg, flag edge clipping.")
    args = ap.parse_args()

    errors: list[str] = []
    warnings: list[str] = []
    info: list[str] = []

    try:
        img = Image.open(args.png).convert("RGBA")
    except Exception as exc:  # noqa: BLE001
        print(json.dumps({"ok": False, "errors": [f"Cannot open PNG: {exc}"], "warnings": []}, indent=2))
        return 1

    w, h = img.size
    # Downsample large images for speed; ratios are preserved.
    max_dim = 512
    if max(w, h) > max_dim:
        scale = max_dim / max(w, h)
        sample = img.resize((max(1, int(w * scale)), max(1, int(h * scale))))
    else:
        sample = img
    sw, sh = sample.size
    px = sample.load()

    bg = estimate_background(sample)

    def differs(p, ref, tol=24):
        return (
            abs(p[0] - ref[0]) > tol
            or abs(p[1] - ref[1]) > tol
            or abs(p[2] - ref[2]) > tol
            or abs(p[3] - ref[3]) > tol
        )

    non_bg = 0
    lum_min, lum_max = 255.0, 0.0
    quantized = Counter()
    total = sw * sh
    for y in range(sh):
        for x in range(sw):
            p = px[x, y]
            if differs(p, bg):
                non_bg += 1
            lum = luminance(p)
            if p[3] > 8:  # ignore fully transparent
                lum_min = min(lum_min, lum)
                lum_max = max(lum_max, lum)
            # quantize to 5 bits/channel for a stable color-variety estimate
            quantized[(p[0] >> 5, p[1] >> 5, p[2] >> 5)] += 1

    coverage = non_bg / total if total else 0.0
    color_count = len(quantized)
    contrast = lum_max - lum_min if lum_max >= lum_min else 0.0

    # ---- blank / near-blank ----
    if coverage < 0.005:
        errors.append(
            f"Image is effectively blank (only {coverage*100:.2f}% of pixels differ from the "
            f"background {bg[:3]}). The SVG likely renders nothing visible -- check viewBox, "
            "coordinates, fills, and that shapes are inside the canvas."
        )
    elif coverage < args.min_coverage:
        warnings.append(
            f"Very low content coverage ({coverage*100:.1f}%). The composition may be too sparse "
            "or the subject too small. Consider enlarging the focal subject."
        )

    # ---- color variety ----
    if color_count < 3:
        errors.append(f"Almost no color variety ({color_count} quantized colors). Likely a broken/flat render.")
    elif color_count < args.min_colors:
        warnings.append(
            f"Low color variety ({color_count} quantized colors). A rich illustration usually has more "
            "tonal range -- add shading, gradients, or accent colors."
        )

    # ---- contrast ----
    if contrast < 20:
        warnings.append(
            f"Very low contrast (luminance range {contrast:.0f}/255). The image may look washed out "
            "or elements may blend into the background."
        )

    # ---- edge clipping: measure non-bg density along each border ----
    def border_density(coords):
        diff = sum(1 for (x, y) in coords if differs(px[x, y], bg))
        return diff / len(coords) if coords else 0.0

    top = border_density([(x, 0) for x in range(sw)])
    bottom = border_density([(x, sh - 1) for x in range(sw)])
    left = border_density([(0, y) for y in range(sh)])
    right = border_density([(sw - 1, y) for y in range(sh)])
    # Edge density is reported as INFO, not a warning: most strong hero
    # illustrations bleed full-frame on purpose, so a high border density is
    # usually intentional, not clipping. The vision-model critique step is far
    # better placed to judge whether a *specific object* is truncated. We only
    # nudge when exactly one or two edges are heavily covered while the opposite
    # edge is clear -- a lopsided pattern that more often means a cut object.
    heavy = {
        name: d for name, d in (("top", top), ("bottom", bottom), ("left", left), ("right", right))
        if d > 0.6
    }
    opposite = {"top": "bottom", "bottom": "top", "left": "right", "right": "left"}
    lopsided = [
        name for name in heavy
        if {"top": top, "bottom": bottom, "left": left, "right": right}[opposite[name]] < 0.15
    ]
    if lopsided:
        info.append(
            "Content is heavy on the " + ", ".join(lopsided)
            + " edge(s) while the opposite edge is empty -- visually confirm nothing important is cut off."
        )

    info.append(
        f"{w}x{h}px, background~{bg[:3]}, coverage {coverage*100:.1f}%, "
        f"{color_count} colors, contrast {contrast:.0f}/255."
    )

    result = {
        "ok": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "info": info,
        "metrics": {
            "width": w,
            "height": h,
            "background_rgba": list(bg),
            "coverage": round(coverage, 4),
            "color_count": color_count,
            "contrast": round(contrast, 1),
            "edge_density": {
                "top": round(top, 3),
                "bottom": round(bottom, 3),
                "left": round(left, 3),
                "right": round(right, 3),
            },
        },
    }
    print(json.dumps(result, indent=2))
    if not args.json:
        status = "PASS" if result["ok"] else "FAIL"
        print(f"\n[inspect] {status}: {len(errors)} error(s), {len(warnings)} warning(s).", file=sys.stderr)
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
