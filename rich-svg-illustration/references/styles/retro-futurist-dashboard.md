# Retro-Futurist Dashboard

A glowing sci-fi control-panel / HUD interface — CRT phosphor, wireframe globes, gauges and radar sweeps — dense with fictional readouts that feel like a starship cockpit or 1980s mission control.

## When to use
- Hero art for "control panel," "command center," "HUD," "telemetry," "spaceship cockpit," "hacker terminal."
- Briefs asking for "retro-futuristic," "synthwave UI," "CRT," "Alien/2001-era tech," "cyberpunk dashboard."
- When you want rich density that reads as *information*, dials, and glow rather than landscape.
- Tech/data showcases that should feel cinematic and alive, not like a real product UI.

## Composition defaults
- A **cockpit/console framing**: panels arranged around a central main viewport (the hero readout), often with a curved or canted dashboard at the bottom.
- Focal strategy: one large central element (a wireframe planet, radar scope, or waveform) flanked by clusters of smaller secondary widgets.
- Layout grid: a **bezel/panel grid** — group widgets into framed modules with consistent gutters; align to an underlying column system.
- Asymmetry: vary widget sizes and cluster densities; avoid a perfectly symmetric mirror or a uniform tile grid.

## Camera & perspective defaults
- Two valid modes: **flat HUD overlay** (looking straight at the interface) or **2-point perspective console** (looking across a canted dashboard toward a viewport).
- For the console mode, put VPs off-canvas; tilt the lower dashboard toward the viewer (~15–25°) so dials foreshorten.
- A subtle **CRT curvature** (barrel distortion) on the whole frame sells the retro screen read.
- Horizon optional; if a "view" panel shows a planet/grid-floor, give it its own vanishing point inside the panel.

## Lighting & value defaults
- **Self-illuminated** aesthetic: dark base, glowing elements. Light comes *from* the UI, not an external sun.
- Every active element gets an outer **glow/bloom**; brighter = more important. Inactive widgets dimmer/cooler.
- Add **scanlines**, a faint CRT vignette, and occasional flicker/static bands for authenticity.
- Value plan: near-black field → mid-glow panels → hot bright focal readout. High contrast between dark ground and neon lines.

## Palette strategy
- Dark ground + 1–3 **neon accent hues** on a near-black field. Restraint keeps it readable, not a rainbow mess.
- Reserve one alert color (red/amber) used sparingly for warnings — meaningful, not decorative.

Example palette A — "Phosphor green terminal"
- Ground `#04140C`, panel `#0B2418`, primary green `#39FF6A`, dim green `#1E7A3C`, amber alert `#FFB300`, text `#B8FFC9`, scanline `#000000` at 20%, glow `#39FF6A` blurred.

Example palette B — "Synthwave command"
- Ground `#0A0420`, panel `#160A33`, cyan `#22E6FF`, magenta `#FF3DBE`, grid line `#3A1F6E`, hot white `#F4F0FF`, alert red `#FF3B3B`, glow magenta `#FF3DBE`.

## Shape language
- Lines: thin, crisp, glowing strokes (1–1.5px + blur halo). Wireframes everywhere; favor outline over fill.
- Corners: technical — clipped/chamfered panel corners, hexagons, bracket corner-marks `⌐ ¬`, ticked frames.
- Motif vocabulary: radar sweep, wireframe globe, oscilloscope wave, bar-graph clusters, circular gauges with tick rings, segmented number readouts, scrolling text columns, crosshairs, grid floor, hex grids, status LEDs.
- Type is monospace/segmented, used as texture: labels, coordinates, percentages, fake telemetry — lots of small numbers.

## Required motifs
- A **central hero readout** (wireframe planet, radar scope, or big waveform) with a glow.
- A **radar/scope sweep** and at least 2 **circular gauges** with tick rings and needles.
- **Bar-graph / waveform clusters** showing fake live data.
- A **grid system** (perspective floor grid or hex grid) in the background.
- **Scanlines + CRT vignette/curvature** overlay.
- **Segmented numeric readouts & coordinate labels** scattered as info-texture.
- One **alert/status element** in a reserved warning color.
- A **bezel/panel frame** with corner brackets grouping the widgets.

## Example object inventory
Background (the field):
- `bg-dark-gradient`, `bg-perspective-grid-floor`, `bg-hex-grid`, `bg-starfield`, `bg-vignette`, `bg-faint-circuit-traces`

Midground (primary widgets):
- `mid-hero-wireframe-globe`, `mid-radar-scope`, `mid-radar-sweep`, `mid-main-waveform`, `mid-gauge-cluster`, `mid-bar-graph-panel`, `mid-orbit-diagram`, `mid-map-mini-display`, `mid-text-scroll-column`, `mid-status-led-bank`, `mid-circular-progress-rings`

Foreground (console / bezel):
- `fg-dashboard-panel`, `fg-toggle-switch-bank`, `fg-rotary-dials`, `fg-bezel-frame`, `fg-corner-brackets`

Overlay (screen FX + telemetry):
- `ov-scanlines`, `ov-crt-curvature-mask`, `ov-coordinate-labels`, `ov-segmented-readouts`, `ov-crosshair`, `ov-glow-bloom`, `ov-flicker-band`, `ov-alert-banner`

## Minimum detail expectations
- 30+ named groups; 4+ depth layers (grid background / primary widgets / console bezel / screen-FX overlay).
- A reusable **symbol library**: a gauge unit, a bar-graph bar, a tick-mark ring, an LED, a readout digit-block — instanced and varied (values/sizes).
- 6+ distinct widget types (scope, gauge, waveform, bar cluster, readout, map, etc.).
- 20+ small numeric/coordinate labels as info-texture.
- Glow/bloom applied consistently; scanlines + vignette present.
- One alert element in the reserved warning hue.

## Common failure modes
- **No glow / flat strokes** → looks like a wireframe diagram, not a screen. Fix: outer-glow blur on every active element + bloom on the hero.
- **Symmetric tile grid of identical widgets** → boring and fake. Fix: vary widget size/density, cluster around a hero readout.
- **Too few readouts / lots of empty dark space** → unconvincing. Fix: pack 20+ numeric labels, ticks, and secondary widgets.
- **Rainbow of neon colors** → noisy, illegible. Fix: 1–3 accent hues on near-black, one reserved alert color.
- **Missing CRT FX** (no scanlines/vignette/curvature) → looks like a modern flat UI. Fix: add the screen-FX overlay layer.
- **Gauges with no tick rings or needles** → toy-like. Fix: real tick marks, needles, labeled scales.
- **Static, dead feel** → add radar sweep, flicker band, progress rings, scrolling text to imply live data.
- **Decorative-only alert color** everywhere → loses meaning. Fix: reserve warning hue for a single status element.
