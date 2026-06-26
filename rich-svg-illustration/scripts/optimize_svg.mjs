#!/usr/bin/env node
/**
 * Optimize an SVG with SVGO while preserving the things this skill cares about:
 *   - viewBox (never strip it)
 *   - <title>/<desc> accessibility metadata
 *   - id attributes that are referenced (gradients, masks, clipPaths, <use>)
 *   - meaningful group structure (we don't collapse groups blindly)
 *
 * Usage:
 *   node optimize_svg.mjs input.svg output.svg
 *
 * Prints a JSON report with before/after byte sizes.
 */
import { readFileSync, writeFileSync } from "node:fs";
import { optimize } from "svgo";

const [input, output] = process.argv.slice(2);

function fail(msg) {
  console.log(JSON.stringify({ ok: false, error: msg }, null, 2));
  process.exit(1);
}

if (!input || !output) fail("Usage: node optimize_svg.mjs input.svg output.svg");

let svg;
try {
  svg = readFileSync(input, "utf8");
} catch (err) {
  fail(`Cannot read input: ${err.message}`);
}

const config = {
  multipass: true,
  plugins: [
    {
      name: "preset-default",
      params: {
        overrides: {
          // Keep the artwork resolution-independent and editable.
          removeViewBox: false,
          // Don't rename/remove ids -- they are our editable handles and refs.
          cleanupIds: false,
          // Preserve hand-authored group structure / layer names.
          removeUselessDefs: false,
          collapseGroups: false,
          // Never strip the accessibility metadata this skill requires
          // (removeTitle/removeDesc ARE part of preset-default in SVGO v3).
          removeTitle: false,
          removeDesc: false,
          // Keep a sensible coordinate precision (3 decimals is plenty).
          cleanupNumericValues: { floatPrecision: 3 },
          convertPathData: { floatPrecision: 3 },
        },
      },
    },
  ],
};

try {
  const before = Buffer.byteLength(svg, "utf8");
  const result = optimize(svg, { path: input, ...config });
  if (result.error) fail(`SVGO error: ${result.error}`);
  writeFileSync(output, result.data);
  const after = Buffer.byteLength(result.data, "utf8");
  console.log(
    JSON.stringify(
      {
        ok: true,
        output,
        bytes_before: before,
        bytes_after: after,
        saved_pct: before ? +(100 * (1 - after / before)).toFixed(1) : 0,
      },
      null,
      2,
    ),
  );
} catch (err) {
  fail(`Optimize failed: ${err.message}`);
}
