# The scene plan contract

The single most important habit in this skill: **plan before you draw.** Write
`scene-plan.json` first. It is a semantic scaffold that keeps the SVG coherent
and gives the validator something concrete to check the artwork against.

The machine-readable schema is `templates/scene-plan.schema.json`. This file
explains the intent of each section.

## Why plan first
Asking a model to emit a large SVG in one shot produces tangled, anonymous
paths. Forcing a structured plan first means:
- the composition is decided deliberately (focal point, depth, palette);
- every major object gets a stable `id`, so the validator can confirm the SVG
  actually contains what was planned (`--plan` cross-check);
- repairs target named objects instead of hunting through path soup.

## Sections
- **canvas** — `width`, `height`, `viewBox`, optional `aspect`. Pick a viewBox
  large enough for detail (e.g. `0 0 1600 1200`).
- **intent** — `subject`, `mood`, `audience`, `style`. The "why" that guides
  taste calls.
- **composition** — `focal_point`, `camera`, and `depth_layers` (back-to-front
  layer names that become your `<g>` ids).
- **palette** — named swatches as hex arrays. Keep dominant colors few and
  accents fewer.
- **objects** — the heart of the contract. Each has:
  - `id` — **must** match a group/element id in the SVG.
  - `layer` — which depth layer it belongs to.
  - `bbox` — approximate `[x, y, w, h]` in viewBox units (placement sanity).
  - `visual_goal` — what success looks like for this object.
  - `svg_strategy` — which primitives/defs will realize it.
- **acceptance_criteria** — concrete, checkable conditions drawn from the brief.
  These are what you grade the final image against.

## Richer fields for ambitious images
A plan of "objects with bboxes" produces a flat icon. To brief a *scene*, give the
model more handles (all optional, but premium hero work should use them):
- **composition** also takes `horizon_line`, `vanishing_points` (`[[x,y],…]`),
  `value_plan` (where the lights/darks sit), `silhouette_test` (what must read as a
  black shape), and `thumbnail_plan` (how it survives at 96–240px). Aim for **5+**
  `depth_layers` and a `camera` that isn't flat front elevation unless the brief
  demands it.
- **style** — pick a `pack` from `references/styles/*.md` and pin `shape_language`,
  `line_policy`, `texture_policy`, and a `lighting` object (`direction`,
  `shadow_color`, `highlight_color`). One consistent light beats per-object guessing.
- **detail_budget** — `focal_objects` / `midground` / `background` set to
  low/medium/high so detail concentrates near the focus, plus
  `minimum_story_details` (tiny narrative bits to include).
- **asset_library** — the `<symbol>`/`<pattern>` ids you'll define once and `<use>`
  with variation (windows, trees, people, rivets, leaves). This is what makes a
  scene feel dense and intentional instead of copy-pasted. `check_richness.py`
  looks for real reuse.
- **review_gates** — `thumbnail_px`, `minimum_visual_score` (default 8.5), and
  `must_recompose_below` (composition/focal/silhouette/depth score that triggers a
  full recompose rather than a detail patch).

The premium worked example
(`references/examples/premium/toy-railway-diorama/scene-plan.json`) uses all of
these — read it as the target shape.

## Example (abbreviated)
```json
{
  "canvas": { "width": 1600, "height": 1200, "viewBox": "0 0 1600 1200" },
  "intent": { "subject": "toy railway city", "mood": "bright miniature",
              "audience": "blog hero", "style": "flat with soft shading" },
  "composition": { "focal_point": "red toy train crossing a bridge",
                   "camera": "front elevation",
                   "depth_layers": ["sky", "skyline", "water", "bridge", "train"] },
  "palette": { "primary": ["#D62828", "#2A6FDB", "#F9C74F"],
               "accent":  ["#43AA8B"] },
  "objects": [
    { "id": "red-toy-train", "layer": "train", "bbox": [520, 680, 410, 130],
      "visual_goal": "instantly readable 4-carriage toy train",
      "svg_strategy": "rounded-rect bodies, circle wheels, <use> windows" }
  ],
  "acceptance_criteria": [
    "standalone valid SVG, no external assets",
    "train is the obvious focal point",
    "clear sky/skyline/water/foreground separation",
    "recognizable at 240px wide"
  ]
}
```

Validate the plan against the schema mentally (or with any JSON-Schema tool)
before drawing, then keep it in sync: if you change the artwork's structure,
update the plan's `objects` so the `--plan` cross-check stays meaningful.
