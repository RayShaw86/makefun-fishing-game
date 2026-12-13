// Best fishing game entry (TypeScript mirror of main.py).
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "06-fishing-game.html");
const outDir = "/output";
const out = join(outDir, "entry.html");

mkdirSync(outDir, { recursive: true });
copyFileSync(source, out);
console.log(out);
