# SVG technique: defs, reuse, and clean structure

Practical patterns for building rich, *editable*, lean SVGs. Load this when
generating or repairing `draft.svg`.

## Document skeleton
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 W H" width="W" height="H"
     role="img" aria-labelledby="title desc">
  <title id="title">...</title>
  <desc id="desc">...</desc>
  <defs> <!-- reusable assets --> </defs>
  <g id="background">...</g>
  <g id="midground">...</g>
  <g id="foreground">...</g>
  <g id="details" aria-hidden="true">...</g>
</svg>
```
- **Always** include `viewBox`. It makes the art resolution-independent.
- Give layers and major objects descriptive `id`s. These are the editable
  handles, and the validator cross-checks them against the scene plan.

## Reuse: the key to "rich but lean"
Define a motif once, instance it many times. This keeps element counts and file
size down and makes global edits trivial.

```xml
<defs>
  <symbol id="window" viewBox="0 0 10 14">
    <rect width="10" height="14" rx="1.5" fill="#FCE9A8"/>
  </symbol>
</defs>
<use href="#window" x="40" y="60" width="10" height="14"/>
<use href="#window" x="60" y="60" width="10" height="14"/>
```
- `<symbol>` + `<use>` for repeated objects (windows, trees, bricks, stars).
- `<pattern>` for tiling textures (foliage, water ripples, halftone, brick).
- `<use href="#id">` also works to repeat a `<g>` with a transform.

## Gradients — depth and lighting cheaply
```xml
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#DDEEFF"/><stop offset="1" stop-color="#F7FAFF"/>
</linearGradient>
<radialGradient id="glow" cx="0.5" cy="0.4" r="0.6">
  <stop offset="0" stop-color="#FFF7D6"/><stop offset="1" stop-color="#F9C74F"/>
</radialGradient>
```
Reference with `fill="url(#sky)"`. Use a radial gradient for soft form shading
(spheres, domes, suns); a linear gradient for skies and flat planes.

## Masks and clipPaths
- `<clipPath>` — hard-edged crop to a shape (e.g. keep reflections inside water).
- `<mask>` — soft/graduated transparency (e.g. fade a shadow, vignette edges).
```xml
<clipPath id="water-clip"><rect x="0" y="800" width="1600" height="400"/></clipPath>
<g clip-path="url(#water-clip)"> ... reflections ... </g>
```

## Filters — use sparingly
A single soft `<feGaussianBlur>` drop shadow adds polish; stacking heavy filters
makes the image muddy and slow, and renders inconsistently. Prefer drawing
shadows as explicit low-opacity shapes.
```xml
<filter id="soft-shadow" x="-20%" y="-20%" width="140%" height="140%">
  <feDropShadow dx="0" dy="6" stdDeviation="6" flood-opacity="0.25"/>
</filter>
```

## Grouping and transforms
- Position a composite object by wrapping it in `<g transform="translate(x,y)">`
  and drawing its parts at local coordinates. Moving the object = editing one
  number.
- Use `transform="rotate(a cx cy)"` / `scale()` on groups for instancing
  variants (a tilted tree, a smaller distant copy).

## Hard rules this skill enforces (the validator will fail otherwise)
- No `<script>`.
- No external references: no `http(s)://` URLs, no external `<image href>` (embed
  as `data:` URI or draw it), no `@import`, no remote fonts/CSS.
- Unique `id`s; every `url(#id)` / `href="#id"` must resolve to a real element.
- Text: prefer common system/sans fonts or convert critical text to paths —
  the renderer falls back to a default sans if a font is unavailable.
