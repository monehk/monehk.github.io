// CLMOW — Astro renders five page types (home, category, deal detail, guides index, guide article)
// from page models written by scripts/build_site.py (build/astro/models/). Everything else on the
// site is still produced by the Python build; see README「构建与发布」.
import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://clmow.github.io',
  outDir: process.env.CLMOW_ASTRO_OUT || './build/astro/dist',
  // Static files are not served from Astro: build_site.py writes the rest of the site itself.
  publicDir: './build/astro/public-none',
  trailingSlash: 'always',
  build: { format: 'directory', assets: '_astro' },
  // Keep markup exactly as generated: no HTML compression, no script hoisting / bundling
  // (every <script>/<style> in the templates is passed through set:html verbatim).
  compressHTML: false,
  devToolbar: { enabled: false },
});
