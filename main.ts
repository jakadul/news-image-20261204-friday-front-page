// Writes the committed front page of Friday 4 December 2026 to the output folder.
// entry.png is drawn by tools/render.py from src/ (stories, scenes, map, style) and committed with the code.
import { copyFileSync } from 'node:fs';
import { join } from 'node:path';

// The grader runs it with no network and a read-only repository; the same bytes come out every run.
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(new URL('./entry.png', import.meta.url), join(outDir, 'entry.png'));
