# Brief — worked example (botanical poster)

**Request (paraphrased):** "Create a museum-style SVG botanical poster of a
fictional alpine flower with roots, leaves, pollinators, annotations, and a
decorative border."

## Interpreted intent
- Use: decorative / editorial poster, portrait 3:4 (1200×1600).
- Subject: a single fictional alpine flower presented as a vintage botanical
  plate — the flowering stem is the focal point.
- Mood: elegant, scientific, vintage print; restrained engraved-vector look.

## Assumptions (chosen defaults, no clarification needed)
- Fictional species name "Gentiana nivalis-aurea" with a common name, so the
  annotations read as a real plate without claiming a real plant.
- Warm aged-paper background and a limited, muted palette (greens + one magenta
  accent + gold) for the period feel.
- Latin labels with thin leader lines, used sparingly so they support rather
  than clutter the illustration.
- Single consistent light direction (upper-left) across leaves, petals, roots.

## Acceptance criteria
See `scene-plan.json` → `acceptance_criteria`: coherent vintage palette;
detailed but organized groups (no clutter); flower is the clear focal point;
passes XML + id validation with `<title>`/`<desc>`; renders cleanly at thumbnail
and full poster size.
