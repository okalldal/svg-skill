# svg-skill

An [Agent Skill](https://code.claude.com/docs) for producing **rich, high-quality
SVG illustrations** — plus the deterministic **execution harness** that makes
them good.

The insight: a better prompt alone doesn't produce great SVG. What works is a
*skill* (a repeatable creative workflow the agent follows) backed by a *harness*
(validators, a renderer, automated image checks, and a repair loop) so the agent
can **render → inspect → critique → iterate** instead of emitting code once and
hoping.

It's a **search-and-selection art-direction harness**, not a one-shot generator,
and it enforces two separate bars: *technically drawable* (the validators) and
*actually good* (a mandatory hostile-art-director **`visual_critique`** that gates
packaging). A valid, tidy, nonblank SVG is the floor, not the goal.

## The skill: [`rich-svg-illustration/`](rich-svg-illustration/)

```
brief → style pack → concept tournament → winner → rich scene plan
      → build in passes (composition→structure→assets→detail→lighting→polish)
      → validate → render → inspect → richness → review board
      → hostile-art-director critique → recompose-or-repair loop
      → optimize → packaged artifact (only if the visual critique passes)
```

Read [`rich-svg-illustration/SKILL.md`](rich-svg-illustration/SKILL.md) for the
full workflow. Highlights:

- **Plan before drawing.** The agent writes a structured `scene-plan.json`
  (canvas, focal point, depth layers, palette, named objects, acceptance
  criteria) before any SVG. This is the contract the validators check against.
- **Deterministic harness** (`rich-svg-illustration/scripts/`):
  | script | does |
  |--------|------|
  | `validate_svg.py` | XML/SVG validity, unique ids, no external refs, broken `url(#…)` refs, plan cross-check, a11y |
  | `render_svg.mjs` | SVG → PNG via `@resvg/resvg-js` (no browser/system deps) |
  | `inspect_png.py` | blank / coverage / color-variety / contrast checks |
  | `check_richness.py` | rich-hero vs flat-icon: named groups, asset reuse, depth layers, shape hierarchy, value range |
  | `render_review_board.py` | multi-size board: 96/240/768px + value-only + silhouette + edge map |
  | `qa.py` | one-shot validate → render → inspect (+ `--richness`) into `qa.json` |
  | `optimize_svg.mjs` | SVGO, preserving viewBox / ids / `<title>` / `<desc>` |
  | `make_contact_sheet.py` | tile concept previews for the tournament |
  | `package_artifact.py` | verify deliverables **+ mandatory visual-critique gate**, write a manifest |
- **Mandatory visual critique.** The agent reviews the *review board* as a hostile
  art director, scoring ten 0–10 categories; `package_artifact.py` re-derives the
  verdict and **refuses to package** below `overall_score 8.5` (or any category
  below 7.5). The step a text-only model can't do for itself, made a hard gate.
- **Concept tournament + staged passes.** Open-ended briefs fan out 5–8 concepts,
  judge a contact sheet, then build the winner in composition→structure→asset→
  detail→lighting→polish passes — with a *recompose-don't-repair* rule so a weak
  composition isn't polished to death.
- **References & templates** — six genre **style packs**, separate art-director /
  SVG-engineer **judges**, the scoring rubric, composition + defs/reuse technique,
  accessibility, and a rich JSON-Schema'd scene plan (camera, value plan, lighting,
  detail budget, asset library, review gates).
- **Worked examples, two tiers:**
  - **Premium target** —
    [toy-railway-diorama](rich-svg-illustration/references/examples/premium/toy-railway-diorama/):
    a dense, layered, cinematic hero (54 named groups, a 270-instance asset
    library, 9 depth layers) with a concept tournament, an iterated
    `critique-history.json`, a review board, and a passing **8.6** `visual_critique`.
  - **Smoke / baseline** (mechanical references, *not* the ambition level):
    [toy-railway](rich-svg-illustration/references/examples/worked-toy-railway/),
    [botanical-poster](rich-svg-illustration/references/examples/worked-botanical-poster/),
    [smr-cutaway](rich-svg-illustration/references/examples/worked-smr-cutaway/).
- **Evals** ([`rich-svg-illustration/evals/`](rich-svg-illustration/evals/)) in two
  tiers: `smoke` cases grade the mechanical harness; `premium` cases reject
  simple-but-valid images, requiring the tournament, review board, critique
  history, structural richness, and a passing visual critique.

## Setup

```bash
cd rich-svg-illustration
npm install                      # @resvg/resvg-js, svgo
pip install -r requirements.txt  # Pillow (for image inspection)
```

`validate_svg.py` is pure standard library, so validation works even before the
installs.

## Quick demo

```bash
cd rich-svg-illustration

# Premium target: the full quality gate, end to end (25/25)
PX=references/examples/premium/toy-railway-diorama
python scripts/check_richness.py $PX/final.svg --plan $PX/scene-plan.json --png $PX/final.png
python scripts/package_artifact.py $PX                      # COMPLETE (visual_critique passes 8.6)
python evals/grade_artifact.py --case premium_toy_railway --artifact $PX   # 25/25

# Smoke / baseline: the mechanical harness only (12/12)
EX=references/examples/worked-toy-railway
python scripts/qa.py $EX/final.svg --plan $EX/scene-plan.json \
  --png /tmp/preview.png --out /tmp/qa.json --width 1600 --richness
python evals/grade_artifact.py --case complex_toy_city --artifact $EX      # 12/12
```

The premium render lives at
`rich-svg-illustration/references/examples/premium/toy-railway-diorama/final.png`
(and its multi-size `review-board.png`).

## Using the skill

Place `rich-svg-illustration/` where your agent runtime discovers skills (e.g. a
Claude Code skills directory or your project repo). The format —
`SKILL.md` + `scripts/` + `references/` + `templates/` — follows the Agent Skills
standard and is portable across compatible runtimes. Then just ask for vector
artwork; the skill drives the plan → render → critique → repair loop and leaves a
complete artifact folder behind.
