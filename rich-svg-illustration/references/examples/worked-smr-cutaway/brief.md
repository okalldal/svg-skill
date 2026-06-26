# Brief — worked example (SMR cutaway)

**Request (paraphrased):** "Create an SVG cutaway illustration of a small modular
nuclear reactor for a blog post. Make it accurate-looking but stylized, with
clear internal layers."

## Interpreted intent
- Use: explainer-post hero / diagram, landscape 7:6 (1400×1200).
- Subject: an **integral PWR-style SMR** in front cross-section — the kind where
  the steam generator and pressurizer live *inside* the reactor pressure vessel.
- Audience: general technical readers, so favor a clean labeled diagram over
  photorealism.

## Assumptions (chosen defaults, no clarification needed)
- Integral PWR layout (core at the base, steam generator coils above it,
  pressurizer dome on top, all within one pressure vessel inside a containment
  capsule). This is the most recognizable "SMR" arrangement.
- Reactor placed left-of-center with labels down the right side and a couple on
  the left, so leader lines stay short and uncrossed.
- Stylized accuracy: correct topology and coolant-flow direction (hot up the
  center, cold down the annulus), but simplified geometry — not engineering CAD.
- Cool steel palette so the warm core reads as the focal point.

## Acceptance criteria
See `scene-plan.json` → `acceptance_criteria`: reads as a reactor cross-section
(containment ▸ pressure vessel ▸ core); core is the obvious focal point; every
major component has a leader line that touches it; standalone valid SVG with
`<title>`/`<desc>`; legible at 280px and full size.
