# Notes — worked example

## Composition decisions
- **Focal point:** the train carries the only fully-saturated red in the scene,
  sits on the horizontal center, and overlaps the bridge — three cues pulling
  the eye there first.
- **Depth:** back-to-front layers (`sky → sun → skyline → water → bridge →
  train → foreground`), each a named `<g>`. The skyline uses lower-contrast
  blues than the foreground so it recedes; the sun anchors a consistent
  upper-right light direction.
- **Reuse:** windows are a single `<symbol>` instanced with `<use>` (both tower
  and carriage windows), and gradients are defined once in `<defs>`. This keeps
  the file ~5 KB after optimization.

## Editable structure
Every major object has a stable id matching `scene-plan.json`
(`red-toy-train`, `city-skyline`, `water`, `bridge`, …). To recolor the train,
edit the single `#train-grad`. To move it, change the one `translate()` on
`#red-toy-train`.

## Known trade-offs
- The bridge arches read as soft mounds behind the train; acceptable at hero
  size, and the train (the subject) stays crisp. A future pass could lift the
  deck and sharpen the arch openings.
- Decorative layers (`foreground`, smoke) are `aria-hidden`; the accessible
  name/description live in `<title>`/`<desc>`.

## Harness results
- `qa.json`: validation + render + inspection all pass, 0 warnings.
- Optimization: 6407 → 4866 bytes (~24% smaller), viewBox / ids / title / desc
  preserved.
- Verified legible at 240px via `templates/preview.html`.
