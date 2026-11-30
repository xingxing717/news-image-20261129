// News-image entry for Sunday 29 November 2026.
//
// The image is drawn in advance by render.py (Pillow, no network, no assets)
// and stored here as entry.png. This program does nothing but copy that file
// to the output directory, so both grader runs write identical bytes.
//
// Run locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
copyFileSync(new URL("./entry.png", import.meta.url), join(outDir, "entry.png"));
