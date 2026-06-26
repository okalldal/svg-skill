# Visual critique prompt

After rendering `preview.png`, **look at the image** (read the PNG file — this
skill's whole premise is that you inspect the rendered result, not just your own
source) and review it against the rubric. Be a skeptical art director, not a
cheerleader: the point of this pass is to find what's wrong while it's still
cheap to fix.

Produce a `qa.json`-compatible critique block in exactly this shape:

```json
{
  "passes": false,
  "major_issues": [
    {
      "issue": "The train blends into the green ground; low value contrast.",
      "evidence": "Bottom third reads as one mass at thumbnail size.",
      "repair_instruction": "Darken the ground or add a lighter platform/shadow band under the train to separate it."
    }
  ],
  "minor_issues": [
    { "issue": "...", "repair_instruction": "..." }
  ],
  "best_next_edit": "Increase value contrast between the train and the ground."
}
```

Set `"passes": true` only when every gate in `visual_quality_rubric.md` holds and
the only remaining changes are subjective taste.

Work through these questions and turn each "no" into a `major_issue`:

1. **Subject** — Is the subject immediately recognizable? Could a stranger name
   it in ~2 seconds?
2. **Focal point** — Does the eye land where intended first? Is anything
   competing for attention?
3. **Layers/depth** — Are background, midground, and foreground separable by
   value and overlap (not only hue)?
4. **Clipping/occlusion** — Is any important object cut off by the frame, hidden
   behind a wrong-order layer, or accidentally the same color as its backdrop?
5. **Palette** — Do the colors look chosen together? Are accents purposeful and
   pointing at the focal area?
6. **Designed vs. generated** — Does it look intentionally illustrated, or like
   random shapes? Name the specific tells if the latter.
7. **Render integrity** — Does anything look broken from SVG rendering (missing
   gradient/mask, mis-filled shape, default-font text overflow, stray artifact)?
8. **Small-size legibility** — Open `templates/preview.html`; is it still
   readable at 240px and 96px?

Tie each `repair_instruction` to a concrete SVG edit (a specific element, color,
coordinate, or layer order) so the next pass is mechanical, not guesswork. Then
apply the single `best_next_edit` first and re-run QA — fix the highest-impact
problem before polishing minor ones.
