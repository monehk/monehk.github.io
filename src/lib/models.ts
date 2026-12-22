// Page models exported by scripts/build_site.py (build/astro/models/: manifest.json + one JSON per page).
import fs from 'node:fs';
import path from 'node:path';

export type PageEntry = { route: string; kind: string; file: string; out: string; compact: boolean };

const DIR = process.env.CLMOW_ASTRO_MODELS || path.resolve('build/astro/models');

let manifest: PageEntry[] | null = null;
export function all(): PageEntry[] {
  if (!manifest) {
    const file = path.join(DIR, 'manifest.json');
    manifest = fs.existsSync(file) ? JSON.parse(fs.readFileSync(file, 'utf8')) : [];
  }
  return manifest!;
}

export function load(file: string): Record<string, any> {
  return JSON.parse(fs.readFileSync(path.join(DIR, file), 'utf8'));
}

/** The model written to a fixed output path (404.html), or null. */
export function byOut(out: string): Record<string, any> | null {
  const hit = all().find((p) => p.out === out);
  return hit ? load(hit.file) : null;
}
