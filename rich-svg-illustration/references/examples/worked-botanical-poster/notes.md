# Notes — worked example (botanical poster)

## Composition decisions
- **Focal point:** the magenta bloom is the only saturated warm-cool contrast on
  an otherwise muted green/paper field, sits on the vertical center axis near the
  top third, and is the largest single form — the eye lands there first.
- **Vintage plate feel:** warm aged paper (`#F4EFE3`) with a faint speckle
  `<pattern>`, a double-rule border with corner motifs, serif annotations, and a
  restrained palette (greens + one magenta accent + gold).
- **Single light direction** (upper-left) across petals, leaf gradients, and the
  golden flower center for a coherent engraved look.
- **Annotations support, not clutter:** three latin leader labels (`corolla`,
  `lamina`, `radix`), a title block, and a binomial caption — each connected to a
  real feature.

## Reuse / structure
- One `#petal` path is instanced 18× via `<use transform="rotate(…)">` across a
  back ring (scaled 0.72) and a front ring, giving a full corolla from a single
  definition. One `#leaf` group is reused 4× (mirrored via negative scale).
  Gradients and the speckle pattern are defined once in `<defs>`.
- Every planned object has a stable id (`paper`, `plate-border`, `stem-leaves`,
  `root-system`, `alpine-flower`, `pollinators`, `annotations`).

## Repair pass (what the loop caught)
The first draft passed validation but the visual critique flagged that (a) the
`lamina` leader line pointed into empty space (no leaf at that height on the
right) and (b) the binomial caption slightly collided with the root tendrils.
Pass 2 retargeted all three leader lines to their actual features and shortened
the roots to clear the caption. Re-rendered and re-inspected clean.

## Known trade-offs
- Text renders in the host's serif fallback (resvg has no bundled fonts); the
  layout tolerates minor metric differences. For pixel-exact typography, convert
  the headings to paths.
- The bee is deliberately stylized rather than entomologically precise — it reads
  as "bee" at poster scale, which is the goal.

## Harness results
- `qa.json`: validation + render + inspection pass, 0 warnings.
- Optimization preserves viewBox / ids / `<title>` / `<desc>`.
- Eval `dense_botanical_poster`: passes the objective structure checks.
