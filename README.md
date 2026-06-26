# svg-skill

An [Agent Skill](https://code.claude.com/docs) for producing **rich, high-quality
SVG illustrations** — plus the deterministic **execution harness** that makes
them good.

The insight: a better prompt alone doesn't produce great SVG. What works is a
*skill* (a repeatable creative workflow the agent follows) backed by a *harness*
(validators, a renderer, automated image checks, and a repair loop) so the agent
can **render → inspect → critique → iterate** instead of emitting code once and
hoping.

## The skill: [`rich-svg-illustration/`](rich-svg-illustration/)

```
User brief → scene plan → SVG draft → validate → render → inspect
          → visual critique → repair loop → optimize → packaged artifact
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
  | `qa.py` | one-shot validate → render → inspect into `qa.json` |
  | `optimize_svg.mjs` | SVGO, preserving viewBox / ids / `<title>` / `<desc>` |
  | `make_contact_sheet.py` | tile concept previews for selection |
  | `package_artifact.py` | verify deliverables, write a manifest |
- **Visual critique step.** After rendering, the agent *looks at the PNG* and
  reviews it against a rubric — the step a text-only model can't do for itself.
- **References & templates** for composition, defs/reuse technique, the quality
  rubric, accessibility, and a JSON-Schema'd scene plan.
- **Three worked golden examples** — complete, passing artifacts spanning the
  range of work the skill targets:
  [toy-railway](rich-svg-illustration/references/examples/worked-toy-railway/)
  (illustrative hero),
  [botanical-poster](rich-svg-illustration/references/examples/worked-botanical-poster/)
  (dense annotated print), and
  [smr-cutaway](rich-svg-illustration/references/examples/worked-smr-cutaway/)
  (technical cross-section).
- **Evals** ([`rich-svg-illustration/evals/`](rich-svg-illustration/evals/))
  that grade produced artifacts on objective structure/process goals.

## Setup

```bash
cd rich-svg-illustration
npm install                      # @resvg/resvg-js, svgo
pip install -r requirements.txt  # Pillow (for image inspection)
```

`validate_svg.py` is pure standard library, so validation works even before the
installs.

## Quick demo (the bundled example)

```bash
cd rich-svg-illustration
EX=references/examples/worked-toy-railway
python scripts/qa.py $EX/final.svg --plan $EX/scene-plan.json \
  --png /tmp/preview.png --out /tmp/qa.json --width 1600
python evals/grade_artifact.py --case complex_toy_city --artifact $EX   # 12/12
```

The rendered result lives at
`rich-svg-illustration/references/examples/worked-toy-railway/final.png`.

## Using the skill

Place `rich-svg-illustration/` where your agent runtime discovers skills (e.g. a
Claude Code skills directory or your project repo). The format —
`SKILL.md` + `scripts/` + `references/` + `templates/` — follows the Agent Skills
standard and is portable across compatible runtimes. Then just ask for vector
artwork; the skill drives the plan → render → critique → repair loop and leaves a
complete artifact folder behind.
