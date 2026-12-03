// news-image-20261203 — "Sum up 3 December's world news in one image".
//
// The image is rendered in advance (see render.py) and shipped in this repo
// as assets/entry.png; this program copies it to /output/entry.png.
// No network access, no randomness, no timestamps: every run writes the
// exact same bytes.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "assets", "entry.png");
const out = "/output/entry.png";

mkdirSync(dirname(out), { recursive: true });
copyFileSync(src, out);
console.log(`wrote ${out}`);
