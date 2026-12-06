// Entry program for the make.fun bounty
// "Sum up 5 December's world news in one image" (news-image-20261205).
//
// The brief's simplest valid program copies an image the repository holds.
// This program writes the bundled front-page.png to /output/entry.png,
// byte for byte. It uses no network and no randomness, so running it twice
// always produces identical bytes.
//
// The front page itself is rendered from dossier.json by generate.py
// (Python + Pillow); front-page.png is its deterministic output.

import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.OUTPUT_DIR || "/output";

mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "front-page.png"), join(outDir, "entry.png"));
