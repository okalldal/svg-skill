# Brief — cinematic toy-railway diorama (premium hero)

**Request (interpreted):** a rich, showcase-grade SVG hero illustration of a toy
railway city — the kind of image that should make a skeptical viewer in an LLM
capability-review stop scrolling. Not a tidy flat icon; a dense, designed,
cinematic *scene*.

## Assumptions chosen (recorded so they're reviewable)
- **Style pack:** `cinematic-miniature-diorama` (tilt-shift, golden hour, raking
  light). Picked over flat-elevation and top-down-map directions in the concept
  tournament — see `concepts/contact-sheet.png`.
- **Canvas:** 1600×1000 (8:5), wide cinematic crop with room for depth layers.
- **Focal subject:** a red toy steam engine on a stone bridge, pulling three
  colourful carriages, center-right on a thirds line.
- **Time of day:** golden hour, so a single warm upper-left key light motivates
  long cast shadows and atmospheric recession.
- **Mood:** warm, handcrafted, alive — density with warmth over infographic
  clarity.

## What "done" means here
This artifact must clear the *premium* bar, not just validate:
- standalone valid SVG, accessible (`<title>`/`<desc>`), no external assets;
- 5+ readable depth layers and a reused asset library (not copy-pasted shapes);
- 30+ named, editable groups;
- one consistent light with cast shadows;
- legible at 96–240px;
- a hostile-art-director `visual_critique` of **≥ 8.5** with no category below
  7.5 — the gate `package_artifact.py` enforces.

See `scene-plan.json` for the structured plan, `critique-history.json` for how a
flat first block-in became this through recompose → asset → detail → lighting
passes, and `notes.md` for trade-offs.
