# SVG composition principles

Read this when planning a scene. The goal is artwork that looks *intentionally
designed*, not generated clip-art. Encode these decisions in `scene-plan.json`
before you draw.

## Focal point and hierarchy
- Decide the single thing the eye should land on first. Make it the largest, the
  highest-contrast, or the most-saturated element — ideally all three.
- Use a clear size hierarchy: a few **large** shapes, several **medium** shapes,
  many **small** details. Avoid a flat field where everything is the same size.
- Place the focal point off-center (rule of thirds) unless the subject is
  deliberately symmetric (emblems, icons, mandalas).

## Depth and layering
- Build back-to-front: `sky/background → distant → midground → foreground →
  fine details`. Give each its own named `<g>`.
- Create depth with **overlap** (nearer objects occlude farther ones),
  **atmospheric perspective** (distant things lower contrast, lighter, bluer,
  less saturated), and **scale** (nearer = bigger).
- Keep background detail low; concentrate detail near the focal point. Uniform
  detail everywhere reads as noise.

## Silhouette and readability
- Every important object must be recognizable from its **silhouette alone**. If
  it's unreadable as a flat black shape, the internal detail won't save it.
- Verify legibility at small sizes (use `templates/preview.html`, which renders
  48px / 96px / 240px / full). Hero images are often seen as thumbnails first.

## Color
- Limit the palette: 2–4 dominant colors plus 1–2 accents. Put the accent on or
  near the focal point so the eye knows where to go.
- Establish one consistent light direction. Shade and highlight every form the
  same way (e.g. light from upper-left → highlights top-left, shadows
  bottom-right).
- Use value (light/dark) contrast — not just hue — to separate layers. A scene
  that's all mid-tones reads as mush even with varied colors.

## Detail strategy
- Add texture and detail through **reusable** `<pattern>`, `<symbol>`/`<use>`,
  and opacity — not by hand-placing thousands of shapes.
- Local detail around the focal area; restraint elsewhere. Decorative clutter
  that doesn't support the subject weakens the image.
- Prefer geometric primitives (`<rect rx>`, `<circle>`, `<ellipse>`, `<polygon>`)
  where they suffice. Reserve complex `<path>` data for shapes that truly need
  it.

## Common failure modes to avoid
- Everything the same size / same value → no hierarchy.
- Subject tiny in a vast empty canvas → raise coverage, enlarge the subject.
- Heavy reliance on blur/glow filters to fake richness → looks muddy at scale.
- Inconsistent light direction across objects → flat, "pasted-together" look.
- Copy-pasted identical shapes instead of `<use>` → bloated, hard-to-edit file.
