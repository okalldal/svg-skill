# Isometric Fantasy City

A jewel-like floating town or layered citadel rendered in clean isometric projection — game-art crispness with storybook warmth, stacked vertically so the eye climbs from foundation to spires.

## When to use
- Showcase art for a town, kingdom, sky-island, dungeon, or "build/strategy game" vibe.
- Briefs asking for "isometric," "game art," "floating island," "tiny kingdom," "cute city," "voxel-ish but smooth."
- When you want clean readable structure AND density — many tidy buildings, paths, and props.
- Stylized worldbuilding that should feel collectible and self-contained.

## Composition defaults
- A single contained landmass/structure floating in space (or on a plinth of rock), centered-ish but with an asymmetric silhouette.
- Focal strategy: a **tall hero structure** (castle keep, great tree, wizard tower) at the upper-third anchors a strong vertical; activity clusters at its base.
- Layout grid: build on a true **isometric tile grid**; stack levels (foundation → town → upper keep → spire) so there's a vertical journey.
- Asymmetry: the floating base should have an irregular, dramatic underside (roots, rock, waterfalls) — never a flat disc.

## Camera & perspective defaults
- Projection: **true isometric** (2:1 dimetric, ~26.57° edges) or 30° axonometric — parallel lines, NO perspective convergence. Lock it globally.
- Viewpoint: classic iso 3/4 from above; same for every object so they tile and stack cleanly.
- No horizon line; the island sits in open sky/void. Depth comes from stacking and overlap, not vanishing points.
- Keep a consistent tile footprint so buildings snap to the grid and read as a coherent settlement.

## Lighting & value defaults
- Three-tone face shading is the genre backbone: **top faces lightest, left faces mid, right faces darkest** (or mirror) — applied to EVERY block consistently.
- Single implied sun upper-left; soft cast shadows on the ground tiles in one direction.
- Add **glow accents**: lit windows, magic crystals, lanterns, a rune circle — small saturated emissive pops at night-or-dusk.
- Underside of the floating base falls into cool shadow; a subtle rim/bounce light keeps it from going flat black.
- Optional soft outer glow/aura around the whole island to lift it off the background.

## Palette strategy
- Saturated but harmonious storybook palette; assign each material a 3-value ramp (top/left/right) up front.
- One or two magical accent hues (emissive teal/violet) reserved for glows and the hero structure.

Example palette A — "Verdant sky-island"
- Sky `#BCE3F0` to `#6FA8C9`, grass top `#8FCB6E`/`#6FB04E`/`#5A934A`, stone `#D6CFC2`/`#B3AC9E`/`#938C7E`, roof `#C0584A`, wood `#9A6B43`, water glow `#5FE0D0`, magic accent `#9B6BE8`, rock underside `#4A4358`.

Example palette B — "Dusk citadel"
- Sky `#2E2B52`/`#534C82`, stone `#8A93B5`/`#6B7396`/`#4F5677`, warm window `#FFC066`, banner red `#C0392B`, rune cyan `#46E6D0`, gold trim `#E8B23A`, shadow `#1C1A33`.

## Shape language
- Lines: usually **no outline** (let face-shading define edges) OR a single subtle darker-tone edge for crispness — pick one and stay consistent.
- Corners: clean and geometric, lightly beveled; this style rewards precision over hand-wobble.
- Motif vocabulary: gabled roofs, towers, turrets, arches, bridges, stairs, market stalls, waterwheels, lanterns, banners, crystals, waterfalls, trees, crates.
- Texture is minimal and graphic: a few stripes for thatch, dots for cobble, simple ripples for water.

## Required motifs
- A **tall hero structure** creating a strong vertical focal point.
- A **stacked/multi-level layout** (≥3 elevation tiers) connected by stairs/ramps/bridges.
- A **dramatic floating base underside** (rock, roots, waterfalls) — not a flat disc.
- Consistent **3-tone face shading** on every solid.
- **Glow/emissive accents** (windows, crystals, lanterns).
- **Connective infrastructure**: paths, bridges, stairs tying the tiers together.
- **Tiny props & life**: market stalls, barrels, banners, NPC figures, animals — at least 15.

## Example object inventory
Background (void/sky):
- `bg-sky-gradient`, `bg-distant-clouds`, `bg-far-floating-rocks`, `bg-aura-glow`, `bg-stars` (if dusk)

Midground (the settlement):
- `mid-hero-keep`, `mid-clock-tower`, `mid-town-houses-cluster`, `mid-market-square`, `mid-waterwheel`, `mid-stone-bridge`, `mid-grand-stairs`, `mid-city-wall`, `mid-gatehouse`, `mid-garden-terrace`, `mid-fountain`, `mid-tree-cluster`, `mid-lamp-posts`

Foreground / lower tier:
- `fg-island-rock-base`, `fg-hanging-roots`, `fg-waterfall`, `fg-dock-platform`, `fg-cargo-crates`, `fg-foreground-tree`

Overlay (life + magic):
- `ov-window-glow-set`, `ov-magic-crystal`, `ov-rune-circle`, `ov-banners`, `ov-npc-figures`, `ov-birds`, `ov-particle-sparkles`

## Minimum detail expectations
- 35+ named groups; 5+ vertical tiers/depth layers (underside / base / lower town / upper keep / spire+overlay).
- A reusable **symbol library**: at least 2 house types, 1 tree, 1 lamp, 1 crate, 1 window — instanced on the iso grid with variation.
- 3+ elevation tiers connected by visible stairs/bridges.
- 15+ tiny props/figures bringing the streets to life.
- Every solid uses the same 3-tone face-shading scheme.
- 3+ glow accents.

## Common failure modes
- **Perspective creep** (lines converging) breaking the iso grid → wonky. Fix: lock parallel projection at one fixed angle.
- **Flat disc base** under the island → toy-like and cheap. Fix: dramatic irregular rock/root underside + waterfall.
- **Inconsistent face shading** (some blocks 3-tone, some flat) → incoherent. Fix: apply the same top/left/right ramp to everything.
- **Single-tier pancake town** → no drama. Fix: stack ≥3 elevation levels with connecting stairs/bridges.
- **Empty streets** with buildings but no life → sterile. Fix: 15+ props, NPCs, banners, market stalls.
- **No focal hero** → flat field of same-height boxes. Fix: one tall hero structure dominating the silhouette.
- **Muddy/desaturated palette** → loses the jewel-box appeal. Fix: saturated harmonious ramps + emissive glow accents.
