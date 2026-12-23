// @ts-check
import { defineConfig } from 'astro/config';
import { writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { SITE, ADSENSE, adsEnabled } from './site.config.mjs';
import { rehypeTableWrap, rehypeInArticleAds } from './src/lib/rehype-plugins.mjs';

/** 只有 ADSENSE.publisherId 已填時先輸出 ads.txt */
function adsTxt() {
  return {
    name: 'monehk-ads-txt',
    hooks: {
      'astro:build:done': ({ dir }) => {
        if (!adsEnabled()) return;
        const pub = ADSENSE.publisherId.trim().replace(/^ca-/, '');
        const out = fileURLToPath(new URL('ads.txt', dir));
        writeFileSync(out, `google.com, ${pub}, DIRECT, f08c47fec0942fa0\n`);
      },
    },
  };
}

export default defineConfig({
  site: SITE.url,
  trailingSlash: 'ignore',
  build: { format: 'directory' },
  integrations: [
    adsTxt(),
  ],
  markdown: {
    rehypePlugins: [rehypeTableWrap, rehypeInArticleAds],
  },
});
