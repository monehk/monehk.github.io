// CLMOW — Astro renders every HTML page of the site (src/templates/ page shells, src/components/parts/
// fragments and the other whole pages) from the view models written by scripts/build_site.py
// (build/astro/models/; see scripts/view.py). Sitemaps and JSON indexes are written by Python.
import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://clmow.github.io',
  outDir: process.env.CLMOW_ASTRO_OUT || './build/astro/dist',
  // Static files are not served from Astro: assets / data files stay where they are in the repo.
  publicDir: './build/astro/public-none',
  trailingSlash: 'always',
  build: { format: 'directory', assets: '_astro' },
  // Keep markup exactly as generated: no HTML compression, no script hoisting / bundling
  // (every <script>/<style> in the templates is passed through set:html verbatim).
  compressHTML: false,
  devToolbar: { enabled: false },
});
