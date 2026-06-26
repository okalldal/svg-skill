#!/usr/bin/env python3
"""Validate a standalone SVG for the rich-svg-illustration harness.

Catches *hard* failures (the things the model cannot see from text) and emits a
machine-readable repair list. It does NOT judge aesthetics -- that is the job of
the visual critique step.

Usage:
    python validate_svg.py path/to/draft.svg [--plan path/to/scene-plan.json]
                                             [--max-elements N] [--json]

Exit code is 0 when there are no errors, 1 when there is at least one error.
Warnings never fail the build but should be addressed when reasonable.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter

SVG_NS = "http://www.w3.org/2000/svg"
XLINK_NS = "http://www.w3.org/1999/xlink"

# Attributes whose values can carry a url(#id) functional reference.
FUNC_REF_ATTRS = (
    "fill", "stroke", "filter", "clip-path", "mask", "marker-start",
    "marker-mid", "marker-end", "marker", "style",
)
URL_REF_RE = re.compile(r"url\(\s*#([^)\s]+)\s*\)")
EXTERNAL_RE = re.compile(r"https?://", re.IGNORECASE)


def localname(tag: str) -> str:
    return tag.rsplit("}", 1)[-1] if "}" in tag else tag


def href_of(el: ET.Element) -> str | None:
    return (
        el.get("href")
        or el.get(f"{{{XLINK_NS}}}href")
        or el.attrib.get("xlink:href")
    )


def collect(elem, errors, warnings, info, ids, referenced, counts, max_elements):
    """Walk the tree once, gathering everything we need."""
    for el in elem.iter():
        name = localname(el.tag)
        counts["elements"] += 1
        counts[name] = counts.get(name, 0) + 1

        # ---- id uniqueness ----
        el_id = el.get("id")
        if el_id is not None:
            ids.append(el_id)

        # ---- scripts are never allowed in a static illustration ----
        if name == "script":
            errors.append("Contains a <script> element. Static illustrations must not include scripts.")

        # ---- <style> @import pulls in remote CSS ----
        if name == "style" and el.text and "@import" in el.text:
            errors.append("A <style> block uses @import (remote CSS dependency). Inline all styles instead.")
        if name == "style" and el.text and EXTERNAL_RE.search(el.text):
            errors.append("A <style> block references an external URL (remote font/CSS). Inline all assets.")

        # ---- external href on <image>, <use>, <a>, <feImage> etc. ----
        href = href_of(el)
        if href:
            if EXTERNAL_RE.search(href):
                errors.append(f"<{name}> references an external URL via href ({href[:60]}). No network dependencies allowed.")
            elif href.startswith("#"):
                referenced.append(href[1:])
            elif name == "image" and not href.startswith("data:"):
                errors.append(f"<image> references an external/file path ({href[:60]}). Embed as data: URI or draw it as vector.")

        # ---- functional url(#id) references in presentation attrs ----
        for attr in FUNC_REF_ATTRS:
            val = el.get(attr)
            if not val:
                continue
            for ref in URL_REF_RE.findall(val):
                referenced.append(ref)
            if EXTERNAL_RE.search(val):
                errors.append(f"Attribute '{attr}' on <{name}> contains an external URL. No network dependencies allowed.")

        # ---- any other attribute pointing at the network ----
        for attr, val in el.attrib.items():
            if localname(attr) in ("href",):
                continue  # already handled
            if isinstance(val, str) and EXTERNAL_RE.search(val) and "url(" not in val:
                warnings.append(f"Attribute '{localname(attr)}' on <{name}> looks like it references the network ({val[:50]}).")

    if counts["elements"] > max_elements:
        warnings.append(
            f"Element count is {counts['elements']} (budget {max_elements}). "
            "Consider reusing <symbol>/<use> and <pattern> instead of copy-pasting shapes."
        )


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate a standalone SVG.")
    ap.add_argument("svg", help="Path to the SVG file")
    ap.add_argument("--plan", help="Optional scene-plan.json to cross-check object IDs")
    ap.add_argument("--max-elements", type=int, default=4000, help="Soft cap on element count (warning).")
    ap.add_argument("--json", action="store_true", help="Print JSON only (no human summary).")
    args = ap.parse_args()

    errors: list[str] = []
    warnings: list[str] = []
    info: list[str] = []

    try:
        with open(args.svg, "r", encoding="utf-8") as fh:
            raw = fh.read()
    except OSError as exc:
        print(json.dumps({"ok": False, "errors": [f"Cannot read file: {exc}"], "warnings": [], "info": []}))
        return 1

    if not raw.strip():
        result = {"ok": False, "errors": ["File is empty."], "warnings": [], "info": []}
        print(json.dumps(result, indent=2))
        return 1

    # ---- parse ----
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        result = {"ok": False, "errors": [f"XML parse error: {exc}"], "warnings": [], "info": []}
        print(json.dumps(result, indent=2))
        return 1

    if localname(root.tag) != "svg":
        errors.append(f"Root element is <{localname(root.tag)}>, expected <svg>.")

    # ---- root-level checks ----
    if not root.get("viewBox"):
        errors.append("Root <svg> has no viewBox. Add viewBox=\"minX minY width height\" for resolution independence.")
    else:
        parts = root.get("viewBox").split()
        if len(parts) != 4:
            errors.append(f"viewBox must have 4 numbers, got: {root.get('viewBox')!r}")
        else:
            try:
                _, _, vw, vh = (float(p) for p in parts)
                if vw <= 0 or vh <= 0:
                    errors.append(f"viewBox width/height must be positive, got {vw}x{vh}.")
            except ValueError:
                errors.append(f"viewBox contains non-numeric values: {root.get('viewBox')!r}")

    if root.get("xmlns") is None and not root.tag.startswith("{"):
        warnings.append('Root <svg> is missing xmlns="http://www.w3.org/2000/svg".')

    ids: list[str] = []
    referenced: list[str] = []
    counts: dict[str, int] = {"elements": 0}

    collect(root, errors, warnings, info, ids, referenced, counts, args.max_elements)

    # ---- duplicate ids ----
    dupes = [i for i, n in Counter(ids).items() if n > 1]
    if dupes:
        errors.append(f"Duplicate id(s): {', '.join(sorted(dupes))}. IDs must be unique.")

    # ---- broken local references ----
    id_set = set(ids)
    broken = sorted({r for r in referenced if r not in id_set})
    if broken:
        errors.append(
            "Broken local reference(s) to missing id(s): "
            + ", ".join(broken)
            + ". A gradient/mask/clipPath/use target is missing."
        )

    # ---- accessibility metadata ----
    has_title = any(localname(e.tag) == "title" for e in root.iter())
    has_desc = any(localname(e.tag) == "desc" for e in root.iter())
    if not has_title:
        warnings.append("Missing <title>. Add a short title for accessibility (required for final.svg).")
    if not has_desc:
        warnings.append("Missing <desc>. Add a one-sentence description for accessibility (required for final.svg).")

    # ---- structural hints ----
    group_ids = {
        e.get("id")
        for e in root.iter()
        if localname(e.tag) == "g" and e.get("id")
    }
    if counts.get("g", 0) == 0:
        warnings.append("No <g> groups found. Organize the artwork into named, editable layers.")

    # ---- plan cross-check ----
    if args.plan:
        try:
            with open(args.plan, "r", encoding="utf-8") as fh:
                plan = json.load(fh)
            plan_ids = [o.get("id") for o in plan.get("objects", []) if o.get("id")]
            missing = sorted(set(plan_ids) - id_set)
            if missing:
                warnings.append(
                    "Scene-plan objects without a matching SVG id: "
                    + ", ".join(missing)
                    + ". Give each major planned object a group/element with that id."
                )
            else:
                info.append(f"All {len(plan_ids)} planned object IDs are present in the SVG.")
        except (OSError, json.JSONDecodeError) as exc:
            warnings.append(f"Could not cross-check scene plan: {exc}")

    info.append(f"{counts['elements']} elements, {len(id_set)} unique IDs, {len(group_ids)} named groups.")

    result = {
        "ok": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "info": info,
        "stats": {
            "elements": counts["elements"],
            "unique_ids": len(id_set),
            "named_groups": len(group_ids),
            "has_title": has_title,
            "has_desc": has_desc,
        },
    }

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(json.dumps(result, indent=2))
        status = "PASS" if result["ok"] else "FAIL"
        print(f"\n[validate] {status}: {len(errors)} error(s), {len(warnings)} warning(s).", file=sys.stderr)

    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
