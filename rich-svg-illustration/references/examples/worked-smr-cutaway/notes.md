# Notes — worked example (SMR cutaway)

## Composition decisions
- **Focal point:** the reactor core is the only warm element (orange/red fuel
  rods over a `core-glow` radial gradient) in an otherwise cool steel palette,
  and it sits at the base where the cross-section "bottoms out" — the eye is
  drawn straight to it.
- **Cutaway convention:** the containment wall uses a 45° `<pattern>` hatch over
  a steel gradient to read as *cut material*, with an open light cavity inside;
  the pressure vessel nests inside it with its own lighter cavity. This gives the
  layered "containment ▸ pressure vessel ▸ internals" topology the brief asked
  for.
- **Correct flow topology:** hot coolant rises up the central riser (red
  up-arrows), cold returns down the annulus past the steam-generator coils (blue
  down-arrows) — stylized but directionally accurate for an integral PWR.
- **Label discipline:** all component labels share a right-hand rail with short
  leader lines, each ending in a dot *on* its component; a title block sits top-
  left and a coolant legend bottom-left.

## Reuse / structure
- Steel/vessel gradients, the `core-glow`, and the `hatch`/`grid` patterns are
  defined once in `<defs>`. The steam generator is two columns of stacked coil
  ellipses; fuel rods are repeated bars.
- Every planned object is its own named group with the plan id
  (`containment-vessel`, `pressure-vessel`, `reactor-core`, `steam-generator`,
  `pressurizer`, `control-rods`, `coolant-flow`, `annotations`).

## Repair pass (what the loop caught)
The first draft validated cleanly but the rendered preview revealed three
problems the SVG source alone wouldn't show: (1) the "Control-rod drives" label
collided with the subtitle, (2) the center control rod was painted *over* the red
riser arrows (coolant-flow was drawn first, behind everything), and (3) the rods
overran the core, crossing the focal point. Pass 2 moved that label to the right
rail, re-ordered `coolant-flow` to draw last, and stopped the rods above the core
(also reading as partially-withdrawn rods). Re-rendered clean.

## Known trade-offs
- Geometry is schematic, not engineering-accurate: proportions and coil counts
  are chosen for legibility at hero/thumbnail size.
- Labels use the host sans-serif fallback (resvg ships no fonts); convert to
  paths if exact typography is required.

## Harness results
- `qa.json`: validation + render + inspection pass, 0 warnings.
- Eval `technical_cutaway`: passes the objective structure checks.
