// Web app manifest：由 site.config.mjs（SITE / BRAND / THEME）生成，換品牌唔使改呢個檔。
import { SITE, BRAND, THEMES } from '../../site.config.mjs';
import { themeName } from '../lib/theme.mjs';
export const GET = () =>
  new Response(JSON.stringify({
    name: `${SITE.name} ${SITE.tagline}`, short_name: SITE.name, start_url: '/', display: 'browser',
    background_color: '#FFFFFF', theme_color: THEMES[themeName()].primary,
    icons: [
      { src: BRAND.icon192, sizes: '192x192', type: 'image/png', purpose: 'any' },
      { src: BRAND.icon, sizes: '512x512', type: 'image/png', purpose: 'any' },
    ],
  }, null, 2), { headers: { 'Content-Type': 'application/manifest+json' } });
