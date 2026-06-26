# Evals

A small regression suite to prove the skill produces complete, valid artifacts —
*before* you overbuild it. These grade **objective process/structure goals**
(plan written first, deliverables present, SVG valid + accessible, render not
blank, planned ids realized). Aesthetic quality is judged by the skill's own
visual-critique step, not here.

## Files
- `cases.json` — prompts + checkable expectations.
- `grade_artifact.py` — runs the harness validators against a produced artifact
  folder and scores one case.

## How to run
1. Run the skill on a case's `query`, producing `artifacts/<slug>/`.
2. Grade it:
   ```bash
   python evals/grade_artifact.py --case complex_toy_city \
     --artifact artifacts/<slug>
   ```
   Exit code 0 = all checks pass.

## Sanity check against the worked example
The bundled reference artifact passes case `complex_toy_city`:
```bash
python evals/grade_artifact.py --case complex_toy_city \
  --artifact references/examples/worked-toy-railway
# Score: 12/12
```

## Extending
Add a case to `cases.json` with a `name`, `query`, and an `expect` block. The
grader currently understands: `required_files`, `plan_min_objects`,
`validate_ok`, `has_title_desc`, `min_named_groups`, `plan_ids_present`,
`render_not_blank`. Add new keys by extending `grade_artifact.py`.
