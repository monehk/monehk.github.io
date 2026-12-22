#!/usr/bin/env python3
"""CLMOW — 结构化数据体检（JSON-LD）。

构建产物里每一段 `<script type="application/ld+json">` 都必须是合法 JSON，
而且关键类型的字段要齐：

  · 详情页（`d/<id>/`、`en/d/<id>/`）：必须有 WebPage + Article + BreadcrumbList；2026-12-05 起**不得**出现
    Product / Offer（优惠不是在售商品，GSC 商家信息会报缺运费 / 退货政策）；
    2026-12-06 起 HowTo 全部退役（Google 已下线该富结果），统一由 Article 承担；
  · 全站：任何页面都不得出现 Product / Offer；BreadcrumbList 每项 item 必须以 https://bricksub.com/ 开头；
  · 分类目录页（`category/<slug>/`、`en/category/<slug>/`）：CollectionPage + ItemList；
  · 常青指南页（`guides/<slug>/`、`en/guides/<slug>/`）：Article + BreadcrumbList；只发一种语言的文章给缺的那版写的
    noindex 跳转占位页豁免（同 d/ 的跳转页）；
    带对比表（`.gd-table`）的榜单式指南还必须有 ItemList（推荐条目逐条带 position / name /
    url 指向站内详情页）；两种指南都不得出现 Product / Offer。
  · 首页（`/`、`/en/`）：ItemList；站点名由根首页唯一的 WebSite 节点承担——中文首页必须声明
    `name`（CLMOW）与 `alternateName`（含CLMOW / bricksub.com），英文首页不得再声明第二个 WebSite，
    只允许用 isPartOf 引用根域 `https://bricksub.com/#website`；任何页面的 WebSite 引用都必须是这个 @id。

为什么单独一个脚本：手写模板里少一个逗号、某个字段拼出了 `</script>`、
或者 HowTo 只在部分页面生成，肉眼看不出来，Google 那边却是静默不收录。
build_site.py 每次构建都会调用 `check_jsonld()`，不通过直接拒绝发布；
也可以单独跑：

    python3 scripts/check_schema.py          # 体检现有产物
    python3 scripts/check_schema.py --list   # 顺便列出每页的结构化数据类型
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

from common import SITE_URL  # 2026-12-20：canonical 换成 clmow.github.io，前缀与备用名跟着 SITE_URL 走，不再写死旧域名
BREADCRUMB_PREFIX = SITE_URL

# 站点名（Google SERP 的站点名）：只在根首页声明一个 WebSite 节点，@id 固定；其余页面只能引用。
# 与 build_site.py 的 SITE_WEB_ID / SITE_WEB_NAME / SITE_WEB_ALT 保持一致，改动两边一起改。
WEB_ID = BREADCRUMB_PREFIX + "#website"
WEB_NAME = "CLMOW"
WEB_ALT = ("CLMOW", "clmow.github.io")

_LD_RE = re.compile(
    r'<script type="application/ld\+json">(.*?)</script>', re.S
)


_DESC_RE = re.compile(r'<meta name="description" content="([^"]*)"')
_MONTH = (
    r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?"
    r"|Sep(?:t|tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)"
)
# 2026-12-05 审计：只抓 2026-12-28 会漏掉 12/28、12 月 28 日、28 Dec / Dec 28 这几种写法，一并收进来。
# M/D 前后不能贴着数字、斜杠、小数点或货币符号（「$7.50/30 天」「24/7」「5/10/15GB」「40/43」不算日期）。
_DATE_RE = re.compile(
    r"20\d\d-\d\d-\d\d"
    r"|(?<![\d/.$£€¥])(?:0?[1-9]|1[0-2])/(?:0?[1-9]|[12]\d|3[01])(?![\d/%])"
    r"|\d{1,2}\s*月\s*\d{1,2}\s*[日号]"
    r"|\b\d{1,2} " + _MONTH + r"\b"
    r"|\b" + _MONTH + r"\.? \d{1,2}(?![\d:])\b"
)
# 截止 / 起止日属于优惠事实，允许写进描述；核验日、「某天仍在线」这类会过期的日期不允许
_DEADLINE_CUE = re.compile(r"(至|截至|截止|到|前|起|until|till|through|ends?|by|before|from)\s*$", re.I)
# 全树扫描（**/index.html、rglob 之类）要跳过的目录。
# build/ 是 staged 构建的临时树：慢机器上构建被杀会留下 build/stage/，它整份是站点产物的副本，
# 扫进来只会报一堆指向副本的假错误（2026-12-06 两个任务都撞上过）。
_SCAN_SKIP = ("build/", "scripts/", "docs/", "content/", "reports/", ".")


def desc_date_issues(root: Path = ROOT) -> tuple[list[str], list[str]]:
    """meta description 里写死的日期（2026-12-05 审计 M3）。

    返回 (errors, warnings)：指南 / 分类 / 首页 / 归档 / 合规页出现非截止类日期 → error（构建失败）；
    详情页里的日期多是活动起止日（事实），只统计为 warning，供人工抽查。
    """
    errors: list[str] = []
    warnings: list[str] = []
    for page in sorted(root.glob("**/index.html")):
        rel = page.relative_to(root).as_posix()
        if rel.startswith(_SCAN_SKIP):
            continue
        m = _DESC_RE.search(page.read_text(encoding="utf-8"))
        if not m:
            continue
        text = m.group(1)
        for hit in _DATE_RE.finditer(text):
            if _DEADLINE_CUE.search(text[max(0, hit.start() - 12): hit.start()]):
                continue
            msg = f"{rel}：meta description 写死了日期 {hit.group(0)}（改从 verified 渲染或删掉）"
            (warnings if rel.startswith(("d/", "en/d/")) else errors).append(msg)
            break
    return errors, warnings


def ld_blocks(page_html: str) -> list[str]:
    return _LD_RE.findall(page_html)


def _types(node: object) -> set[str]:
    """递归收集一段 JSON-LD 里出现的所有 @type。"""
    found: set[str] = set()
    if isinstance(node, dict):
        t = node.get("@type")
        if isinstance(t, str):
            found.add(t)
        elif isinstance(t, list):
            found.update(str(x) for x in t)
        for value in node.values():
            found |= _types(value)
    elif isinstance(node, list):
        for value in node:
            found |= _types(value)
    return found


def _article_errors(node: dict) -> list[str]:
    """详情页 Article：GSC 的文章富结果要求 headline / 日期 / 作者 / 发布者 / 主实体。"""
    errs: list[str] = []
    for key in ("headline", "description"):
        if not str(node.get(key) or "").strip():
            errs.append(f"Article 缺字段 {key}")
    for key in ("datePublished", "dateModified"):
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", str(node.get(key) or "")):
            errs.append(f"Article 的 {key} 不是 YYYY-MM-DD")
    # author 允许署名到人（2026-12-07 指南署 Rob，@type=Person）：Organization 或 Person，名字不能空；
    # publisher 仍是站点本身的 Organization。
    for key, kinds in (("author", ("Organization", "Person")), ("publisher", ("Organization",))):
        org = node.get(key)
        if (
            not isinstance(org, dict)
            or org.get("@type") not in kinds
            or not str(org.get("name") or "").strip()
        ):
            errs.append(f"Article 的 {key} 不是 {'/'.join(kinds)} 或缺 name")
    pub = node.get("publisher")
    if isinstance(pub, dict):
        logo = pub.get("logo")
        if not (isinstance(logo, dict) and str(logo.get("url") or "").startswith("https://")):
            errs.append("Article 的 publisher 缺 https logo")
    me = node.get("mainEntityOfPage")
    me_url = me.get("@id") if isinstance(me, dict) else str(me or "")
    if not str(me_url).startswith("https://"):
        errs.append("Article 的 mainEntityOfPage 不是完整网址")
    return errs


def _guide_itemlist_errors(node: dict) -> list[str]:
    """指南页的 ItemList：每条都要能落到一个站内详情页（`/d/<id>/` 或 `/en/d/<id>/`）。

    - 元素必须是 ListItem，position 从 1 连续递增；
    - name 非空，url 是 https 绝对地址且路径里带 `/d/`；
    - numberOfItems 若写了就必须等于实际条数，url 不能重复（重复等于把同一家数了两遍）。
    """
    errs: list[str] = []
    elems = node.get("itemListElement")
    if not isinstance(elems, list) or not elems:
        return ["ItemList 的 itemListElement 为空"]
    declared = node.get("numberOfItems")
    if declared is not None and declared != len(elems):
        errs.append(f"ItemList 的 numberOfItems={declared} 与实际 {len(elems)} 条不符")
    seen: set[str] = set()
    for i, el in enumerate(elems, start=1):
        if not isinstance(el, dict):
            errs.append(f"ItemList 第 {i} 条不是对象")
            continue
        if el.get("@type") != "ListItem":
            errs.append(f"ItemList 第 {i} 条 @type 不是 ListItem")
        if el.get("position") != i:
            errs.append(f"ItemList 第 {i} 条 position 不是 {i}（{el.get('position')!r}）")
        if not str(el.get("name") or "").strip():
            errs.append(f"ItemList 第 {i} 条缺 name")
        url = str(el.get("url") or "")
        if not url.startswith("https://"):
            errs.append(f"ItemList 第 {i} 条的 url 不是 https 绝对地址：{url!r}")
        elif "/d/" not in url:
            errs.append(f"ItemList 第 {i} 条的 url 没指向详情页：{url!r}")
        elif url in seen:
            errs.append(f"ItemList 第 {i} 条的 url 重复：{url}")
        seen.add(url)
    return errs


def _guides_index_itemlist_errors(node: dict) -> list[str]:
    """指南汇总页的 ItemList：每条指向一篇文章式页面（`/guides/<slug>/` 或 `/en/guides/<slug>/`）。

    与指南正文的 ItemList 不同，这里列的是指南本身而不是优惠条目，所以 url 必须带 `/guides/`
    且不能指回汇总页自己；position 连续、name 非空、url 不重复。
    """
    errs: list[str] = []
    elems = node.get("itemListElement")
    if not isinstance(elems, list) or not elems:
        return ["ItemList 的 itemListElement 为空"]
    declared = node.get("numberOfItems")
    if declared is not None and declared != len(elems):
        errs.append(f"ItemList 的 numberOfItems={declared} 与实际 {len(elems)} 条不符")
    seen: set[str] = set()
    for i, el in enumerate(elems, start=1):
        if not isinstance(el, dict):
            errs.append(f"ItemList 第 {i} 条不是对象")
            continue
        if el.get("@type") != "ListItem":
            errs.append(f"ItemList 第 {i} 条 @type 不是 ListItem")
        if el.get("position") != i:
            errs.append(f"ItemList 第 {i} 条 position 不是 {i}（{el.get('position')!r}）")
        if not str(el.get("name") or "").strip():
            errs.append(f"ItemList 第 {i} 条缺 name")
        url = str(el.get("url") or "")
        if not url.startswith("https://"):
            errs.append(f"ItemList 第 {i} 条的 url 不是 https 绝对地址：{url!r}")
        elif "/guides/" not in url:
            errs.append(f"ItemList 第 {i} 条的 url 没指向指南页：{url!r}")
        elif not url.rstrip("/").split("/guides/")[-1]:
            errs.append(f"ItemList 第 {i} 条的 url 指回了汇总页自己：{url!r}")
        elif url in seen:
            errs.append(f"ItemList 第 {i} 条的 url 重复：{url}")
        seen.add(url)
    return errs


def _walk_type(node: object, wanted: str) -> list[dict]:
    """从一段 JSON-LD 里找出所有 @type == wanted 的对象。"""
    out: list[dict] = []
    if isinstance(node, dict):
        t = node.get("@type")
        if t == wanted or (isinstance(t, list) and wanted in t):
            out.append(node)
        for value in node.values():
            out += _walk_type(value, wanted)
    elif isinstance(node, list):
        for value in node:
            out += _walk_type(value, wanted)
    return out


def check_jsonld(
    root: Path = ROOT,
    expected_article: dict[str, bool] | None = None,
    expected_offer: dict[str, str] | None = None,
) -> list[str]:
    """扫全部生成的 HTML，返回错误列表（空列表 = 全部通过）。

    expected_offer：保留参数以兼容调用方；2026-12-05 起详情页一律不得有 Product / Offer，不再按免费 / 付费区分。
    2026-12-06 起详情页必须带 Article（不再是 HowTo）。
    """
    expected = expected_article or {}
    errors: list[str] = []

    pages: list[Path] = []
    for rel in ("index.html", "en/index.html"):
        p = root / rel
        if p.exists():
            pages.append(p)
    for pattern in ("d/*/index.html", "en/d/*/index.html", "category/*/index.html", "en/category/*/index.html"):
        pages += sorted(root.glob(pattern))
    # 归档列表页：/archive/ 与 /en/archive/
    for rel in ("archive/index.html", "en/archive/index.html"):
        p = root / rel
        if p.exists():
            pages.append(p)
    # 合规页：/about/ /privacy/ /disclosure/ 与 /en/ 下的三份；友链页：/links/ 与 /en/links/
    for slug in ("about", "privacy", "disclosure", "links"):
        for rel in (f"{slug}/index.html", f"en/{slug}/index.html"):
            p = root / rel
            if p.exists():
                pages.append(p)
    # 常青指南页：/guides/<slug>/ 与 /en/guides/<slug>/，以及两张汇总页
    for rel in root.glob("guides/*/index.html"):
        pages.append(rel)
    for rel in root.glob("en/guides/*/index.html"):
        pages.append(rel)
    for rel in ("guides/index.html", "en/guides/index.html"):
        p = root / rel
        if p.exists():
            pages.append(p)

    if not pages:
        return ["没有找到任何 HTML 产物（先跑 build_site.py）"]

    for page in pages:
        rel = page.relative_to(root).as_posix()
        text = page.read_text(encoding="utf-8")
        # 跳转占位页（noindex + meta refresh）没有结构化数据，豁免：
        #   · d/、en/d/：data/redirects.json 生成的旧地址跳转；
        #   · guides/<slug>/、en/guides/<slug>/：只发一种语言的指南给缺的那一版写的跳转（2026-12-08 审计 C-1，
        #     不豁免的话「只中文」或中英结构对不上的文章会让整站构建失败）。
        is_stub = 'http-equiv="refresh"' in text and "noindex" in text
        if is_stub and (rel.startswith(("d/", "en/d/")) or re.fullmatch(r"(en/)?guides/[a-z0-9-]+/index\.html", rel)):
            continue
        blocks = ld_blocks(text)
        if not blocks:
            errors.append(f"{rel}：没有任何 application/ld+json")
            continue
        # JSON-LD 原文不许出现未转义的 "<"：标题里的 "<!--<script" 会让 <script> 吞到页尾，
        # 整页正文被吃进 JSON-LD → 白屏（build_site.ld_json 统一转成 \u003c，2026-12-07 N-P1-A）。
        for i, raw in enumerate(blocks, start=1):
            if "<" in raw:
                errors.append(
                    f"{rel} 第 {i} 段 JSON-LD 原文含未转义的 <（会吞掉后续 DOM，应走 build_site.ld_json）"
                )
        objects: list[dict] = []
        for i, raw in enumerate(blocks, start=1):
            try:
                parsed = json.loads(raw)
            except json.JSONDecodeError as exc:
                errors.append(f"{rel} 第 {i} 段 JSON-LD 不是合法 JSON：{exc}")
                continue
            for node in parsed if isinstance(parsed, list) else [parsed]:
                if isinstance(node, dict) and "schema.org" not in str(node.get("@context", "")):
                    errors.append(f"{rel} 第 {i} 段 JSON-LD 缺 schema.org 的 @context")
                objects.append(node)

        types: set[str] = set()
        for node in objects:
            types |= _types(node)

        # 全站：任何页面都不得输出 Product / Offer（2026-12-05 GSC 商家信息报错）
        for banned in ("Product", "Offer"):
            if banned in types and not rel.startswith(("d/", "en/d/")):
                errors.append(f"{rel}：不应带 {banned} 结构化数据")
        # 全站：BreadcrumbList 每一项的 item 必须是 https://bricksub.com/ 开头的完整网址
        # （2026-12-05 GSC 面包屑报错：首页项曾是相对地址 "/" / "/en/"）。没有 item 的末项不查。
        for crumb in [n for node in objects for n in _walk_type(node, "BreadcrumbList")]:
            elems = crumb.get("itemListElement")
            for el in elems if isinstance(elems, list) else []:
                if isinstance(el, dict) and "item" not in el and rel.startswith(("d/", "en/d/")):
                    # 2026-12-05 审计：详情页面包屑末项也要带 item（当前页网址）
                    errors.append(f"{rel}：BreadcrumbList 第 {el.get('position')} 项缺 item")
                if not isinstance(el, dict) or "item" not in el:
                    continue
                item = el["item"]
                url = item.get("@id", "") if isinstance(item, dict) else str(item or "")
                if not url.startswith(BREADCRUMB_PREFIX):
                    errors.append(
                        f"{rel}：BreadcrumbList 第 {el.get('position')} 项的 item 不是完整网址：{url!r}"
                    )

        if rel.startswith(("d/", "en/d/")):
            # 2026-12-05 GSC「商家信息」：优惠详情页不是在售商品，不得出现 Product / Offer，
            # WebPage.mainEntity 也不能再指向 #product。
            for banned in ("Product", "Offer"):
                if banned in types:
                    errors.append(f"{rel}：详情页不应带 {banned} 结构化数据")
            for page_node in [n for node in objects for n in _walk_type(node, "WebPage")]:
                main = page_node.get("mainEntity")
                ref = main.get("@id", "") if isinstance(main, dict) else ""
                if ref.endswith("#product"):
                    errors.append(f"{rel}：WebPage.mainEntity 仍指向 #product")
            if "WebPage" not in types:
                errors.append(f"{rel}：缺 WebPage")
            # 2026-12-06 站长要求：详情页不再输出 HowTo（Google 已下线 HowTo 富结果），
            # 统一改成 Article；Product / Offer 继续全站禁止。
            if "HowTo" in types:
                errors.append(f"{rel}：详情页不应再带 HowTo 结构化数据")
            articles = [n for node in objects for n in _walk_type(node, "Article")]
            if expected.get(rel) and not articles:
                errors.append(f"{rel}：详情页缺少 Article 结构化数据")
            for article in articles:
                errors += [f"{rel}：{msg}" for msg in _article_errors(article)]
            if "BreadcrumbList" not in types:
                errors.append(f"{rel}：缺 BreadcrumbList")
        elif rel.split("/")[0] in ("about", "privacy", "disclosure", "links") or (
            rel.startswith("en/") and rel.split("/")[1] in ("about", "privacy", "disclosure", "links")
        ):
            # 合规页与友链页只要一段 WebPage + BreadcrumbList（没有列表、没有 Offer）
            for wanted in ("WebPage", "BreadcrumbList"):
                if wanted not in types:
                    errors.append(f"{rel}：缺 {wanted}")
        elif rel in ("guides/index.html", "en/guides/index.html"):
            # 指南汇总页：CollectionPage + ItemList + BreadcrumbList，不挂 Article（它只是目录），
            # 也不得出现 Product / Offer。
            for wanted in ("CollectionPage", "ItemList", "BreadcrumbList"):
                if wanted not in types:
                    errors.append(f"{rel}：缺 {wanted}")
            for banned in ("Product", "Offer", "Article"):
                if banned in types:
                    errors.append(f"{rel}：指南汇总页不应带 {banned} 结构化数据")
            lists = [n for node in objects for n in _walk_type(node, "ItemList")]
            for lst in lists:
                errors += [f"{rel}：{msg}" for msg in _guides_index_itemlist_errors(lst)]
        elif "/guides/" in rel or rel.startswith("guides/"):
            # 指南页：Article + BreadcrumbList 是通用要求。榜单式指南（页面上有 .gd-table）
            # 必须带 ItemList；文章式指南（如 Wise Wisetag 操作页）没有可列的榜单，不硬塞。
            for wanted in ("Article", "BreadcrumbList"):
                if wanted not in types:
                    errors.append(f"{rel}：缺 {wanted}")
            for banned in ("Product", "Offer"):
                if banned in types:
                    errors.append(f"{rel}：指南页不应带 {banned} 结构化数据")
            if 'class="gd-table"' in text and "ItemList" not in types:
                errors.append(f"{rel}：有对比表但缺 ItemList 结构化数据")
            # 工具型指南（2026-12-08）：页面里有 data-esimqr 就必须带 FAQPage + WebApplication，
            # 否则搜索引擎看不到「这是个工具」，也不会把 FAQ 当富结果候选。
            if "data-esimqr" in text:
                for wanted in ("FAQPage", "WebApplication"):
                    if wanted not in types:
                        errors.append(f"{rel}：工具型指南缺 {wanted} 结构化数据")
            lists = [n for node in objects for n in _walk_type(node, "ItemList")]
            for lst in lists:
                errors += [f"{rel}：{msg}" for msg in _guide_itemlist_errors(lst)]
        elif "/category/" in rel or rel.startswith("category/") or rel in (
            "archive/index.html", "en/archive/index.html"
        ):
            # 2026-12-09：分类清零后分类页不再输出 ItemList（空列表没有可列条目）；
            # 页面自己标了 cat-empty 的（分类页）允许整段缺席，有条目时仍必须给非空 ItemList。
            empty_cat = rel.startswith(("category/", "en/category/")) and 'class="cat-empty"' in text
            for wanted in (("CollectionPage", "BreadcrumbList") if empty_cat
                           else ("CollectionPage", "ItemList", "BreadcrumbList")):
                if wanted not in types:
                    errors.append(f"{rel}：缺 {wanted}")
            lists = [n for node in objects for n in _walk_type(node, "ItemList")]
            for lst in lists:
                if not isinstance(lst.get("itemListElement"), list) or not lst["itemListElement"]:
                    errors.append(f"{rel}：ItemList 的 itemListElement 为空")
        else:
            for wanted in ("WebSite", "ItemList"):
                if wanted not in types:
                    errors.append(f"{rel}：缺 {wanted}")
        # 全站：WebSite 引用（isPartOf）必须落到根首页声明的那个唯一节点上，否则引用悬空。
        bad_refs = {
            n.get("@id")
            for node in objects
            for n in _walk_type(node, "WebSite")
            if "name" not in n and "url" not in n and n.get("@id") != WEB_ID
        }
        for bad_ref in sorted(x for x in bad_refs if isinstance(x, str)):
            errors.append(f"{rel}：isPartOf 指向的 WebSite @id 不存在：{bad_ref!r}")

        if rel in ("index.html", "en/index.html"):
            # Google 每个 hostname 只认一个站点名，/en/ 是子目录不单独起名；
            # 两个首页共用根域 #website 这一个实体（见 build_site.py 站点身份一节）。
            declared = [n for node in objects for n in _walk_type(node, "WebSite") if "name" in n or "url" in n]
            if rel == "index.html":
                if len(declared) != 1:
                    errors.append(f"{rel}：应有且仅有一个声明式 WebSite 节点，实际 {len(declared)} 个")
                for site in declared:
                    if site.get("@type") != "WebSite":
                        continue
                    if site.get("@id") != WEB_ID:
                        errors.append(f"{rel}：WebSite @id 不是 {WEB_ID}：{site.get('@id')!r}")
                    if site.get("name") != WEB_NAME:
                        errors.append(f"{rel}：WebSite name 不是 {WEB_NAME}：{site.get('name')!r}")
                    alt = site.get("alternateName")
                    alts = alt if isinstance(alt, list) else [alt]
                    for wanted_alt in WEB_ALT:
                        if wanted_alt not in alts:
                            errors.append(f"{rel}：WebSite alternateName 缺 {wanted_alt}")
                    if not str(site.get("url") or "").startswith(BREADCRUMB_PREFIX):
                        errors.append(f"{rel}：WebSite url 不是 {BREADCRUMB_PREFIX} 起头：{site.get('url')!r}")
            else:
                # 英文首页：不得再声明第二个 WebSite（会和根域站点名打架），只能 isPartOf 引用。
                if declared:
                    errors.append(f"{rel}：不应再声明 WebSite 节点（站点名只放根首页），实际 {len(declared)} 个")
                if not any(
                    n.get("@id") == WEB_ID
                    for page_node in objects
                    for n in [page_node.get("isPartOf")]
                    if isinstance(n, dict)
                ):
                    errors.append(f"{rel}：CollectionPage.isPartOf 未指向 {WEB_ID}")

    errors += desc_date_issues(root)[0]
    return errors


def expected_article(deals: list[dict], en_map: dict) -> dict[str, bool]:
    """每个详情页（中文 + 英文、在架 + 已归档）都必须带 Article。"""
    out: dict[str, bool] = {}
    for deal in deals:
        deal_id = deal["id"]
        out[f"d/{deal_id}/index.html"] = True
        out[f"en/d/{deal_id}/index.html"] = True
    return out


# 需要花钱的两类门槛（与 build_site.PAID_COSTS 一致）
PAID_COSTS = ("需要充值", "需要交易量")


def expected_offer(deals: list[dict]) -> dict[str, str]:
    """每个详情页应有的报价形态：免费 / 试用 / 邀请类 → "free"，需要充值 / 交易量 → "paid"。"""
    out: dict[str, str] = {}
    for deal in deals:
        kind = "paid" if str(deal.get("cost") or "") in PAID_COSTS else "free"
        out[f"d/{deal['id']}/index.html"] = kind
        out[f"en/d/{deal['id']}/index.html"] = kind
    return out


def main() -> None:
    list_mode = "--list" in sys.argv
    deals = json.loads((ROOT / "data" / "deals.json").read_text(encoding="utf-8"))
    en_map = json.loads((ROOT / "data" / "deals_en.json").read_text(encoding="utf-8")) \
        if (ROOT / "data" / "deals_en.json").exists() else {}
    errors = check_jsonld(ROOT, expected_article(deals, en_map), expected_offer(deals))
    if list_mode:
        for page in sorted(ROOT.glob("d/*/index.html"))[:1] + sorted(ROOT.glob("category/*/index.html"))[:1]:
            text = page.read_text(encoding="utf-8")
            kinds: set[str] = set()
            for raw in ld_blocks(text):
                try:
                    kinds |= _types(json.loads(raw))
                except json.JSONDecodeError:
                    kinds.add("（解析失败）")
            print(f"  {page.relative_to(ROOT).as_posix()}：{', '.join(sorted(kinds))}")
    date_warn = desc_date_issues(ROOT)[1]
    if date_warn:
        print(f"  ! 详情页描述里带日期（多为活动起止日，仅提示）：{len(date_warn)} 页，例 {date_warn[0]}")
    if errors:
        print(f"结构化数据体检未通过：{len(errors)} 个问题", file=sys.stderr)
        for line in errors[:40]:
            print("  · " + line, file=sys.stderr)
        raise SystemExit(1)
    total = len(list(ROOT.glob("d/*/index.html"))) + len(list(ROOT.glob("en/d/*/index.html")))
    cats = len(list(ROOT.glob("category/*/index.html"))) + len(list(ROOT.glob("en/category/*/index.html")))
    guides = sum(
        1 for pat in ("guides/*/index.html", "en/guides/*/index.html") for p in ROOT.glob(pat)
        if 'http-equiv="refresh"' not in p.read_text(encoding="utf-8")  # 跳转占位页不算
    )
    print(
        f"JSON-LD 全部合法：{total} 个详情页（WebPage + Article + Breadcrumb，无 HowTo/Product/Offer）、{cats} 个分类目录页、"
        f"{guides} 个常青指南页（Article + Breadcrumb）、2 个指南汇总页（CollectionPage + ItemList）、"
        f"2 个归档列表页、2 个首页（站点名 CLMOW（备用 CLMOW / bricksub.com） 由根域唯一 WebSite 节点承担）"
    )


if __name__ == "__main__":
    main()
