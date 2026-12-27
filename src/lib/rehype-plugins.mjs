// Rehype plugins used by Markdown articles.
import { ADSENSE, adsEnabled } from '../../site.config.mjs';

/** 把每個 <table> 包入 <div class="table-wrap">，手機版只喺表格內左右捲動 */
export function rehypeTableWrap() {
  return (tree) => {
    const walk = (node) => {
      if (!node.children) return;
      node.children = node.children.map((child) => {
        if (child.type === 'element' && child.tagName === 'table') {
          return {
            type: 'element',
            tagName: 'div',
            properties: { className: ['table-scroll'] },
            children: [
              { type: 'element', tagName: 'span', properties: { className: ['table-hint'], ariaHidden: 'true' }, children: [{ type: 'text', value: '← 左右滑動睇全表 →' }] },
              {
                type: 'element',
                tagName: 'div',
                properties: { className: ['table-wrap'], tabIndex: 0, role: 'region', ariaLabel: '表格（可左右捲動）' },
                children: [child],
              },
            ],
          };
        }
        walk(child);
        return child;
      });
    };
    walk(tree);
  };
}

function adNode(position, slot) {
  const insProps = {
    className: ['adsbygoogle'],
    style: 'display:block;text-align:center',
    dataAdClient: ADSENSE.publisherId.trim(),
    dataAdFormat: 'fluid',
    dataAdLayout: 'in-article',
  };
  if (slot) insProps.dataAdSlot = slot;
  return {
    type: 'element',
    tagName: 'div',
    properties: { className: ['ad-slot', `ad-slot--${position}`], dataAdPosition: position },
    children: [
      { type: 'element', tagName: 'span', properties: { className: ['ad-label'] }, children: [{ type: 'text', value: '廣告' }] },
      { type: 'element', tagName: 'ins', properties: insProps, children: [] },
    ],
  };
}

/**
 * 文章內廣告位：引言（第一段）之後、以及中段 H2 之前。
 * ADSENSE.publisherId 留空時完全唔插入任何嘢。
 */
export function rehypeInArticleAds() {
  return (tree) => {
    if (!adsEnabled()) return;
    const kids = tree.children;
    const firstP = kids.findIndex((n) => n.type === 'element' && n.tagName === 'p');
    const h2s = kids.map((n, i) => (n.type === 'element' && n.tagName === 'h2' ? i : -1)).filter((i) => i >= 0);
    const inserts = [];
    if (firstP >= 0) inserts.push([firstP + 1, adNode('in-article-top', ADSENSE.slots.inArticleTop)]);
    if (h2s.length >= 3) inserts.push([h2s[Math.floor(h2s.length / 2)], adNode('in-article-mid', ADSENSE.slots.inArticleMid)]);
    inserts.sort((a, b) => b[0] - a[0]).forEach(([i, node]) => kids.splice(i, 0, node));
  };
}
