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

## Two bars: drawable vs. good
A passing mechanical harness means the file is **technically drawable**. It does
**not** mean the image is good. This skill exists to clear the *second* bar: an
explicit **`visual_critique`** in `qa.json` must sign off, and
`package_artifact.py` **refuses to package** without it. Don't optimize for
"valid, tidy, nonblank SVG" — optimize for "would this impress a skeptic?"

## Output contract
Create an output folder `artifacts/<short-slug>/` containing:
| file | what |
|------|------|
| `brief.md` | interpreted brief + assumptions you chose |
| `scene-plan.json` | structured plan, written **before** any SVG |
| `concepts/contact-sheet.png` | tournament of rough concepts (required for open-ended briefs) |
| `draft.svg` | working SVG through the passes |
| `preview.png` | rendered preview |
| `review-board.png` | multi-size board (96/240/768 + value + silhouette) you critique |
| `qa.json` | validation + inspection + richness + your **`visual_critique`** block |
| `critique-history.json` | one entry per pass: scores, decision, edits (proof you iterated) |
| `final.svg` | optimized final SVG |
| `final.png` | final rendered preview |
| `notes.md` | composition rationale, trade-offs, edit points |

Examples come in two tiers — read the one closest to the brief:
- **Premium (the quality target):**
  `references/examples/premium/toy-railway-diorama/` — a dense, layered, cinematic
  hero built through a concept tournament + composition→structure→asset→detail→
  lighting→polish passes, with a passing 8.6 `visual_critique`. **Aim here.**
- **Smoke / baseline (mechanical references only):**
  `worked-toy-railway/`, `worked-botanical-poster/`, `worked-smr-cutaway/` show a
  clean, valid ~100-element illustration. They prove the harness; they are **not**
  the ambition level. Do not mistake smoke-test tidiness for the target.

## Workflow

This is a **search-and-selection** workflow, not one-shot generation. Showcase
images come from exploring directions, killing the weak ones, then building the
winner in disciplined passes.

**1. Interpret the brief → `brief.md`.**
Infer subject, format, constraints. Pick a **style pack** from
`references/styles/` and record it. Only ask a clarifying question when the
request is genuinely impossible to infer; otherwise choose tasteful defaults.

**2. Concept tournament → `concepts/contact-sheet.png` (REQUIRED for open-ended
briefs).** Single-shot almost never matches a showcase image. Explore first:
1. Write **5–8** distinct one-paragraph concepts / rough `scene-plan`s.
2. Produce a quick rough thumbnail SVG for each, render small.
3. Contact-sheet them and have the **art-director judge** pick the top 2:
   ```bash
   python scripts/make_contact_sheet.py artifacts/<slug>/concepts/contact-sheet.png \
     a.png b.png c.png --labels "A,B,C"
   ```
4. Refine the top 2, render a second contact sheet, pick the **winner**. Carry
   only the winner forward. (Skip the tournament only for tightly-specified
   briefs where the composition is already dictated.)

**3. Plan the winner → `scene-plan.json`.**
Decide composition *before* detailing. Use the **rich** schema: canvas, focal
point, `camera` (not flat front elevation unless asked), **5+ `depth_layers`**,
`value_plan`, `silhouette_test`, `thumbnail_plan`, a `style` block (light
direction + shadow/highlight), `detail_budget`, an `asset_library`, and
`review_gates`. Every major object gets `id`/`layer`/`bbox`/`visual_goal`/
`svg_strategy`.
→ Schema: `templates/scene-plan.schema.json`. Guide: `references/scene_plan_schema.md`.
→ Composition craft: `references/svg_composition_principles.md`. Style: `references/styles/<pack>.md`.

**4. Build in PASSES → `draft.svg` (do not detail a weak composition).**
LLMs prematurely detail weak compositions, then repair loops polish the wrong
thing. Force separation; render and glance between passes:
1. **Composition** — only large shapes, camera, silhouette, focal point.
2. **Structure** — major objects, perspective, depth layers, named grouping.
3. **Asset library** — define reusable `<symbol>`/`<pattern>`s (windows, trees,
   wheels, people, leaves, bolts) in `<defs>`.
4. **Detail** — populate with repeated-but-varied `<use>` detail, concentrated
   near the focal point.
5. **Lighting/value** — one light direction, grouped values, cast shadows,
   atmospheric depth.
6. **Polish** — small-size readability, stray artifacts, balance, SVG cleanup.
Start from `templates/base.svg`. Standalone `<svg>` with `viewBox`,
`<title>`/`<desc>`, named layer groups, `<defs>`. No external assets, no `<script>`.
→ Techniques: `references/svg_patterns_and_defs.md`.

**5. Validate, render, inspect, richness — one command → `qa.json`.**
```bash
python scripts/qa.py artifacts/<slug>/draft.svg \
  --plan artifacts/<slug>/scene-plan.json \
  --png  artifacts/<slug>/preview.png \
  --out  artifacts/<slug>/qa.json --width 1600 --richness
```
Runs `validate_svg.py` → `render_svg.mjs` → `inspect_png.py` → (`--richness`)
`check_richness.py`. The richness check flags the most common failure — *a clean
flat icon where a rich hero was asked for* — by counting named groups, reused
assets, depth layers, shape hierarchy and value range. Exits non-zero on any
**error**.

**6. Build the review board → `review-board.png`.**
```bash
python scripts/render_review_board.py artifacts/<slug>/draft.svg \
  --out artifacts/<slug>/review-board.png --width 1400 \
  --prev artifacts/<slug>/prev.png   # optional: last iteration for comparison
```
This gives you 96/240/768px thumbnails, a value-only pass, a silhouette pass and
an edge/detail map. **Critique this board, not a single full render.**

**7. Visual critique — hostile art director.**
Read `review-board.png` and score it as a **hostile art director** deciding if it
can headline a capability-review video — following `references/critique_prompt.md`
and `references/visual_quality_rubric.md`. Use a **separate judge context**
(`references/judges.md`): the art-director pass sees only brief + plan + board, not
your own optimistic explanation. Append the **`visual_critique`** block (ten 0–10
scores, `major_issues`, `decision` A–E, `best_next_edit`) into `qa.json`. Passing
requires `overall_score ≥ 8.5`, **no** category below 7.5, no major issues, and
`decision == "E"`. "Nice but generic" is ~7 — it does **not** pass.

**8. Repair loop — recompose, don't just repair.**
First clear `qa.json` mechanical errors. Then act on the critique's **`decision`**:
- **A** (composition / focal / silhouette / depth below 7): **recompose from
  scratch** — a new composition draft from the same brief. Do **not** add windows,
  grass, or sparkles to a broken composition.
- **B** rebuild assets · **C** add detail · **D** fix lighting/value · **E** polish.
Append a `critique-history.json` entry each pass (scores, decision, edits) so the
iteration is real, not pretended. Usually 3–6 passes.

**9. Optimize & package → `final.svg`, `final.png`, manifest.**
```bash
node   scripts/optimize_svg.mjs artifacts/<slug>/draft.svg artifacts/<slug>/final.svg
node   scripts/render_svg.mjs   artifacts/<slug>/final.svg  artifacts/<slug>/final.png --width 1200
python scripts/render_review_board.py artifacts/<slug>/final.svg --out artifacts/<slug>/review-board.png
python scripts/package_artifact.py artifacts/<slug>
```
Optimization preserves viewBox, ids, and `<title>`/`<desc>`. **`package_artifact`
fails unless every deliverable exists AND `qa.json` carries a passing
`visual_critique`** (it re-derives the verdict from your scores — a self-reported
`passes: true` over weak numbers is rejected). Use `--no-require-visual` only for
throwaway previews, never a deliverable.

## Visual quality bar
The final SVG should look *intentionally designed* and **ambitious**: original
concept, cinematic composition, clear focal point, readable silhouette, real
depth/perspective, dense-but-controlled local detail, a reusable bespoke asset
library, coherent limited palette, one consistent light, and named editable
structure — legible all the way down to a 96px thumbnail. Avoid generic clip-art,
flat front elevation, decorative clutter, muddy filter stacks, and inconsistent
lighting. Pick a genre cheat-sheet from `references/styles/` and hold the line at
`overall_score ≥ 8.5`. Full rubric: `references/visual_quality_rubric.md`.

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
| `scripts/qa.py` | one-shot validate→render→inspect (+`--richness`) into `qa.json` |
| `scripts/validate_svg.py` | XML/SVG validity, ids, external refs, plan cross-check |
| `scripts/render_svg.mjs` | SVG → PNG (resvg, no browser/system deps) |
| `scripts/inspect_png.py` | blank/coverage/color/contrast metrics |
| `scripts/check_richness.py` | rich-hero vs flat-icon: groups, reuse, depth, hierarchy, value |
| `scripts/render_review_board.py` | multi-size board (96/240/768 + value + silhouette + edges) |
| `scripts/optimize_svg.mjs` | SVGO, preserving viewBox/ids/title/desc |
| `scripts/make_contact_sheet.py` | tile concept previews for the tournament |
| `scripts/package_artifact.py` | verify deliverables **+ visual-critique gate**, write `manifest.json` |

All scripts print JSON to stdout and exit non-zero on failure, so each step
feeds the repair loop directly.

## References
| file | what |
|------|------|
| `references/critique_prompt.md` | hostile-art-director scoring + decision routing |
| `references/visual_quality_rubric.md` | the 0–10 bar + recompose-don't-repair gate |
| `references/judges.md` | separate art-director vs SVG-engineer judge contexts |
| `references/styles/*.md` | genre cheat-sheets (diorama, cutaway, map, isometric, poster, dashboard) |
| `references/scene_plan_schema.md` | the plan contract incl. the rich fields |
| `references/svg_composition_principles.md`, `references/svg_patterns_and_defs.md` | craft + technique |
