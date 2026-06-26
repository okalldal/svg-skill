# Two judges, separate contexts

One judge is not enough, and the generator must not be the only judge of its own
work. A model reviewing the image it just made inherits its own optimism: it
knows what it *meant*, so it sees intent the viewer can't. Split the review into
two independent passes, each in a **fresh context** that does **not** see the
generator's explanation first.

## 1. SVG engineer judge — *is it built well?*
Reviews structure and maintainability, not taste. Inputs: `final.svg`,
`scene-plan.json`, and the outputs of `validate_svg.py` + `check_richness.py`.

Checks:
- Valid, standalone, unique ids, every `url(#…)`/`href="#…"` resolves.
- Named `<g>` per major planned object; plan ids realized in the SVG.
- A real reusable asset library: `<symbol>`/`<pattern>` defined once and `<use>`d
  with variation, not copy-pasted shapes.
- `<defs>` for gradients/masks/clips; sensible grouping and layer order.
- Element budget spent where it earns its bytes (detail near the focus, not noise).

Verdict feeds the **B/C** decisions (rebuild assets / add detail) and any
mechanical errors block packaging via `qa.json` `ok`.

## 2. Art director judge — *is it good?*
Reviews composition, ambition, beauty, and impact. This judge should receive
**only**:
- `brief.md`
- `scene-plan.json`
- `review-board.png` (the multi-size board — thumbnails, value-only, silhouette)
- the rubric (`visual_quality_rubric.md`) and prompt (`critique_prompt.md`)

It must **not** see the generator's notes, rationale, or "here's what I was going
for" first — that is exactly the optimism to avoid. Run it as the hostile art
director: score the ten categories, apply the passing threshold, and pick the
recompose/rebuild/detail/lighting/polish `decision`.

Its verdict is the `visual_critique` block in `qa.json`, and it gates packaging.

## Why both, and why separated
- The engineer can pass a structurally pristine SVG that is a boring flat icon.
- The art director can love a gorgeous render that ships duplicated path-soup
  nobody can edit.
- A finished artifact needs **both** yes votes. Keeping the art director blind to
  the generator's intent keeps the "would a stranger be impressed?" question
  honest — a stranger won't read your notes either.

## Running them in this skill
You play all roles, but switch hats deliberately and in order: generate → engineer
review (run the validators, fix mechanical/structure issues) → **clear your mental
slate** → art-director review of the board alone. When you can, spawn the
art-director pass as a separate sub-agent given only the four inputs above, so the
separation is real and not just intended.
