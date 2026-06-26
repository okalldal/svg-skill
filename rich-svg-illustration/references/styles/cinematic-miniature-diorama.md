# Cinematic Miniature Diorama

A tilt-shift, tabletop-model world where a small slice of reality is staged like a film set — deep focus front-to-back, dramatic raking light, and obsessive tiny detail that rewards a second look.

## When to use
- Hero/showcase imagery that needs to feel handcrafted and "alive," not vector clip-art.
- Cityscapes, harbors, train yards, campsites, workshops, single buildings on a base.
- Briefs asking for "cozy," "intricate," "model-kit," "little world," "tilt-shift," "cinematic."
- Any time the goal is density + warmth over flat infographic clarity.

## Composition defaults
- Camera is **above and to the side**: a 3/4 high-oblique looking *down into* the scene, never a flat front elevation (unless the brief explicitly demands an elevation).
- Focal strategy: one **midground focal object** at the optical center-of-interest, placed on a thirds intersection (roughly x=0.62, y=0.55 of the canvas), never dead-center.
- Layout grid: stage on a **rule-of-thirds** base with a strong diagonal "stage edge" cutting from lower-left to upper-right; the diorama sits on a visible plinth/base that grounds it.
- Asymmetry is mandatory: heavier mass on one side, balanced by a small high-value accent on the other. Avoid mirror symmetry and centered single-row layouts.
- Foreground frames the shot (out-of-focus leaves, a railing, a crate) to create depth and a "peeking in" feeling.

## Camera & perspective defaults
- Viewpoint: high oblique, ~30–45° downtilt. Horizon sits high (y ≈ 0.18–0.30) so we see ground plane and rooftops.
- Projection: 2-point perspective for the main mass with a gentle 3rd vanishing point implied by foreshortening; keep VP1 and VP2 off-canvas for a long, cinematic lens feel.
- Tilt-shift signature: sharp, saturated focal band across the midground; soften (blur + desaturate) the far background and the extreme foreground.
- Slight wide-angle bulge on foreground objects sells the "macro lens on a tiny model" read.

## Lighting & value defaults
- Single dominant **raking key light** from upper-left (~10–11 o'clock), low angle, warm. Long cast shadows pointing lower-right.
- Every major object MUST drop a **cast shadow** with a soft contact-darkening (ambient occlusion) where it meets the base.
- Cool fill/bounce from the opposite side keeps shadows from going dead black; use a desaturated blue-violet, not gray.
- Value plan: foreground darkest + highest contrast → midground mid-contrast (the focal pop) → background lightest, lowest contrast (atmospheric haze). This three-step value recession is non-negotiable.
- Add 2–4 small **practical lights** (lit windows, a lamppost, a campfire) as warm value accents to give the scene story and twinkle.

## Palette strategy
- Dominant warm/neutral ground + one saturated accent that lives almost entirely on the focal object.
- Push **atmospheric perspective**: shift distant elements toward the sky hue and lower their saturation/contrast.

Example palette A — "Golden hour harbor"
- Sky/haze `#F4E4C8`, distant hills `#C9C2C9`, midground roofs `#B5563C`, walls `#E8D2A8`, focal accent (boat hull) `#1F6F8B`, shadow `#3A2E3F`, warm light `#FFD27A`, foliage `#6E8B5A`.

Example palette B — "Blue hour rail yard"
- Sky `#2C3550`, far buildings `#3E4A6B`, midground steel `#7A8499`, ground `#4A4138`, warm practical lights `#FFB454`, rust accent `#B5452E`, deep shadow `#16182A`, rail highlight `#C7D0E0`.

## Shape language
- Lines: mostly **no outline**; define form with light/shadow planes. Use thin (0.5–1px) darker-tone separation only where contact reads poorly.
- Corners: real materials — slightly rounded/chamfered edges, never razor geometric; add tiny bevels and panel gaps.
- Motif vocabulary: clapboard siding, corrugated roofing, rivets, hinges, planks, cobblestones, ladders, crates, barrels, ropes/wires, potted plants, tiny signage.
- Texture via stippled grain, subtle gradient meshes on roofs/water, and noise on the base — avoid flat fills on large surfaces.

## Required motifs
- A **foreground scale cue** (a person, cat, bicycle, mug) that tells the eye how "small" the world is.
- A **midground focal object** that is the clear star (a lighthouse, locomotive, cottage).
- A **distant, low-contrast background** dissolving into haze — no hard skyline edge.
- At least one **leading-line system** (a road, dock, rail, river, fence) that walks the eye to the focal object.
- **Tiny story details near the focal object**: laundry on a line, a spilled crate, a chalkboard menu, footprints — 20+ of them.
- **Atmospheric lighting**: warm key + cool fill + practical lights.
- **Cast shadows** with contact AO under every major object.
- A visible **base/plinth** so it reads as a model, not a flat scene.

## Example object inventory
Background (hazy, low-contrast, blurred):
- `bg-haze-gradient`, `bg-distant-hills`, `bg-far-skyline-row`, `bg-cloud-bank`, `bg-flock-of-birds`, `bg-faint-mountain`

Midground (focal band, sharp + saturated):
- `mid-focal-lighthouse`, `mid-cottage-cluster`, `mid-pier-decking`, `mid-moored-boat`, `mid-crane`, `mid-warehouse`, `mid-road-curve`, `mid-rail-spur`, `mid-streetlamp`, `mid-market-stalls`, `mid-water-surface`, `mid-tree-cluster`

Foreground (large, high-contrast, slight blur on extreme edge):
- `fg-frame-foliage`, `fg-railing`, `fg-stacked-crates`, `fg-figure-scale-cue`, `fg-bicycle`, `fg-rowboat`, `fg-mooring-bollard`, `fg-cat`

Overlay (atmosphere + story):
- `ov-light-rays`, `ov-window-glow-set`, `ov-laundry-line`, `ov-hanging-signs`, `ov-smoke-wisp`, `ov-dust-motes`, `ov-tiltshift-blur-mask`

## Minimum detail expectations
- 30+ named groups; 5+ explicit depth layers (bg / far-mid / mid-focal / fg / overlay).
- A reusable **symbol library**: at least one window unit, one tree, one figure, one crate/barrel — instanced and varied (scale/rotation), never copy-pasted identically.
- 20+ tiny story details clustered within ~30% of the canvas around the focal object.
- 3+ distinct material treatments (wood, metal, water/glass) with their own texture.
- Object sizes must span at least a 6:1 range to avoid the "uniform toy bricks" look.

## Common failure modes
- **Flat front elevation** with everything facing the camera → looks like a UI mockup. Fix: commit to high-oblique 2-point perspective.
- **Empty gradient sky** doing nothing → dead space. Fix: replace with haze + clouds + birds + a faint distant ridge.
- **Single-row skyline** of evenly spaced same-height boxes → "cardboard city." Fix: cluster buildings at varied depths/heights with overlap.
- **Uniformly sized objects** → no scale, no charm. Fix: 6:1+ size range, add a tiny scale-cue figure.
- **No cast shadows / no contact AO** → objects float. Fix: consistent shadow direction + dark contact line where each object meets the base.
- **Flat saturated fills everywhere** → vector clip-art. Fix: value recession, texture, and limiting saturation to the focal object.
- **Symmetry + centered focal** → static. Fix: thirds placement, diagonal stage edge, asymmetric mass.
