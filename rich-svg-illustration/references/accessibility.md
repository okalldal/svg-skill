# Accessibility for SVG

Every **final** SVG must be accessible. These checks are cheap and the validator
warns when they're missing.

## Required
- `<title>` — a short, specific accessible name (shown as a tooltip; read first
  by assistive tech). Not the filename; describe the subject.
- `<desc>` — one sentence describing the scene/content for users who can't see
  it.
- On the root: `role="img"` and `aria-labelledby="<title-id> <desc-id>"` so the
  title and description are reliably associated.

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1200"
     role="img" aria-labelledby="title desc">
  <title id="title">Toy railway city at golden hour</title>
  <desc id="desc">A bright red toy train crosses a bridge in front of a
       miniature city skyline under a soft gradient sky.</desc>
  ...
</svg>
```

## Good practice
- Mark purely decorative internal groups with `aria-hidden="true"` (e.g.
  `details`, texture layers) so screen readers aren't flooded with shape noise.
- Don't rely on color alone to convey meaning in diagrams; pair color with
  shape, label, or pattern.
- For diagrams/labels, ensure text has sufficient contrast against its
  background (aim for WCAG AA: ~4.5:1 for normal text).
- Keep real text as `<text>` where it must be machine-readable (labels,
  annotations); convert to paths only when you specifically need font fidelity
  the renderer can't guarantee.

## Why it's in the harness, not optional
`validate_svg.py` warns on missing `<title>`/`<desc>`; `package_artifact.py`
expects them in `final.svg`. Accessibility metadata also doubles as useful
documentation of intent for anyone editing the file later.
