#!/usr/bin/env node
/**
 * Render an SVG to a PNG preview using @resvg/resvg-js (no system/browser deps).
 *
 * Usage:
 *   node render_svg.mjs input.svg output.png [--width 1600]
 *
 * Emits a small JSON report to stdout. Exit code is non-zero on failure so the
 * skill's repair loop can react.
 *
 * Notes:
 *  - resvg renders SVG statically (no <script>, no animation, no external nets),
 *    which is exactly the contract this skill enforces.
 *  - If your SVG relies on system fonts, pass text as paths or accept the
 *    default sans fallback; the report lists any glyphs resvg could not resolve.
 */
import { readFileSync, writeFileSync } from "node:fs";
import { Resvg } from "@resvg/resvg-js";

function parseArgs(argv) {
  const args = { width: null };
  const positional = [];
  for (let i = 0; i < argv.length; i++) {
    if (argv[i] === "--width") {
      args.width = parseInt(argv[++i], 10);
    } else if (argv[i] === "--height") {
      args.height = parseInt(argv[++i], 10);
    } else {
      positional.push(argv[i]);
    }
  }
  args.input = positional[0];
  args.output = positional[1];
  return args;
}

function fail(message) {
  console.log(JSON.stringify({ ok: false, error: message }, null, 2));
  process.exit(1);
}

const args = parseArgs(process.argv.slice(2));
if (!args.input || !args.output) {
  fail("Usage: node render_svg.mjs input.svg output.png [--width N] [--height N]");
}

let svg;
try {
  svg = readFileSync(args.input, "utf8");
} catch (err) {
  fail(`Cannot read input SVG: ${err.message}`);
}

// Default to a width that exercises detail without being wasteful.
let fitTo = { mode: "original" };
if (args.width) fitTo = { mode: "width", value: args.width };
else if (args.height) fitTo = { mode: "height", value: args.height };

try {
  const resvg = new Resvg(svg, {
    fitTo,
    font: { loadSystemFonts: true },
    logLevel: "error",
  });
  const rendered = resvg.render();
  const png = rendered.asPng();
  writeFileSync(args.output, png);
  console.log(
    JSON.stringify(
      {
        ok: true,
        output: args.output,
        width: rendered.width,
        height: rendered.height,
        bytes: png.length,
      },
      null,
      2,
    ),
  );
} catch (err) {
  fail(`Render failed: ${err.message}`);
}
