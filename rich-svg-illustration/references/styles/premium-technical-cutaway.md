# Premium Technical Cutaway

A magazine-grade exploded/sectioned diagram that slices a machine, building, or device open to reveal its internals with engineering precision and editorial polish.

## When to use
- "How it works" hero art: engines, batteries, satellites, submarines, espresso machines, buildings.
- Briefs asking for "cutaway," "exploded view," "X-ray," "annotated," "blueprint-but-beautiful."
- When the value is *legible internal structure* plus a premium, designed finish (not a flat schematic).
- Product showcase where you must show layers/components and their relationships.

## Composition defaults
- Subject is the hero, placed slightly off-center (x ≈ 0.45) with breathing room on the annotation side (usually right).
- Focal strategy: the **cut plane** is the star — the sliced face gets the most contrast, color, and detail; everything else recedes.
- Layout grid: an invisible **annotation column** on one side; callout leader lines align to a tidy vertical baseline grid.
- Asymmetry: cut/peel the structure open on one side so the eye reads outer skin → inner layers → core in a single sweep.

## Camera & perspective defaults
- Two valid modes: **3/4 isometric/axonometric** (parallel projection, no convergence — best for exploded views) or **gentle 2-point perspective** (subtle, lens ~85mm feel — best for single cutaways).
- Default to axonometric at ~30° for exploded parts so components stack readably along a single explosion axis.
- Horizon implied, not drawn. Keep one consistent projection across ALL parts — mismatched angles destroy the premium read.
- For exploded views, separate components along a clear axis with dashed **assembly guide lines** connecting each part to its home position.

## Lighting & value defaults
- Soft, broad key from upper-left; this is a *studio* light, not dramatic — even, product-photography quality.
- The **cut face** is brightest and most saturated; outer surfaces get gentle gradient shading to show curvature.
- Use thin specular highlights along edges of metal/glass; subtle ambient occlusion in recesses and seams.
- Inner cavities are darker and cooler, giving depth; never leave internal voids as flat single-color fills.
- Cast a single soft contact shadow under the whole assembly to ground it; avoid busy multi-shadow clutter.

## Palette strategy
- Restrained neutral hull + **functional color coding** for systems (e.g. red = power, blue = coolant, amber = fuel). Color carries meaning here.
- One signature accent for the brand/hero material; keep the rest desaturated so callouts pop.

Example palette A — "Studio engineering"
- Background `#EEF1F4`, hull `#C2CAD2`, hull shadow `#8A94A0`, cut-face metal `#D9DEE4`, copper coil `#C77B3B`, coolant blue `#3E7CB1`, power red `#C5443B`, leader lines `#4A4A4A`, label text `#1F2933`.

Example palette B — "Blueprint premium"
- Deep paper `#102A43`, line cyan `#5BC0EB`, fill panels `#1C3A5E`, warm accent `#F0A202`, glass `#9FD8E6` at 40% alpha, annotation white `#F5F7FA`.

## Shape language
- Lines: **deliberate weight hierarchy** — thick (2px) outer silhouette, medium (1px) part edges, thin (0.5px) internal detail, dashed for hidden/assembly lines.
- Corners: precise; real fillets where parts are cast, crisp chamfers where machined. Consistency signals craft.
- Motif vocabulary: bolts, threads, ribs, fins, gaskets, coils, circuit traces, hatching on cut surfaces, fasteners, gauges.
- **Section hatching** (thin 45° lines) on every cut face is a genre signature — it instantly reads as "engineering."

## Required motifs
- A clean **cut plane / peeled skin** revealing at least 3 nested internal layers.
- **Section hatching** on all sliced solid faces.
- A **callout/leader-line system** with numbered or labeled annotations on an aligned column.
- **Color-coded systems** that a reader can trace through the assembly.
- A **scale or key element** (a hand, ruler, or 1m bar) for size, plus a small legend.
- At least one **transparent material** (glass/coolant) showing parts behind it.
- Consistent projection + single light direction across every component.

## Example object inventory
Background (clean stage):
- `bg-studio-gradient`, `bg-contact-shadow`, `bg-baseline-grid` (faint), `bg-vignette`

Midground (the assembly):
- `mid-outer-hull`, `mid-cut-plane`, `mid-section-hatch-layer`, `mid-frame-ribs`, `mid-core-component`, `mid-coil-assembly`, `mid-piston-set`, `mid-coolant-channels`, `mid-circuit-board`, `mid-fasteners-set`, `mid-bearing`, `mid-glass-cover`, `mid-fan-blades`

Foreground (exploded/peeled parts):
- `fg-exploded-cover`, `fg-exploded-gasket`, `fg-exploded-fastener`, `fg-cutaway-flap`

Overlay (annotation system):
- `ov-leader-lines`, `ov-callout-numbers`, `ov-labels-column`, `ov-legend-systems`, `ov-scale-bar`, `ov-assembly-guide-dashes`, `ov-detail-zoom-inset`

## Minimum detail expectations
- 30+ named groups; 4+ depth/assembly layers (outer skin / structure / functional core / annotation).
- 8+ labeled callouts on an aligned annotation column; numbers/text legible at thumbnail scale.
- A reusable **symbol library**: bolt, rivet, hatch-pattern tile, gauge — instanced consistently.
- 3+ color-coded systems traceable end-to-end.
- At least 2 distinct material treatments (metal + glass/transparent) with correct rendering.
- One **detail zoom inset** magnifying a small mechanism (a genuine premium touch).

## Common failure modes
- **Flat schematic with no shading** → looks like a free SVG icon set. Fix: gradient curvature shading + AO + edge highlights.
- **Mismatched projection** between parts → amateur. Fix: lock one axonometric angle / one VP setup globally.
- **Callouts crossing each other** in a tangle → unreadable. Fix: align leaders to a column, no crossing leader lines.
- **No section hatching** on cut faces → the cut doesn't read as solid material. Fix: 45° hatch on every sliced solid.
- **Uniform line weight** → no hierarchy, looks traced. Fix: 4-tier line-weight system (silhouette/part/detail/hidden).
- **Color used decoratively** instead of as a system → confusing. Fix: assign each hue to a function and a legend entry.
- **Hollow black internal voids** → cheap. Fix: render interior surfaces with cool shading and visible inner parts.
