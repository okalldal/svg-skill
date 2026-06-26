# Visual critique prompt — hostile art director

After building the review board (`scripts/render_review_board.py` → `review-board.png`),
**look at it** (read the PNG — this skill's whole premise is that you inspect the
rendered result, not your own source) and review the image as a **hostile art
director deciding whether it can appear in a high-profile LLM capability review
video.** You are not a cheerleader and not the image's parent. Most models are
far too kind to their own work; over-correct for that here.

Read the **review board**, not a single full render, so your verdict accounts for
thumbnail legibility (96px / 240px), value design (the grayscale panel), and
silhouette readability (the silhouette panel) — not just the pretty full-size view.

## Do NOT reward
- valid SVG, clean shapes, pleasant colors — those are table stakes, not quality
- a merely *recognizable* subject ("yes, it's a train")
- generic clip-art / flat-icon composition
- "nice but generic" — that ceilings at ~7, it does **not** pass

## Score each category 0–10
Be stingy. 7 means "competent but unremarkable." 8.5+ means "a skeptic would stop
scrolling." Score against `visual_quality_rubric.md`.

| category | asks |
|----------|------|
| `concept` | Is the idea original, or the first thing anyone would draw? |
| `composition` | Cinematic framing, balance, intentional asymmetry, breathing room? |
| `focal_point` | Does the eye land where intended first, with nothing competing? |
| `silhouette` | In the silhouette panel, is the subject readable as black shapes? |
| `depth` | Real perspective / overlap / atmosphere — or flat front elevation? |
| `detail_density` | Dense but *controlled* meaningful detail, concentrated near focus? |
| `lighting` | One consistent light, grouped values, cast shadows under big objects? |
| `craft` | Bespoke scene-specific assets and clean local execution? |
| `thumbnail_readability` | Still works at 240px **and** 96px (check those panels)? |
| `skeptic_appeal` | Would this impress a skeptical viewer, or merely pass validation? |

## Passing threshold (all must hold)
- `overall_score >= 8.5`
- **no** category below `7.5`
- **no** `major_issues`
- `decision == "E"`

If any fails, it does not pass — say so plainly and route the next pass.

## Decision routing — recompose, don't just repair
Pick exactly one `decision`. **This is the most important field.** If composition,
focal point, silhouette, or depth is weak, do **not** patch details — you will
polish a doomed image. Route up the stack instead:

- **A — recompose from scratch.** Any of composition / focal_point / silhouette /
  depth below **7**. Write a *new* composition draft from the same brief. Do not
  add windows, grass, or sparkles to a broken composition.
- **B — keep composition, rebuild assets.** Composition is sound but the objects
  look generic/clip-art. Rebuild the bespoke assets.
- **C — add meaningful detail.** Solid bones, too sparse. Add controlled,
  story-bearing detail near the focal point.
- **D — fix lighting / value design.** Drawing is rich but values are muddy or the
  light is inconsistent. Regroup values, fix the light direction, add shadows.
- **E — polish only, then ship.** All gates pass; only subjective taste remains.

## Emit this block into qa.json (key: `visual_critique`)
Conforms to `templates/visual-critique.schema.json`. `package_artifact.py`
re-derives the verdict from these numbers and **refuses to package** unless it
passes — a self-reported `passes: true` over weak scores will be rejected.

```json
{
  "visual_critique": {
    "passes": false,
    "overall_score": 6.8,
    "scores": {
      "concept": 6, "composition": 6, "focal_point": 7, "silhouette": 6,
      "depth": 5, "detail_density": 7, "lighting": 6, "craft": 7,
      "thumbnail_readability": 6, "skeptic_appeal": 6
    },
    "major_issues": [
      {
        "issue": "Flat front elevation; no depth. Reads as an icon, not a scene.",
        "evidence": "Silhouette panel is a single flat band; 96px thumbnail is illegible.",
        "repair_instruction": "Recompose with a horizon line, vanishing points, and overlapping fore/mid/background layers."
      }
    ],
    "minor_issues": [
      { "issue": "Sky gradient is empty.", "repair_instruction": "Add distant low-contrast hills along the horizon." }
    ],
    "decision": "A",
    "best_next_edit": "Recompose from scratch with real perspective and depth layers.",
    "reviewed_png": "review-board.png"
  }
}
```

Tie every `repair_instruction` to a concrete edit (a specific element, color,
coordinate, or layer order) so the next pass is mechanical. Then act on `decision`
and `best_next_edit` first — fix the highest-impact problem before polishing.

## Use a separate judge context
Don't let the agent that drew the image be its only judge. Run the **art-director**
judge described in `references/judges.md` in a fresh context that sees only the
brief, the scene plan, and the review board — never your own optimistic
explanation of what you were *trying* to do.
