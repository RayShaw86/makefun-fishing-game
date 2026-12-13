import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const here = dirname(fileURLToPath(import.meta.url));
let out = "/output/entry.html";
try { mkdirSync("/output", { recursive: true }); }
catch { mkdirSync("output", { recursive: true }); out = join("output", "entry.html"); }
copyFileSync(join(here, "06-fishing-game.html"), out);
console.log(out);
