import { getCollection, type CollectionEntry } from 'astro:content';
import { SITE, CATEGORIES } from '../../site.config.mjs';

export type Post = CollectionEntry<'posts'>;

export async function getPosts(): Promise<Post[]> {
  const all = await getCollection('posts', ({ data }) => !data.draft);
  return all.sort((a, b) => b.data.date.valueOf() - a.data.date.valueOf());
}

export const postUrl = (p: Post) => `/${p.id}/`;
export const categoryUrl = (key: string) => `/category/${key}/`;
export const categoryName = (key: string) => (CATEGORIES as Record<string, { name: string }>)[key]?.name ?? key;
export const tagUrl = (tag: string) => `/tag/${tagSlug(tag)}/`;
export const absUrl = (path: string) => new URL(path, SITE.url).toString();

/** 標籤網址：保留中文，空格轉 -，去走斜線等符號 */
export function tagSlug(tag: string) {
  return tag.trim().toLowerCase().replace(/[\s/\\?#%&+]+/g, '-');
}

/** 閱讀時間：中文約每分鐘 400 字 */
export function readingMinutes(body: string = '') {
  const text = body.replace(/```[\s\S]*?```/g, '').replace(/<[^>]+>/g, '').replace(/[#>*|`\-\[\]()]/g, '');
  const cjk = (text.match(/[\u3400-\u9fff]/g) || []).length;
  const words = (text.replace(/[\u3400-\u9fff]/g, ' ').match(/[A-Za-z0-9]+/g) || []).length;
  return Math.max(1, Math.round(cjk / 400 + words / 220));
}

export function formatDate(d: Date) {
  // 以香港時間顯示日期
  return new Intl.DateTimeFormat('zh-HK', { timeZone: 'Asia/Hong_Kong', year: 'numeric', month: 'long', day: 'numeric' }).format(d);
}
/** ISO 8601（UTC）— 唔依賴 Date#toISOString，確保任何環境輸出一致 */
export function isoDate(d: Date) {
  const p = (n: number, w = 2) => String(n).padStart(w, '0');
  return `${d.getUTCFullYear()}-${p(d.getUTCMonth() + 1)}-${p(d.getUTCDate())}T${p(d.getUTCHours())}:${p(d.getUTCMinutes())}:${p(d.getUTCSeconds())}Z`;
}

export function relatedPosts(current: Post, all: Post[], n = 3) {
  const tags = new Set(current.data.tags);
  return all
    .filter((p) => p.id !== current.id)
    .map((p) => ({
      p,
      score: (p.data.category === current.data.category ? 3 : 0) + p.data.tags.filter((t) => tags.has(t)).length,
    }))
    .sort((a, b) => b.score - a.score || b.p.data.date.valueOf() - a.p.data.date.valueOf())
    .slice(0, n)
    .map((x) => x.p);
}

export function allTags(posts: Post[]) {
  const m = new Map<string, number>();
  posts.forEach((p) => p.data.tags.forEach((t) => m.set(t, (m.get(t) ?? 0) + 1)));
  return [...m.entries()].sort((a, b) => b[1] - a[1]);
}

/** 產生分頁路徑：第 1 頁 = 基本網址，其後 = page/2/、page/3/… */
export function pagedPaths<T>(items: T[], perPage: number, extraParams: Record<string, string> = {}, extraProps: Record<string, unknown> = {}) {
  const last = Math.max(1, Math.ceil(items.length / perPage));
  return Array.from({ length: last }, (_, i) => ({
    params: { ...extraParams, page: i === 0 ? undefined : `page/${i + 1}` },
    props: { ...extraProps, items: items.slice(i * perPage, (i + 1) * perPage), current: i + 1, last, total: items.length },
  }));
}

export function breadcrumbLd(items: { name: string; href: string }[]) {
  return {
    '@context': 'https://schema.org',
    '@type': 'BreadcrumbList',
    itemListElement: items.map((it, i) => ({ '@type': 'ListItem', position: i + 1, name: it.name, item: absUrl(it.href) })),
  };
}
