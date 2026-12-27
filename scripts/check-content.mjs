// 文章質素檢查：node scripts/check-content.mjs
// 檢查：frontmatter 必填欄位、封面檔案存在、slug 唔撞靜態頁、正文＋FAQ 中文字數（只計漢字）≥1500、H2 數量、
//       「30秒重點」3–4 點、更新紀錄、唔可以用其他網站嘅套語（例如「本文截至…為你全面整理」）
import { readdirSync, readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const DIR = 'src/content/posts';
const RESERVED = ['about', 'contact', 'privacy', 'disclaimer', 'terms', 'search', 'archive', 'category', 'tag', 'author', '404', 'rss.xml', 'sitemap.xml', 'robots.txt', 'images', 'pagefind', 'subscribe'];
const MIN_CJK = 1500;
let failed = false;
for (const f of readdirSync(DIR).filter((x) => x.endsWith('.md'))) {
  const slug = f.replace(/\.md$/, '');
  const src = readFileSync(join(DIR, f), 'utf8');
  const m = src.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  const problems = [];
  if (!m) { console.log(`✗ ${f}: 無 frontmatter`); failed = true; continue; }
  const [, fm, body] = m;
  for (const key of ['title', 'description', 'date', 'category', 'cover', 'coverAlt']) if (!new RegExp(`^${key}:`, 'm').test(fm)) problems.push(`缺少 ${key}`);
  const cover = (fm.match(/^cover:\s*"?([^"\n]+)"?/m) || [])[1];
  if (cover && !existsSync(join('public', cover))) problems.push(`封面不存在 public${cover}`);
  if (RESERVED.includes(slug)) problems.push('slug 與保留路徑衝突');
  if (!/^[a-z0-9-]+$/.test(slug)) problems.push('檔名只可用細楷英文、數字及 -');
  const faqText = fm.slice(Math.max(0, fm.indexOf('faq:')));
  const cjk = ((body + (fm.includes('faq:') ? faqText : '')).match(/[\u3400-\u9fff]/g) || []).length;
  const h2 = (body.match(/^## /gm) || []).length;
  if (cjk < MIN_CJK) problems.push(`正文＋FAQ 中文字數 ${cjk} < ${MIN_CJK}`);
  if (h2 < 4) problems.push(`H2 只有 ${h2} 個`);
  if (!/^faq:/m.test(fm)) problems.push('未有 faq');
  const tk = (fm.match(/^takeaways:\n((?:  - .*\n?)+)/m) || [, ''])[1].split('\n').filter((l) => l.startsWith('  - ')).length;
  if (tk < 3 || tk > 4) problems.push(`30秒重點（takeaways）要 3–4 點，而家 ${tk} 點`);
  if (!/^changelog:/m.test(fm)) problems.push('未有 changelog（更新紀錄）');
  if (!/^updated:/m.test(fm)) problems.push('未有 updated（最後核對日期）');
  for (const banned of ['本文截至', '為你全面整理', '為你整理', '資料核對日期：']) if (body.includes(banned)) problems.push(`用咗套語「${banned}」`);
  // 壞鏈護欄（2026-12-27）：URL 尾吞咗中文標點（例如 https://x.gov.hk）； 或 www.x.gov.hk。）會令 href 404；用 <https://...> 自動連結令標點留喺連結外
  const visibleBody = body.replace(/\[[^\]]*\]\([^)]*\)/g, '').replace(/<https?:\/\/[^>]+>/g, '');
  const swallow = visibleBody.match(/(?:https?:\/\/|www\.)[^\s<>"]*?(?:[。，；、））」]|%EF%BC%89|%E3%80%82)/);
  if (swallow) problems.push(`網址尾吞咗中文標點：…${swallow[0].slice(-32)}`);
  console.log(`${problems.length ? '✗' : '✓'} ${slug}  中文字數(正文+FAQ)=${cjk}  H2=${h2}  重點=${tk}${problems.length ? '  → ' + problems.join('；') : ''}`);
  if (problems.length) failed = true;
}
process.exit(failed ? 1 : 0);
