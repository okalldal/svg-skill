#!/usr/bin/env python3
"""Verify an artifact folder is complete and emit a manifest.

Run this as the final step. It checks that every required deliverable exists and
is non-trivial, then writes manifest.json summarizing the artifact. A missing or
empty required file makes this exit non-zero so the skill knows it is not done.

Usage:
    python package_artifact.py artifacts/<slug> [--json]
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
OPTIONAL = ["draft.svg", "preview.png", "contact-sheet.png"]


def info_for(path):
    try:
        size = os.path.getsize(path)
        return {"exists": True, "bytes": size}
    except OSError:
        return {"exists": False, "bytes": 0}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--json", action="store_true")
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

    # Pull the qa verdict through if present.
    qa_summary = None
    qa_path = os.path.join(args.folder, "qa.json")
    if os.path.exists(qa_path):
        try:
            with open(qa_path, "r", encoding="utf-8") as fh:
                qa = json.load(fh)
            # qa.json may carry the harness verdict ("ok") and/or the
            # vision-critique verdict ("passes"); accept whichever is present.
            verdict = qa.get("passes")
            if verdict is None:
                verdict = qa.get("ok")
            qa_summary = {
                "passes": verdict,
                "open_issues": len(qa.get("major_issues", []) or []) + len(qa.get("errors", []) or []),
            }
        except (OSError, json.JSONDecodeError):
            errors.append("qa.json exists but is not valid JSON.")

    manifest = {
        "ok": len(errors) == 0,
        "folder": args.folder,
        "errors": errors,
        "files": files,
        "qa": qa_summary,
    }

    manifest_path = os.path.join(args.folder, "manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2)

    print(json.dumps(manifest, indent=2))
    if not args.json:
        status = "COMPLETE" if manifest["ok"] else "INCOMPLETE"
        print(f"\n[package] {status}: wrote {manifest_path}", file=sys.stderr)
    return 0 if manifest["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
