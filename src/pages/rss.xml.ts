import rss from '@astrojs/rss';
import { SITE } from '../../site.config.mjs';
import { getPosts, postUrl, categoryName } from '../lib/posts';

export async function GET(context: { site: URL }) {
  const posts = await getPosts();
  return rss({
    title: SITE.name,
    description: SITE.description,
    site: context.site,
    items: posts.map((p) => ({
      title: p.data.title,
      description: p.data.description,
      pubDate: p.data.date,
      link: postUrl(p),
      categories: [categoryName(p.data.category), ...p.data.tags],
    })),
    customData: '<language>zh-hk</language>',
  });
}
