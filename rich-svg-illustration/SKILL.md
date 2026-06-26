---
name: rich-svg-illustration
description: Create, critique, validate, render, and refine complex standalone SVG illustrations, diagrams, posters, icons, and visual scenes through a plan-render-inspect-repair loop. Use when the user asks for SVG, vector artwork, editable illustrations, rich code-drawn images, hero graphics, or complex visual compositions.
---

# Rich SVG Illustration

Produce high-quality SVG artwork through a **plan → draft → validate → render →
inspect → repair → optimize → package** loop. Do **not** emit a final SVG from
the first draft. The premise of this skill is that complex visual work gets much
better when you *render it, look at the result, critique it, and iterate* —
rather than writing code once and hoping.

## Core principle
Create *semantic* vector artwork, not a pile of anonymous paths. Every major
visual idea appears in the scene plan **and** as a named `<g>`/element id in the
SVG, so it can be validated, critiqued, and edited.

## One-time setup
The harness needs two small dependency sets. Run once per environment:
```bash
cd <this-skill-dir> && npm install            # @resvg/resvg-js, svgo
pip install -r requirements.txt               # Pillow (for inspection)
```
`validate_svg.py` uses only the Python standard library, so validation works
even before `pip install`.

## Output contract
Create an output folder `artifacts/<short-slug>/` containing:
| file | what |
|------|------|
| `brief.md` | interpreted brief + assumptions you chose |
| `scene-plan.json` | structured plan, written **before** any SVG |
| `draft.svg` | first generated SVG |
| `preview.png` | rendered preview |
| `qa.json` | consolidated validation + inspection (+ your visual critique) |
| `final.svg` | optimized final SVG |
| `final.png` | final rendered preview |
| `notes.md` | composition rationale, trade-offs, edit points |

Three complete reference artifacts show the target output — read the one closest
to the brief:
- `references/examples/worked-toy-railway/` — bright illustrative hero scene
- `references/examples/worked-botanical-poster/` — dense, annotated print poster
- `references/examples/worked-smr-cutaway/` — technical cross-section diagram

## Workflow

**1. Interpret the brief → `brief.md`.**
Infer subject, format, and constraints. Only ask a clarifying question when the
request is genuinely impossible to infer; otherwise choose tasteful defaults and
record them.

**2. Plan → `scene-plan.json`.**
Decide composition *before* drawing. Include canvas/viewBox, focal point, depth
layers, palette, every major object (`id`, `layer`, `bbox`, `visual_goal`,
`svg_strategy`), and `acceptance_criteria`.
→ Schema: `templates/scene-plan.schema.json`. Guide: `references/scene_plan_schema.md`.
→ Composition craft: `references/svg_composition_principles.md`.

**3. Draft → `draft.svg`.**
Start from `templates/base.svg`. Use a standalone `<svg>` with `viewBox`,
`<title>`/`<desc>`, named layer groups (`background`/`midground`/`foreground`/…),
and `<defs>` for reusable gradients, `<symbol>`s, patterns, masks. Give each
planned object its id. No external assets, no `<script>`.
→ Techniques: `references/svg_patterns_and_defs.md`.

**4–6. Validate, render, inspect — one command → `qa.json`.**
```bash
python scripts/qa.py artifacts/<slug>/draft.svg \
  --plan artifacts/<slug>/scene-plan.json \
  --png  artifacts/<slug>/preview.png \
  --out  artifacts/<slug>/qa.json --width 1600
```
This runs `validate_svg.py` (XML/SVG validity, unique ids, no external refs,
broken `url(#…)` refs, plan cross-check, accessibility) → `render_svg.mjs`
(SVG→PNG) → `inspect_png.py` (blank/coverage/color/contrast checks). It exits
non-zero while any **error** remains. (You can also run the three scripts
individually; see "Scripts".)

**7. Visual critique — *look at the PNG*.**
Read `preview.png` and review it as a skeptical art director against
`references/visual_quality_rubric.md`, following `references/critique_prompt.md`.
Append your critique block (`passes`, `major_issues`, `best_next_edit`) into
`qa.json`. This is the step the harness can't do for you and the reason the
skill exists.

**8. Repair loop (usually 2–5 passes).**
Fix the first concrete failure before inventing new artistic changes: address
`qa.json` errors, then the single `best_next_edit`, then warnings. Revise the
SVG, re-run step 4–6, re-critique. Stop when all rubric gates pass and remaining
changes are purely subjective.

**9. Optimize & package → `final.svg`, `final.png`, manifest.**
```bash
node   scripts/optimize_svg.mjs artifacts/<slug>/draft.svg artifacts/<slug>/final.svg
node   scripts/render_svg.mjs   artifacts/<slug>/final.svg  artifacts/<slug>/final.png --width 1200
python scripts/package_artifact.py artifacts/<slug>
```
Optimization preserves viewBox, ids, and `<title>`/`<desc>`. `package_artifact`
fails if any required deliverable is missing or empty.

## Optional: parallel concepts (for open-ended briefs)
When the direction is wide open, explore before committing:
1. Write 3–5 distinct `scene-plan.json`s.
2. Produce a quick rough `draft.svg` for each and render small previews.
3. Build a contact sheet and pick the strongest direction:
   ```bash
   python scripts/make_contact_sheet.py artifacts/<slug>/contact-sheet.png \
     a.png b.png c.png --labels "Concept A,Concept B,Concept C"
   ```
4. Refine **only** the winner through the full loop above.

## Visual quality bar
The final SVG should look *intentionally designed*: a clear focal point, readable
silhouette, coherent limited palette, real depth, local detail where it counts,
and named editable structure. Avoid generic clip-art, decorative clutter, muddy
filter stacks, and inconsistent lighting. Full rubric:
`references/visual_quality_rubric.md`.

## Accessibility (required for `final.svg`)
Every final SVG includes a short `<title>` and a useful `<desc>`, with
`role="img"` + `aria-labelledby`. Decorative groups may use `aria-hidden="true"`.
→ `references/accessibility.md`.

## Hard rules (validator enforces)
- Standalone: no `http(s)://` refs, no external `<image>`/fonts/CSS, no `@import`.
- No `<script>`. Unique ids. Every `url(#id)`/`href="#id"` resolves.
- Root has a valid `viewBox`. Final art has `<title>` + `<desc>`.

## Scripts
| script | purpose |
|--------|---------|
| `scripts/qa.py` | one-shot validate→render→inspect into `qa.json` |
| `scripts/validate_svg.py` | XML/SVG validity, ids, external refs, plan cross-check |
| `scripts/render_svg.mjs` | SVG → PNG (resvg, no browser/system deps) |
| `scripts/inspect_png.py` | blank/coverage/color/contrast metrics |
| `scripts/optimize_svg.mjs` | SVGO, preserving viewBox/ids/title/desc |
| `scripts/make_contact_sheet.py` | tile concept previews for selection |
| `scripts/package_artifact.py` | verify deliverables, write `manifest.json` |

All scripts print JSON to stdout and exit non-zero on failure, so each step
feeds the repair loop directly.
