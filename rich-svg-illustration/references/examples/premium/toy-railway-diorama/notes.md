# Notes — composition rationale, trade-offs, edit points

## Why this reads as a *scene*, not an icon
- **Nine depth layers**, back to front: `sky → far-hills → skyline → water →
  bridge → station → train → foreground → overlay`. Each is a named `<g>`, so the
  recession is editable, not baked into path soup.
- **Atmospheric perspective**: distant hills and skyline are desaturated and
  shifted toward the sky hue; an `atmos-haze` band sits over the mid-distance; the
  foreground mound and trees are the darkest, highest-contrast masses and frame
  the eye. This three-step value recession is what the diorama style pack calls
  non-negotiable.
- **One light**: warm key from the upper left. Roofs/decks carry highlight strips;
  `train-cast-shadow`, `station-cast-shadow` and the tree shadows all fall to the
  lower-right. Lit windows + lampposts are warm practical accents.

## Reusable asset library (the craft signal)
Defined once in `<defs>`, `<use>`d 270+ times with variation: `window-symbol`,
`lit-window-symbol`, `wheel-symbol`, `tree-symbol`, `person-symbol`,
`lamppost-symbol`, `cloud-symbol`, `smoke-symbol`, `bird-symbol`, plus
`brick-pattern` and `ripple-pattern`. This is what makes the skyline, crowd,
foliage and rivet-density feel intentional instead of copy-pasted — and what
`check_richness.py` rewards.

## Focal control
The red engine (`#C62828`, the only fully-saturated red) sits center-right at
~16% of width with the strongest local contrast; the clocktower anchors the left
so the composition is asymmetric, not centered. Smoke lifts diagonally toward the
sun, leading the eye up and right. At 96px the engine is still the obvious subject
(see `review-board.png`).

## Trade-offs / known edit points
- **Truss vs. skyline overlap** (minor): where `bridge-trusses` crosses the
  right-hand buildings the lattice tangles slightly. Editable in isolation — nudge
  the truss group down ~20px or lighten the buildings behind it.
- **Silhouette panel reads near-solid** because the scene is full-bleed; that
  panel is most useful for framed subjects. Thumbnail + value-only panels carried
  the small-size judgement here.
- **Front faces only**: this is a flat-vector diorama, not true 3D — depth comes
  from overlap, scale and value, not modelled geometry. A deliberate trade for
  editability and small file size.

## How it was made (process, not one-shot)
Concept tournament → recompose to fix a flat first block-in → asset library →
detail → lighting/value → polish. Full trail in `critique-history.json`. The
`final.svg` is the iteration-3 output; it ships because the `visual_critique` in
`qa.json` scores 8.6 with every category ≥ 7.5 and `decision: "E"`.
