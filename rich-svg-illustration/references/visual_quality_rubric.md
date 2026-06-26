# Visual quality rubric

The bar a finished illustration must clear. Use it two ways: as a self-check
while iterating, and as the checklist behind the hostile-art-director critique
(`critique_prompt.md`). Score honestly — "it renders" is not "it's good", and
"nice but generic" is not a pass.

## Scoring (0–10 per category, the critique scores all ten)
- **0–4** broken / amateur. **5–6** competent clip-art, the obvious first idea.
- **7** competent but unremarkable — a skeptic keeps scrolling. **This does not pass.**
- **8.5+** a skeptic stops scrolling: original concept, real depth, controlled
  density, designed light, legible thumbnail.

**Passing threshold (all must hold):** `overall_score >= 8.5`, no category below
`7.5`, no major issues, and the critique's `decision == "E"` (ship). Categories:
concept, composition, focal_point, silhouette, depth, detail_density, lighting,
craft, thumbnail_readability, skeptic_appeal.

## Recompose, don't repair (the most important gate)
If `composition`, `focal_point`, `silhouette`, or `depth` scores **below 7**, do
**not** patch details — start a **new composition draft** from the same brief.
Adding windows, grass, and sparkles to a compositionally weak image just polishes
the wrong thing. Only descend into detail/lighting/polish once the bones score 7+.

## Pass/fail gates (must all be true to ship)
1. **Recognizable** — a first-time viewer names the subject within ~2 seconds.
2. **Clear focal point** — the eye lands on the intended element first.
3. **Readable layers** — foreground/midground/background are distinguishable by
   value and overlap, not just hue.
4. **No broken render** — nothing blank, clipped, hidden behind a wrong-order
   layer, or visibly mis-filled.
5. **Coherent palette** — colors feel chosen together; accents are deliberate.
6. **Legible small** — still recognizable at 240px (check `preview.html`).
7. **Valid + standalone** — passes `validate_svg.py`; no external dependencies;
   has `<title>`/`<desc>`.

## Quality dimensions (push these once gates pass)
- **Composition** — size hierarchy (few large / some medium / many small),
  intentional asymmetry, breathing room around the focal point.
- **Depth** — overlap, scale, and atmospheric perspective (distant = lighter,
  lower-contrast, less saturated).
- **Lighting** — one consistent light direction; every form shaded the same way;
  value contrast used to separate planes.
- **Detail economy** — rich where it counts (focal area), restrained elsewhere;
  texture via patterns/opacity, not clutter.
- **Craft/structure** — reusable `<symbol>`/`<pattern>`, named groups, sensible
  element count; complex `<path>` only where it earns its bytes.

## Smell tests
- Squint until it blurs: is the focal point still obvious? Are the value groups
  still separable? If it turns to mush, fix contrast/hierarchy before detail.
- Flatten the subject to a silhouette: still recognizable? If not, fix the shape
  language, not the colors.
- Would a designer call it "designed" or "auto-generated"? If the latter, the
  usual culprits are uniform sizing, muddy filters, inconsistent light, and
  decorative clutter that doesn't serve the subject.

## When to stop
Stop iterating when all gates pass and the remaining changes are purely
subjective taste calls. Record any known trade-offs in `notes.md` rather than
chasing diminishing returns.
