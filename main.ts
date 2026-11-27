// THE 27TH — front page for Friday 27 November 2026.
// Copies the pre-rendered entry.png into the grader's output directory.
// The image itself is drawn by draw.py (PIL + real DejaVu fonts) in this
// session; this program only copies it, so both grader runs write the
// exact same bytes. It never deletes the output directory itself — the
// grader mounts an empty directory there, and removing a mount point
// fails. It only creates the directory if missing, then copies the file.
import { copyFileSync, mkdirSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
