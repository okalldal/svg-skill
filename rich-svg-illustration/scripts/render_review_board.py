#!/usr/bin/env python3
"""Render a multi-size review board so the visual critique judges composition,
not just one full-size PNG.

The single most cost-effective quality lever: let the agent see the image the way
a viewer will -- tiny in a feed, mid-size in a post, full-bleed -- plus a
value-only and a silhouette pass that strip colour so weak composition can't hide
behind pretty fills. The hostile-art-director critique should read THIS board
(`review-board.png`), not a lone full render.

Panels:
  96px / 240px / 768px thumbnails   -- thumbnail legibility
  full render                       -- the actual image
  value-only (grayscale)            -- value design / plane separation
  silhouette                        -- is the subject readable as a black shape?
  edges                             -- detail distribution / busy-ness map
  previous (optional, --prev)       -- side-by-side with the last iteration

Usage:
    python render_review_board.py final.svg --out review-board.png [--width 1400]
        [--prev previous.png] [--label "iteration 3"]

Rendering reuses render_svg.mjs (resvg, no browser). Smaller sizes are
downsampled from one high-res render -- a faithful proxy for small-size display.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

try:
    from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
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


def render_png(svg, width):
    fd, tmp = tempfile.mkstemp(suffix=".png")
    os.close(fd)
    proc = subprocess.run(
        ["node", os.path.join(HERE, "render_svg.mjs"), svg, tmp, "--width", str(width)],
        capture_output=True, text=True,
    )
    if proc.returncode != 0 or not os.path.exists(tmp):
        raise RuntimeError(f"render_svg.mjs failed: {proc.stderr[:300] or proc.stdout[:300]}")
    return tmp


def flatten(img, bg=(255, 255, 255)):
    base = Image.new("RGB", img.size, bg)
    base.paste(img, (0, 0), img)
    return base


def card(panel, label, cell_w, font, pad=10, label_h=24, bg=(250, 250, 252)):
    """Fit `panel` (an Image) into a labelled card of width cell_w."""
    panel = panel.copy()
    panel.thumbnail((cell_w - 2 * pad, 10_000))
    h = panel.height + 2 * pad + label_h
    cardimg = Image.new("RGB", (cell_w, h), bg)
    cardimg.paste(panel, ((cell_w - panel.width) // 2, pad))
    d = ImageDraw.Draw(cardimg)
    d.rectangle([0, 0, cell_w - 1, h - 1], outline=(214, 218, 224), width=1)
    d.text((pad, panel.height + pad + 4), label, fill=(44, 49, 64), font=font)
    return cardimg


def silhouette(rgba):
    a = rgba.split()[-1]
    return Image.merge("RGB", [a.point(lambda v: 255 - (255 if v > 40 else 0))] * 3)


def edges(rgb):
    return flatten_to_rgb(ImageOps.invert(rgb.convert("L").filter(ImageFilter.FIND_EDGES)))


def flatten_to_rgb(l):
    return Image.merge("RGB", [l] * 3)


def stack(cards, pad=14, bg=(238, 240, 244)):
    width = max(c.width for c in cards) + 2 * pad
    rows = []
    # greedily pack cards into rows that fit width
    row, row_w = [], pad
    for c in cards:
        if row and row_w + c.width + pad > width:
            rows.append(row)
            row, row_w = [], pad
        row.append(c)
        row_w += c.width + pad
    if row:
        rows.append(row)
    total_h = pad + sum(max(c.height for c in r) + pad for r in rows)
    board = Image.new("RGB", (width, total_h), bg)
    y = pad
    for r in rows:
        x = pad
        rh = max(c.height for c in r)
        for c in r:
            board.paste(c, (x, y))
            x += c.width + pad
        y += rh + pad
    return board


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("svg")
    ap.add_argument("--out", required=True)
    ap.add_argument("--width", type=int, default=1400, help="Full render width.")
    ap.add_argument("--prev", help="Previous iteration PNG for side-by-side comparison.")
    ap.add_argument("--label", default="current", help="Label for the current render.")
    args = ap.parse_args()

    try:
        full_png = render_png(args.svg, args.width)
    except RuntimeError as exc:
        print(f"[review-board] {exc}", file=sys.stderr)
        return 1

    rgba = Image.open(full_png).convert("RGBA")
    rgb = flatten(rgba)
    font = load_font(15)

    cards = []
    # size board: render small sizes by downscaling the full render
    for px in (96, 240, 768):
        thumb = rgb.copy()
        thumb.thumbnail((px, px))
        # mat small thumbnails so 96px isn't a speck
        mat = Image.new("RGB", (max(px, 180), max(thumb.height, 120)), (255, 255, 255))
        mat.paste(thumb, ((mat.width - thumb.width) // 2, (mat.height - thumb.height) // 2))
        cards.append(card(mat, f"{px}px", 200, font))

    cards.append(card(rgb, f"full · {args.label}", 560, font))
    cards.append(card(flatten_to_rgb(rgb.convert("L")), "value-only", 360, font))
    cards.append(card(silhouette(rgba), "silhouette", 280, font))
    cards.append(card(edges(rgb), "edges / detail map", 360, font))

    if args.prev and os.path.exists(args.prev):
        try:
            prev = flatten(Image.open(args.prev).convert("RGBA"))
            cards.append(card(prev, "previous iteration", 360, font))
        except Exception as exc:  # noqa: BLE001
            print(f"[review-board] could not load --prev: {exc}", file=sys.stderr)

    board = stack(cards)
    board.save(args.out)
    os.unlink(full_png)
    print(f"[review-board] wrote {args.out} ({board.width}x{board.height}, {len(cards)} panels). "
          "Read THIS in the visual critique, not a single full render.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
