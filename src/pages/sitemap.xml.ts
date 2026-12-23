import { SITE, CATEGORIES, AUTHORS, newsletterForm } from '../../site.config.mjs';
import { getPosts, postUrl, allTags, tagUrl, isoDate } from '../lib/posts';

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

export async function GET() {
  const posts = await getPosts();
  const newest = posts[0] ? (posts[0].data.updated ?? posts[0].data.date) : new Date();
  const entries: { loc: string; lastmod?: Date; priority?: string }[] = [
    { loc: '/', lastmod: newest, priority: '1.0' },
    { loc: '/archive/', lastmod: newest },
    ...Object.keys(CATEGORIES).map((k) => {
      const ps = posts.filter((p) => p.data.category === k);
      return { loc: `/category/${k}/`, lastmod: ps[0] ? (ps[0].data.updated ?? ps[0].data.date) : undefined, priority: '0.8' };
    }),
    ...posts.map((p) => ({ loc: postUrl(p), lastmod: p.data.updated ?? p.data.date, priority: '0.9' })),
    ...allTags(posts).map(([t]) => ({ loc: tagUrl(t) })),
    ...Object.values(AUTHORS).map((a) => ({ loc: `/author/${a.slug}/` })),
    ...['/about/', '/contact/', '/privacy/', '/disclaimer/', '/terms/', ...(newsletterForm() ? ['/subscribe/'] : [])].map((loc) => ({ loc, priority: '0.3' })),
  ];
  const body = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${entries
    .map((e) => `  <url><loc>${esc(new URL(e.loc, SITE.url).href)}</loc>${e.lastmod ? `<lastmod>${isoDate(e.lastmod)}</lastmod>` : ''}${e.priority ? `<priority>${e.priority}</priority>` : ''}</url>`)
    .join('\n')}\n</urlset>\n`;
  return new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
}
