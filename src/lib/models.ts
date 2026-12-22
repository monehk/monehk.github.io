// Page models exported by scripts/build_site.py (emit_page → build/astro/models/).
import fs from 'node:fs';
import path from 'node:path';

export type PageEntry = { route: string; kind: string; file: string };

const DIR = process.env.CLMOW_ASTRO_MODELS || path.resolve('build/astro/models');

let manifest: PageEntry[] | null = null;
function all(): PageEntry[] {
  if (!manifest) {
    const file = path.join(DIR, 'manifest.json');
    manifest = fs.existsSync(file) ? JSON.parse(fs.readFileSync(file, 'utf8')) : [];
  }
  return manifest!;
}

/** getStaticPaths helper: every model of `kind` whose route matches `re`; group 1 → `param`. */
export function pathsFor(kind: string, re: RegExp, param?: string) {
  return all()
    .filter((p) => p.kind === kind && re.test(p.route))
    .map((p) => {
      const m = re.exec(p.route)!;
      return { params: param ? { [param]: m[1] } : {}, props: { file: p.file } };
    });
}

/** The one model for a fixed route (home pages, guides index page 1). */
export function fileFor(kind: string, route: string): string {
  const hit = all().find((p) => p.kind === kind && p.route === route);
  if (!hit) throw new Error(`no ${kind} model for /${route}`);
  return hit.file;
}

export function load(file: string): Record<string, any> {
  return JSON.parse(fs.readFileSync(path.join(DIR, file), 'utf8')).m;
}

export function has(kind: string, route: string): boolean {
  return all().some((p) => p.kind === kind && p.route === route);
}
