#!/usr/bin/env python3
"""Tile several preview PNGs into a single labeled contact sheet.

Used by the parallel-concept workflow: render rough thumbnails for 3-5 scene
plans, lay them out side by side, and let the model (or a human) pick the
strongest direction before refining only the winner.

Usage:
    python make_contact_sheet.py out.png a.png b.png c.png [--cols 3]
                                  [--labels "Concept A,Concept B,Concept C"]
                                  [--cell 360]
"""
from __future__ import annotations

import argparse
import os
import sys

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    print("Pillow is not installed. Run: pip install -r requirements.txt", file=sys.stderr)
    sys.exit(1)


def load_font(size):
    for name in ("DejaVuSans.ttf", "Arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("output")
    ap.add_argument("images", nargs="+")
    ap.add_argument("--cols", type=int, default=0, help="Columns (0 = auto).")
    ap.add_argument("--cell", type=int, default=360, help="Cell size in px.")
    ap.add_argument("--labels", default="", help="Comma-separated labels.")
    ap.add_argument("--pad", type=int, default=16)
    args = ap.parse_args()

    labels = [s.strip() for s in args.labels.split(",")] if args.labels else []
    n = len(args.images)
    cols = args.cols or min(n, 3)
    rows = (n + cols - 1) // cols

    cell = args.cell
    pad = args.pad
    label_h = 28
    cell_w = cell + pad
    cell_h = cell + pad + label_h

    bg = (245, 246, 248, 255)
    sheet = Image.new("RGBA", (cols * cell_w + pad, rows * cell_h + pad), bg)
    draw = ImageDraw.Draw(sheet)
    font = load_font(16)

    for i, path in enumerate(args.images):
        r, c = divmod(i, cols)
        x0 = pad + c * cell_w
        y0 = pad + r * cell_h
        # checkerboard backdrop so transparency is visible
        tile = Image.new("RGBA", (cell, cell), (255, 255, 255, 255))
        try:
            im = Image.open(path).convert("RGBA")
            im.thumbnail((cell, cell))
            ox = (cell - im.width) // 2
            oy = (cell - im.height) // 2
            tile.alpha_composite(im, (ox, oy))
        except Exception as exc:  # noqa: BLE001
            draw.text((x0 + 8, y0 + 8), f"[missing: {os.path.basename(path)}]", fill=(180, 40, 40), font=font)
            continue
        sheet.alpha_composite(tile, (x0, y0))
        draw.rectangle([x0, y0, x0 + cell, y0 + cell], outline=(200, 204, 210), width=1)
        label = labels[i] if i < len(labels) else os.path.splitext(os.path.basename(path))[0]
        draw.text((x0 + 2, y0 + cell + 6), label, fill=(40, 45, 60), font=font)

    sheet.convert("RGB").save(args.output)
    print(f"[contact-sheet] wrote {args.output} ({cols}x{rows}, {n} images).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
