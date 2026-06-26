# Dense Editorial Map

A hand-illustrated pictorial map — the kind in a premium travel magazine or fantasy endpaper — packed with tiny landmarks, labels, and a designed cartouche, where information density *is* the delight.

## When to use
- "Map of X" hero art: a campus, festival grounds, a fantasy realm, a city neighborhood, a process-as-journey.
- Briefs asking for "pictorial map," "treasure map," "illustrated guide," "you-are-here," "endpaper."
- When the goal is a browsable, dense world the viewer scans for minutes, not a one-glance graphic.
- Wayfinding or "tour" content where places and routes matter.

## Composition defaults
- Bird's-eye **oblique** (not flat top-down): tilt the ground plane so buildings show their roofs *and* a sliver of facade — pictorial, not GIS.
- Focal strategy: a hero landmark anchors the composition (off-center, ~thirds); a clear **route/path system** organizes everything else.
- Layout grid: fill the **whole frame** edge-to-edge; reserve corners for cartouche, legend, compass, and a decorative border.
- Asymmetry: vary land vs. water/sky mass; never a centered, evenly-tiled grid of identical blocks.

## Camera & perspective defaults
- Viewpoint: high oblique bird's-eye, ~50–60° downtilt — high enough to see layout, low enough for charming little buildings.
- Projection: **forced/illustrative perspective**, not strict — buildings can each be drawn in friendly local axonometric (front-left light, ~30°) while the ground reads as a tilted plane.
- Horizon high or off-frame; a faint distant edge with smaller, fainter elements implies far-away terrain.
- Roads/rivers curve and taper toward the back to fake depth.

## Lighting & value defaults
- Even, illustrative daylight; consistent soft shadow direction (lower-right) so the map reads as one cohesive drawing.
- Each little building gets a **simple two-tone** (lit roof + shaded wall) — that's enough to make hundreds of them feel dimensional.
- Subtle global value gradient (e.g. lighter center, slightly deeper edges) to focus the eye; vignette the border.
- Water gets a light shimmer/ripple texture; parks/forests get a soft canopy texture — no flat fills on large zones.

## Palette strategy
- Warm "aged paper" or soft pastel base; a small, repeating palette of zone colors (water, parkland, sand, built-up) keeps 200 elements coherent.
- One or two saturated accents reserved for the hero landmark and the route line.

Example palette A — "Aged travel map"
- Paper `#F3E7CE`, ink line `#5B4A35`, water `#9CC3C9`, parkland `#A7BD7E`, sand `#E4CFA0`, roofs `#C46A4B`, route red `#C0392B`, hero gold `#E0A422`, shadow `#8A7656`.

Example palette B — "Soft pastel city guide"
- Background `#FBF3EC`, streets `#E9DDCD`, water `#A8D0DB`, greens `#BFD8A0`, building pink `#E8B4A0`, building teal `#7FB0A8`, route `#E06C5A`, label ink `#3E3A36`.

## Shape language
- Lines: confident hand-drawn ink outline (1–1.5px) with slight weight variation; keep it on buildings/landmarks, lighter or none on terrain.
- Corners: friendly, slightly irregular — a touch of hand-wobble beats sterile geometry.
- Motif vocabulary: little gabled houses, domes, towers, trees (several species), bridges, boats, market tents, fences, animals, monuments, tiny figures.
- Repeated **icon tiles** (a tree, a house, a wave) instanced with variation build density cheaply.

## Required motifs
- A **route/path network** (roads, trails, river) that knits the map together and leads to the hero landmark.
- A **compass rose** and a **scale bar**.
- A designed **cartouche/title banner** and a **legend/key** with at least 4 entries.
- **Labeled places** — at least 12 named landmarks with hand-set-feeling labels.
- A **decorative border** framing the whole map.
- **Tiny story vignettes** scattered in (a parade, a fisherman, grazing sheep) — at least 8.
- Edge-to-edge fill: no large empty zones.

## Example object inventory
Background (terrain base):
- `bg-paper-texture`, `bg-water-body`, `bg-coastline`, `bg-parkland`, `bg-forest-canopy`, `bg-distant-hills`, `bg-grid-fields`

Midground (the map content):
- `mid-route-network`, `mid-river`, `mid-bridge-set`, `mid-hero-landmark`, `mid-cathedral`, `mid-market-square`, `mid-house-cluster-A`, `mid-house-cluster-B`, `mid-harbor-docks`, `mid-train-station`, `mid-park-bandstand`, `mid-tree-symbols`, `mid-boats`, `mid-windmill`

Foreground (story vignettes):
- `fg-parade-figures`, `fg-fishing-boat`, `fg-grazing-sheep`, `fg-street-market-tents`

Overlay (cartographic furniture):
- `ov-cartouche-title`, `ov-compass-rose`, `ov-scale-bar`, `ov-legend-key`, `ov-place-labels`, `ov-route-labels`, `ov-decorative-border`, `ov-vignette`

## Minimum detail expectations
- 40+ named groups; 4+ depth layers (terrain / built / vignettes / cartographic overlay).
- 12+ labeled landmarks; 8+ tiny story vignettes.
- A reusable **symbol library**: at least 3 tree species, 2–3 house types, a wave tile, a tent — instanced with scale/flip/rotation variation (no identical clones in a row).
- 4+ legend entries that actually map to symbols used.
- Full compass + scale-bar + cartouche + border present.
- Whole frame filled; no zone larger than ~15% of canvas left as flat color.

## Common failure modes
- **Flat top-down GIS look** with no building dimension → sterile. Fix: oblique tilt + two-tone little buildings.
- **Identical repeated icons** in a grid → wallpaper, not a place. Fix: vary scale/rotation/species; cluster organically.
- **Big empty zones** of flat green/blue → unfinished. Fix: canopy/ripple texture + scatter vignettes and labels.
- **Missing cartographic furniture** (no compass/scale/legend/border) → doesn't read as a map. Fix: add all four.
- **Inconsistent shadow/light** per building → chaotic. Fix: one global light direction.
- **Labels colliding or floating** → cheap. Fix: leader dots, consistent label style, avoid overlaps.
- **Perfectly straight gridded streets** everywhere → CAD, not charm. Fix: curving routes, organic clusters, hand-wobble.
