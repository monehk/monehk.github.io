#!/usr/bin/env python3
"""CLMOW — 共享常量与工具。

所有与时间、日期、类别、状态有关的规则都放在这里，
maintain_deals.py 与 build_site.py 共用，避免两处口径不一致。
"""
from __future__ import annotations

import os
import re
import sys
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

# ---------------------------------------------------------------- 时间口径
# 站点面向中文用户，所有“今天 / 最近 N 天”一律按北京时间算，
# 不受运行机器的本地时区（GitHub Actions 是 UTC）影响。
TZ = ZoneInfo("Asia/Shanghai")

TODAY_WINDOW_DAYS = 2      # 「今日最新」= 最近 48 小时
EXPIRING_DAYS = 7          # 「即将截止」标记阈值（<= 7 天）
CLOSING_WINDOW_DAYS = 30   # 「即将截止」分区展示 30 天内到期的活动
CLOSING_SLOTS = 10         # 「即将截止」热榜面板固定排 10 条（7 天内不足时用 8～30 天补足）
FRESH_SLOTS = 10           # 「最新收录」热榜面板固定 10 格
FRESH_PER_CATEGORY = 2     # 「最新收录」10 格里同一分类最多 2 条（防止某一类霸屏）
# 过期活动永久保留：作为 SEO 长尾落地页与查档页持续沉淀，任何条目都不再被删除。
ARCHIVE_RETENTION = "permanent"   # 写入 meta.json 的 archive_retention_days

# ---------------------------------------------------------------- 路径
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "deals.json"
META = ROOT / "data" / "meta.json"
SITEMAP = ROOT / "sitemap.xml"          # 根文件 = sitemap index
# 最简诊断版（无 xhtml:link）：只给本地 / 提交前排查抓取用。
# 写到 reports/（.gitignore 忽略、robots.txt 屏蔽），不再放在站点根目录——
# 它和分片 sitemap 是同一批 URL，留在根目录只会给爬虫多一份重复入口（140 KB）。
SITEMAP_PLAIN = ROOT / "reports" / "sitemap-plain.xml"
SITEMAP_SHARD_MAX = 450                  # 单个分片最多 450 条 URL（官方上限 50,000，留足余量）
SITEMAP_SHARD_RE = re.compile(r"^sitemap-(\d+)\.xml$")
OUT = ROOT / "index.html"
FAV_DIR = ROOT / "assets" / "fav"

SITE_URL = "https://clmow.github.io/"   # 2026-11-30 自定义域名 bricksub.com（GitHub Pages 自定义域 + Cloudflare 灰云 CNAME；2026-11-30 由上一自定义域名二次迁移）

OG_IMAGE = SITE_URL + "assets/og-cover.jpg"
OG_IMAGE_EN = SITE_URL + "assets/og-cover-en.jpg"

# 中文版的 hreflang 标记：2026-12-13 站长点单「hreflang zh-CN→zh」起用裸 zh（原 zh-CN）。
# zh-CN 只认大陆，裸 zh 让港台新马的中文搜索者也能落到中文页（Hark / Muse 同一口径）；
# x-default 仍指英文 /en/；<html lang> 与 JSON-LD 的 inLanguage 保持 zh-CN（那是内容语言，不是定向）。
# 页面 <head> 的 <link rel="alternate"> 与 sitemap 的 xhtml:link 都取自这一个常量，别再写死。
HREFLANG_ZH = "zh"

# 单条独立详情页：中文 /d/<id>/，英文 /en/d/<id>/（目录名就是条目 id）
DEALS_DIR = ROOT / "d"
DEALS_DIR_EN = ROOT / "en" / "d"

# 静态分类目录页：中文 /category/<slug>/，英文 /en/category/<slug>/
CATEGORY_DIR = ROOT / "category"
CATEGORY_DIR_EN = ROOT / "en" / "category"

# 归档列表页：中文 /archive/，英文 /en/archive/（列出全部已结束条目）
ARCHIVE_DIR = ROOT / "archive"
ARCHIVE_DIR_EN = ROOT / "en" / "archive"

# 常青指南页：中文 /guides/<slug>/，英文 /en/guides/<slug>/（2026-12-03 新增）
GUIDES_DIR = ROOT / "guides"
GUIDES_DIR_EN = ROOT / "en" / "guides"
# 指南 slug 清单：URL 不带年份（常青），标题里才写年份。
# 2026-12-03 追加两份 TopCashback × SIM 返利攻略（美区 Lyca / 英区 Lebara）。
# 2026-12-04 追加 OpenCode 免费模型指南（AI 分类）。
# 2026-12-05 追加 alwaysdata 终身免费托管指南（云分类）。
# 2026-12-05 追加 Google AI 订阅附带的 API 额度指南（AI 分类）。
# 2026-12-05 追加四大云免费额度对比（cloud 分类）。
# 2026-12-05 追加 AI 初创额度指南（AI 分类）。
# 2026-12-05 追加 Wajo Fo OG Fo 邀请指南（AI 分类，含站长推广链接）。
# 2026-12-05 追加 WinXDVD 圣诞日历 2026 指南（软件分类，限时活动，至 2026-12-28 PST）。
# 2026-12-07 追加 eSIM 提示 PDP 认证失败排障指南（eSIM 分类）。
# 2026-12-07 追加 POVNOMAD 2026 圣诞 eSIM 抽奖指南（eSIM 分类，限时活动，至 2026-12-24 12:00 CET）。
# 2026-12-07 追加 eSIM 机型兼容清单（eSIM 分类，双语文）。
# 2026-12-07：30 篇手写指南全部并入 content/guides/*.md；这里只剩排序用途（GUIDE_ORDER），
# 内容一律在 Markdown 里改。不在此列的新文章排在它们前面（按发布日倒序），见下方 GUIDE_SLUGS。
GUIDE_ORDER = (
    "topcashback-asda-mobile-uk-esim",
    "chatgpt-subscription-api-credits",
    "free-esim-trials",
    "change-wise-wisetag",
    "free-ai-api-credits",
    "topcashback-lyca-mobile-us",
    "topcashback-lebara-uk-esim",
    "google-workspace-turkey-domain",
    "opencode-free-models",
    "maya-referral-dito",
    "sendwave-uk-maya-first-transfer",
    "alwaysdata-free-plan",
    "cloud-free-tier-comparison",
    "google-ai-plan-api-credits",
    "ai-startup-credits",
    "winxdvd-christmas-giveaway",
    "makefun-real-earnings",
    "wajo-og-fo-invite",
    "esim-pdp-authentication-failure",
    "fix-esim-activation-errors-3-8-timeout",
    "free-test-esim-qr-codes",
    "google-ai-region-not-available",
    "reset-gemini-app-history",
    "claude-code-usage-limits",
    "wise-account-deactivated",
    "crypto-deposit-not-credited",
    "github-student-pack-rejected",
    "topcashback-missing-cashback-claim",
    "povnomad-advent-calendar",
    "esim-compatible-phones-devices-list",
)

# 2026-12-05 手机写作入口：content/guides/*.md（Pages CMS 写入）排在手写指南之后，见 md_guides.py。
from md_guides import load_md_guides, md_guide_slugs  # noqa: E402

# 新写的文章排在最前（新文章先看到），原 30 篇按 GUIDE_ORDER；文件被删的 slug 自动跳过
GUIDE_SLUGS = md_guide_slugs(GUIDE_ORDER) + tuple(s for s in GUIDE_ORDER if s in load_md_guides())


def guide_has_zh(slug: str) -> bool:
    """发布语言选「只英文」的指南不出中文页（/guides/<slug>/、中文合集 / 分类 / 详情页入口、sitemap 都不列）。"""
    g = load_md_guides().get(slug)
    return not (g and g.get("en_only"))


def guide_in(slug: str, lang: str) -> bool:
    """这篇指南有没有 lang 这一版页面。"""
    return guide_has_en(slug) if lang == "en" else guide_has_zh(slug)


def guide_has_en(slug: str) -> bool:
    """Markdown 指南没写英文版时只出中文页（不生成 /en/guides/<slug>/，sitemap 与 hreflang 也不列）。"""
    g = load_md_guides().get(slug)
    return not (g and g.get("zh_only"))

# 合规页（AdSense 审核要求）：中文 /about/，英文 /en/about/；slug 见 i18n.LEGAL_PAGES
LEGAL_SLUGS = ("about", "privacy", "disclosure")


def deal_path(deal_id: str, lang: str = "zh") -> str:
    """条目的站内相对路径（不带开头的斜杠）：`d/<id>/` 或 `en/d/<id>/`。"""
    return ("en/" if lang == "en" else "") + f"d/{deal_id}/"


def deal_url(deal_id: str, lang: str = "zh") -> str:
    return SITE_URL + deal_path(deal_id, lang)


def cat_path(slug: str, lang: str = "zh") -> str:
    """分类目录页的站内相对路径：`category/<slug>/` 或 `en/category/<slug>/`。"""
    return ("en/" if lang == "en" else "") + f"category/{slug}/"


def cat_url(slug: str, lang: str = "zh") -> str:
    return SITE_URL + cat_path(slug, lang)


def archive_path(lang: str = "zh") -> str:
    """归档列表页的站内相对路径：`archive/` 或 `en/archive/`。"""
    return ("en/" if lang == "en" else "") + "archive/"


def archive_url(lang: str = "zh") -> str:
    return SITE_URL + archive_path(lang)


def guide_path(slug: str, lang: str = "zh") -> str:
    """常青指南页的站内相对路径：`guides/<slug>/` 或 `en/guides/<slug>/`。"""
    return ("en/" if lang == "en" else "") + f"guides/{slug}/"


def guide_url(slug: str, lang: str = "zh") -> str:
    return SITE_URL + guide_path(slug, lang)


def guides_index_path(lang: str = "zh") -> str:
    """指南汇总页的站内相对路径：`guides/` 或 `en/guides/`（2026-12-03 新增）。"""
    return ("en/" if lang == "en" else "") + "guides/"


# 指南合集页每页几篇（build_site.GI_PER_PAGE 引用这里，sitemap 按同一口径列出 /guides/page/N/）
GUIDES_PER_PAGE = 9


def guides_index_url(lang: str = "zh") -> str:
    return SITE_URL + guides_index_path(lang)


def _sitemap_groups(deals: list[dict], today_iso: str, zh_only: set[str] | frozenset = frozenset()) -> list[list[dict]]:
    """把全站 URL 按「互为 hreflang 变体的一组」分组。

    zh_only：英文侧被 build_site.hold_back_broken 暂停的条目 id——只列中文详情页 URL，
    hreflang 只写 zh + x-default（与页面 <head> 一致）；首页 / 分类 / 归档的 lastmod
    只按中英都发布的条目算（它们不出现在那些列表里）。

    每一组里的中英两版 URL 必须落在同一个分片文件里：Google 对 sitemap index
    的要求是，被引用页面与它的 alternate 页面要在同一份 sitemap 中，
    否则这些 xhtml:link 注解会被整体忽略。分组后按组装箱，就不会把一对拆开。
    """
    groups: list[list[dict]] = []
    all_deals = deals
    deals = [d for d in deals if str(d.get("id") or "") not in zh_only]

    def add_pair(zh: str, en: str, lastmod: str, freq: str, prio_zh: str, prio_en: str) -> None:
        alts = [(HREFLANG_ZH, zh), ("en", en), ("x-default", en)]
        groups.append([
            {"loc": zh, "alts": alts, "lastmod": lastmod, "freq": freq, "prio": prio_zh},
            {"loc": en, "alts": alts, "lastmod": lastmod, "freq": freq, "prio": prio_en},
        ])

    # 首页：lastmod 取全站条目里最近一次核验 / 收录的日期（不再每次构建都写「今天」——
    # 每日重建时 Google 会因为 lastmod 天天变却没有实质改动而不再信任它）
    home_last = max((lastmod_of(d, today_iso) for d in deals), default=today_iso)
    add_pair(SITE_URL, SITE_URL + "en/", home_last, "daily", "1.0", "1.0")

    # 分类目录页：每个分类中英各一份，lastmod 取该分类里最新一次核验 / 收录的日期。
    # crypto 的分类页 2026-12-13 已删（站长「删」），不在 CAT_PAGE_SLUGS 里，这里自然不列。
    # 其余分类：在架 0 条时中英两条连同 hreflang 一起摘掉，有在架条目后自动恢复；
    # 页面本身仍 200，在架 0 时页面自己写 noindex, follow（同日站长点单「1234」，见
    # build_site.render_category_page），有货重建后自动回 index。
    live_cats = {str(d.get("category") or "") for d in all_deals if d.get("status") != "expired"}
    for slug in CAT_PAGE_SLUGS:
        if slug not in live_cats:
            continue
        cat_last = max(
            (lastmod_of(d, today_iso) for d in deals if d.get("category") == slug),
            default=today_iso,
        )
        # 目录页的 hreflang 用 HREFLANG_ZH（与全站首页 / 详情页 / 合规页及页面 <head> 声明一致）
        add_pair(cat_url(slug, "zh"), cat_url(slug, "en"), cat_last, "daily", "0.9", "0.7")

    # 归档列表页：/archive/ 与 /en/archive/，lastmod 取最后一条过期条目的核验 / 收录日
    archive_last = max(
        (lastmod_of(d, today_iso) for d in deals if d.get("status") == "expired"),
        default=today_iso,
    )
    add_pair(archive_url("zh"), archive_url("en"), archive_last, "weekly", "0.5", "0.4")

    # 常青指南页与指南汇总页：lastmod 与页面 JSON-LD 的 dateModified 同一口径
    # （max(published, verified)，见 guide_dates()），汇总页取各篇里最晚的一天。
    # hreflang 统一用 HREFLANG_ZH（2026-12-13 起是裸 zh；更早依次是 zh-Hans、zh-CN）。
    import i18n  # 延迟导入：i18n 不依赖本模块，但体量大

    GUIDES = dict(load_md_guides())  # 2026-12-07 起指南只来自 content/guides/*.md
    LEGAL_UPDATED = i18n.LEGAL_UPDATED
    LINKS_UPDATED = i18n.LINKS_UPDATED

    # 指南页渲染时拿得到 zh_only 条目（中文指南照常链过去），dateModified 同口径
    deals_by_id = {str(d.get("id") or ""): d for d in all_deals}
    guide_mods = {
        slug: guide_dates(GUIDES[slug], deals_by_id, today_iso)[2]
        for slug in GUIDE_SLUGS
        if slug in GUIDES
    }
    hub_last = max(guide_mods.values(), default=today_iso)
    gi_zh, gi_en = guides_index_url("zh"), guides_index_url("en")
    gi_alts = [(HREFLANG_ZH, gi_zh), ("en", gi_en), ("x-default", gi_en)]
    groups.append([
        {"loc": gi_zh, "alts": gi_alts, "lastmod": hub_last, "freq": "weekly", "prio": "0.9"},
        {"loc": gi_en, "alts": gi_alts, "lastmod": hub_last, "freq": "weekly", "prio": "0.8"},
    ])

    # 合集分页 /guides/page/N/（index, follow + 自指 canonical，2026-12-05 审计 L1 补进 sitemap）；
    # hreflang 只在对方语言也有同一页时才写，与页面 <head> 一致
    n_pages = {
        "zh": max(1, -(-sum(1 for s in GUIDE_SLUGS if guide_has_zh(s)) // GUIDES_PER_PAGE)),
        "en": max(1, -(-sum(1 for s in GUIDE_SLUGS if guide_has_en(s)) // GUIDES_PER_PAGE)),
    }
    for n in range(2, max(n_pages.values()) + 1):
        zh_p = gi_zh + f"page/{n}/" if n <= n_pages["zh"] else ""
        en_p = gi_en + f"page/{n}/" if n <= n_pages["en"] else ""
        alts = [(HREFLANG_ZH, zh_p), ("en", en_p), ("x-default", en_p)] if zh_p and en_p else []
        grp = []
        if zh_p:
            grp.append({"loc": zh_p, "alts": alts, "lastmod": hub_last, "freq": "weekly", "prio": "0.5"})
        if en_p:
            grp.append({"loc": en_p, "alts": alts, "lastmod": hub_last, "freq": "weekly", "prio": "0.4"})
        groups.append(grp)

    for slug in GUIDE_SLUGS:
        zh_url, en_url = guide_url(slug, "zh"), guide_url(slug, "en")
        alts = [(HREFLANG_ZH, zh_url), ("en", en_url), ("x-default", en_url)]
        g_last = guide_mods.get(slug, today_iso)
        if not guide_has_zh(slug):  # 只英文
            alts = [("en", en_url), ("x-default", en_url)]
            groups.append([{"loc": en_url, "alts": alts, "lastmod": g_last, "freq": "monthly", "prio": "0.7"}])
            continue
        if not guide_has_en(slug):
            alts = [(HREFLANG_ZH, zh_url), ("x-default", zh_url)]
            groups.append([{"loc": zh_url, "alts": alts, "lastmod": g_last, "freq": "monthly", "prio": "0.8"}])
            continue
        groups.append([
            {"loc": zh_url, "alts": alts, "lastmod": g_last, "freq": "monthly", "prio": "0.8"},
            {"loc": en_url, "alts": alts, "lastmod": g_last, "freq": "monthly", "prio": "0.7"},
        ])

    # 合规页：about / privacy / disclosure 中英各一份，lastmod 用 LEGAL_UPDATED（与页面 dateModified 一致）
    for slug in LEGAL_SLUGS:
        add_pair(
            SITE_URL + slug + "/", SITE_URL + "en/" + slug + "/",
            LEGAL_UPDATED, "monthly", "0.4", "0.3",
        )

    # 友链页：/links/ 与 /en/links/，lastmod 用 LINKS_UPDATED（与页面 dateModified 一致）
    add_pair(
        SITE_URL + "links/", SITE_URL + "en/links/",
        LINKS_UPDATED, "monthly", "0.4", "0.3",
    )

    for deal in all_deals:
        deal_id = str(deal.get("id") or "").strip()
        if not deal_id:
            continue
        # 条目内容最后一次被核验 / 收录的日期；两者都缺就用今天
        lastmod = lastmod_of(deal, today_iso)
        expired = deal.get("status") == "expired"
        freq, prio = ("yearly", "0.3") if expired else ("weekly", "0.6")
        if deal_id in zh_only:
            zh = deal_url(deal_id, "zh")
            groups.append([{"loc": zh, "alts": [(HREFLANG_ZH, zh), ("x-default", zh)],
                            "lastmod": lastmod, "freq": freq, "prio": prio}])
            continue
        add_pair(deal_url(deal_id, "zh"), deal_url(deal_id, "en"), lastmod, freq, prio, prio)

    return groups


def sitemap_shards() -> list[Path]:
    """当前落在仓库里的分片文件，按编号排序（sitemap-1.xml 在前）。"""
    found: list[tuple[int, Path]] = []
    for path in ROOT.glob("sitemap-*.xml"):
        m = SITEMAP_SHARD_RE.match(path.name)
        if m:
            found.append((int(m.group(1)), path))
    return [p for _, p in sorted(found)]


def _urlset_xml(entries: list[dict]) -> str:
    parts = [
        '<?xml version="1.0" encoding="UTF-8"?>\n',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n',
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n',
    ]
    for e in entries:
        parts.append("  <url>\n")
        parts.append(f"    <loc>{e['loc']}</loc>\n")
        for h, href in e["alts"]:
            parts.append(f'    <xhtml:link rel="alternate" hreflang="{h}" href="{href}"/>\n')
        parts.append(f"    <lastmod>{e['lastmod']}</lastmod>\n")
        parts.append(f"    <changefreq>{e['freq']}</changefreq>\n")
        parts.append(f"    <priority>{e['prio']}</priority>\n")
        parts.append("  </url>\n")
    parts.append("</urlset>\n")
    return "".join(parts)


def write_sitemap(deals: list[dict], today: date | None = None,
                  zh_only: set[str] | frozenset = frozenset()) -> Path:
    """写根 sitemap.xml（sitemap index）+ 分片 sitemap-N.xml + 精简版 sitemap-plain.xml。

    根 sitemap.xml 只做索引，指向 sitemap-1.xml、sitemap-2.xml…（每片 <= 450 条 URL），
    分片里保留完整字段：head 的 hreflang 三件套（xhtml:link）、lastmod、changefreq、priority；
    一条条目的中英两版永远分在同一片，hreflang 注解才有效。
    sitemap-plain.xml 是全站同一批 URL 的最简结构版（只有 loc + lastmod），
    体积最小，用来排查 Google 是否因 xhtml:link 复杂度或文件体积拒抓。

    maintain_deals.py（每轮巡检）与 build_site.py（每次构建）都调这里，
    保证「数据里有多少条」与「sitemap 里有多少个详情页」永远一致；
    已过期条目同样保留在 sitemap 里：它们是长期有效的查档页。
    """
    day = today or today_local()
    today_iso = day.isoformat()
    groups = _sitemap_groups(deals, today_iso, zh_only)

    # 按组装箱：呼应同一页面的中英两版不会被拆到两片
    shards: list[list[dict]] = [[]]
    for group in groups:
        if shards[-1] and len(shards[-1]) + len(group) > SITEMAP_SHARD_MAX:
            shards.append([])
        shards[-1].extend(group)

    for i, entries in enumerate(shards, 1):
        (ROOT / f"sitemap-{i}.xml").write_text(_urlset_xml(entries), encoding="utf-8")

    # 条目变少时分片数会减少：删掉上一次留下、这一次没再写到的多余分片
    for num, path in [(int(SITEMAP_SHARD_RE.match(p.name).group(1)), p) for p in sitemap_shards()]:
        if num > len(shards):
            path.unlink()

    index = [
        '<?xml version="1.0" encoding="UTF-8"?>\n',
        '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n',
    ]
    for i, entries in enumerate(shards, 1):
        index.append("  <sitemap>\n")
        index.append(f"    <loc>{SITE_URL}sitemap-{i}.xml</loc>\n")
        index.append(f"    <lastmod>{max(e['lastmod'] for e in entries)}</lastmod>\n")
        index.append("  </sitemap>\n")
    index.append("</sitemapindex>\n")
    SITEMAP.write_text("".join(index), encoding="utf-8")

    plain = [
        '<?xml version="1.0" encoding="UTF-8"?>\n',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n',
    ]
    for entries in shards:
        for e in entries:
            plain.append(f"  <url><loc>{e['loc']}</loc><lastmod>{e['lastmod']}</lastmod></url>\n")
    plain.append("</urlset>\n")
    SITEMAP_PLAIN.parent.mkdir(parents=True, exist_ok=True)
    SITEMAP_PLAIN.write_text("".join(plain), encoding="utf-8")

    return SITEMAP


# ---------------------------------------------------------------- 类别
# label 用于详情面板展示；search 是搜索索引里额外补上的中文别名。
CAT_META = {
    "ai": {"label": "AI 工具大全", "search": "AI 工具 AI 工具大全 人工智能 免费额度 credits"},
    "crypto": {"label": "Crypto 空投与积分", "search": "Crypto 空投 积分 加密货币 交易奖励"},
    "bank": {"label": "海外银行·U卡·跨境汇款", "search": "银行 银行卡 汇款 U卡 海外银行 跨境汇款"},
    "cloud": {"label": "全球 VPS · 云 · 域名", "search": "云 VPS 云服务 云资源 免费实例 域名 免费域名 domain"},
    "esim": {"label": "全球 eSIM 指南", "search": "eSIM 流量 指南 漫游"},
    "software": {"label": "软件与数字服务", "search": "软件 数字服务 学生优惠"},
}

# 2026-12-13 站长「删」：币圈分类页下架——/category/crypto/ 与 /en/category/crypto/ 构建时不再生成
# （线上变 404）。数据层不动：14 条 category: crypto 的历史条目照旧（详情页 URL 不动、照常可开可搜），
# CAT_META 里也留着 crypto（详情页小徽标、搜索索引的分类别名、CMS 表单要靠它）。
# 凡是要落到分类列表页的地方（生成分类页 / 分类切换胶囊 / 归档页分类胶囊 / sitemap / 详情页面包屑 /
# 指南页底 CTA）都改认这一份「真的有页面」的分类表，别再按 CAT_META 铺。
CAT_PAGE_SLUGS = tuple(s for s in CAT_META if s != "crypto")


# ---------------------------------------------------------------- 违禁词
# 2026-12-05 用户：任何页面都不能出现「站长」。构建产物里出现就停站（build_site.check_banned_words），
# 数据层面由 maintain_deals 先按下表改写（防止 deals-kb 快照或旧数据整份覆盖回来）。
BANNED_WORDS = ("站长",)
BANNED_REWRITE = (
    ("站长指示", "编辑决定"),
    ("站长本人", "编辑本人"),
    ("的站长", "的站点运营者"),
    ("站长", "编辑"),
)


def scrub_banned(text: str) -> str:
    """把一段文字里的违禁词按 BANNED_REWRITE 改写（先长后短）。"""
    for old, new in BANNED_REWRITE:
        text = text.replace(old, new)
    return text


def has_banned(text: object) -> bool:
    return any(w in str(text or "") for w in BANNED_WORDS)


def now_local() -> datetime:
    """北京时间的「现在」。CLMOW_NOW=ISO 时刻（如 2026-12-23T06:00:00+08:00）可钉死构建时刻，
    供 Python 参考构建与 Astro 构建逐文件对比用；正常构建不设。"""
    pinned = os.environ.get("CLMOW_NOW", "").strip()
    if pinned:
        stamp = datetime.fromisoformat(pinned)
        if stamp.tzinfo is None:
            stamp = stamp.replace(tzinfo=TZ)
        return stamp.astimezone(TZ)
    return datetime.now(TZ)


def today_local() -> date:
    """北京时间下的“今天”（随 CLMOW_NOW 钉死）。"""
    return now_local().date()


def parse_date(value: str | None) -> date | None:
    """把 YYYY-MM-DD 解析成 date；空值或格式不对返回 None。"""
    if not value:
        return None
    try:
        return datetime.strptime(str(value), "%Y-%m-%d").date()
    except ValueError:
        return None


_URL_WS = re.compile(r"\s")


def http_url(value: object) -> str:
    """只放行 http:// 与 https:// 开头的完整链接（不含空白），返回原串；不合规返回空串。

    build_site.safe_url（渲染前的兜底）与 md_deals（手机条目并入前）共用这一条规则
    （2026-12-07 停站护栏批 #3）：以前 md_deals 只查 startswith("http")，
    `javascript:` / `httpfoo` 都能并进数据，要到下一次构建 validate 才发现——
    手机表单保存成功、编辑在 CMS 里却看不到任何提示。
    """
    s = ("" if value is None else str(value)).strip()
    if not s or _URL_WS.search(s):
        return ""
    low = s.lower()
    return s if low.startswith("http://") or low.startswith("https://") else ""


def date_range_problem(start: object, end: object) -> str:
    """start / end 的格式与先后检查（与 build_site.validate 同一套口径），返回问题描述；没问题返回空串。

    md_deals 并入前用它挡住「start 晚于 end / 日期格式不对」的条目（2026-12-07 #3），
    否则这类条目会一路进 deals.json，直到下一次构建把整站停掉。
    """
    raw_start = ("" if start is None else str(start)).strip()
    raw_end = ("" if end is None else str(end)).strip()
    d_start, d_end = parse_date(raw_start), parse_date(raw_end)
    if raw_start and not d_start:
        return f"start 日期格式不对（{raw_start}）"
    if raw_end and not d_end:
        return f"end 日期格式不对（{raw_end}）"
    if d_start and d_end and d_end < d_start:
        return "end 早于 start"
    return ""


def short_date(value: str | None) -> str:
    d = parse_date(value)
    return f"{d.month}月{d.day}日" if d else ""


def compute_status(deal: dict, today: date) -> str:
    """active / expiring_soon（<=7 天）/ expired。"""
    end = parse_date(deal.get("end", ""))
    if end and end < today:
        return "expired"
    if end and (end - today).days <= EXPIRING_DAYS:
        return "expiring_soon"
    return "active"


def added_date(deal: dict) -> str:
    """条目的入库日期（YYYY-MM-DD）——「新收录」筛选与展示的唯一口径。

    added_at 是带时分的入库时间，added 是展示用的日期；两者必须落在同一天。
    """
    return str(deal.get("added_at") or deal.get("added") or "")[:10]


def lastmod_of(deal: dict, fallback: str = "") -> str:
    """条目 / 分类页的 lastmod：只返回能解析的 YYYY-MM-DD。

    last_verified 可能是「待核实」这类占位文案（maintain_deals.py 给新条目的默认值），
    直接塞进 <lastmod> / JSON-LD 的 dateModified 会写出非日期，搜索引擎会把整条记录判为无效。
    先试 last_verified，再退回入库日期，都不行才用 fallback（没给就用今天，北京时间）。
    """
    for raw in (deal.get("last_verified"), added_date(deal)):
        text = str(raw or "").strip()[:10]
        if text and parse_date(text):
            return text
    return fallback or today_local().isoformat()


def guide_dates(guide: dict, deals_by_id: dict, today_iso: str) -> tuple[str, str, str]:
    """常青指南的 (published, verified, modified)，页面 JSON-LD 与 sitemap 共用同一口径。

    - 文章式（layout == "prose"）：verified 取指南自己写的核验日；
    - 榜单式：verified 取页面引用的全部条目里最新的 last_verified；
    - published 由指南自己给；modified = max(published, verified, guide["modified"])，不会出现「改动早于发布」。
    - modified（可选）：只做删改、没重新核验事实时填当天，sitemap lastmod 与 dateModified 跟着走，
      页面上的「核验日」仍是 verified。
    """
    if guide.get("layout") == "prose":
        verified = str(guide.get("verified") or "")
        if not parse_date(verified):
            # 2026-12-05 审计 M3：文章式指南的核验日必须写明，不再回退成构建当天
            raise SystemExit(f"✗ 指南 {guide.get('slug')} 缺少有效的 verified（YYYY-MM-DD）")
        published = str(guide.get("published") or verified)
    else:
        ids: list[str] = []
        for sec in guide.get("sections", []):
            if sec.get("key") == "changes":
                ids += [str(c.get("id")) for c in sec.get("changes", [])]
            else:
                ids += [str(it.get("id")) for it in sec.get("items", [])]
        dates = [
            str((deals_by_id.get(i) or {}).get("last_verified") or "")[:10]
            for i in dict.fromkeys(ids)
        ]
        dates = [d for d in dates if parse_date(d)]
        verified = max(dates) if dates else today_iso
        published = str(guide.get("published") or "2026-12-03")
    edited = str(guide.get("modified") or "")
    return published, verified, max(published, verified, edited if parse_date(edited) else "")


def ensure_added_at(deals: list[dict], when: datetime | None = None) -> bool:
    """补齐入库相关字段（added_at / added），返回是否改动。

    「新收录」要按入库先后排，而 added 只精确到日期、同一批往往几十条并列，
    所以每条需要一份带时分的 added_at。新条目入库时（维护 / 构建）自动补，
    人工往 deals.json 里追加也不用记着填。

    added（展示用的 YYYY-MM-DD）也要一起兜底：只写了 added_at 的条目，
    卡片底部会渲染成空的「收录 · 」。回填顺序是 added_at 的日期部分，
    两者都缺时再用当天（北京时间）。

    两个字段还会互相对齐：added 是人工登记的入库日期，added_at 的日期部分
    必须等于它。历史上一次性回填脚本按 commit 时间写过 added_at，把 26 条
    老条目记成了「今天」，卡片显示「收录 11-13」却排在真正的新条目前面。
    这里发现日期不一致就把 added_at 归一到 added 当天 00:00（北京时间），
    让筛选、排序、展示三处永远同一个日期。
    """
    now = when or now_local()
    stamp = now.isoformat(timespec="seconds")
    fallback_day = now.date().isoformat()
    changed = False
    for deal in deals:
        if not deal.get("added_at"):
            deal["added_at"] = stamp
            changed = True
        if not deal.get("added"):
            deal["added"] = added_date(deal) or fallback_day
            changed = True
        day = str(deal.get("added"))[:10]
        if day and str(deal["added_at"])[:10] != day:
            deal["added_at"] = day + "T00:00:00+08:00"
            changed = True
    return changed


def value_expected(deal: dict) -> float:
    """排行榜用的“可预期价值”。

    「最高 $2,000」这类抽奖 / 阶梯任务的 value_num 是上限，
    直接拿来排名会把随机奖励排到真实到手的现金奖励前面，
    因此这类条目在数据里单独给 value_expected（实际期望值），
    没有填写的条目退回 value_num。
    """
    value = deal.get("value_expected")
    if isinstance(value, (int, float)):
        return float(value)
    return value_num_live(deal)


_VALUE_WARNED: set[str] = set()


def value_num_live(deal: dict) -> float:
    """排序 / 排名 / 金色价值样式用的 value_num：已结束条目按 0 计。

    2026-12-03 起 maintain_deals.py 不再把过期条目的 value_num 改写成 0（原值留在数据里，
    截止日延期、条目恢复进行中时价值、gold 样式与排名都能自动回来）；
    「过期就不参与价值排序」这件事改由这里按 status 判断，页面输出与以前一致。

    2026-12-07（#4）：value_num 不是数字（「面值 50」之类）时按 0 计并只提醒一次，
    不再把 ValueError 冒到排序 / 打分里去炸掉整次构建。
    """
    if deal.get("status") == "expired":
        return 0.0
    raw = deal.get("value_num")
    if raw is None or raw == "":
        return 0.0
    try:
        return float(raw)
    except (TypeError, ValueError):
        key = f"{deal.get('id')}|{raw!r}"
        if key not in _VALUE_WARNED:
            _VALUE_WARNED.add(key)
            print(
                f"  ! 条目 {deal.get('id') or '?'} 的 value_num 不是数字（{raw!r}），按 0 排序，请修数据",
                file=sys.stderr,
            )
        return 0.0


# ---------------------------------------------------------------- 去重键 dedup_key
# 格式 brand|category|market|offer_type，全部小写 ASCII，四段都不为空：
#   brand       品牌规范 slug（共用同一张表的标定值，见 BRAND_SLUGS）
#   category    六个分类之一（ai / crypto / bank / cloud / esim / software）
#               保留分类是为了让「同一家银行的存款奖」与「同一家交易所的空投」
#               不会因为品牌相同撞成同一条。
#   market      国家 / 地区代号，ISO 3166-1 alpha-2 小写（gb、us、ae…），多市场按
#               字母序用 - 连接；全球 = global，多区不定 = multi，
#               EEA / 亚太 / 东南亚 / 亚洲另有 eea、apac、sea、asia。
#               子区域（us-la、jp-tyo、cn-4837）一律收绠到国家级，子区域差异留在
#               offer_type 里，否则同一个活动换城市就会绕过判重。
#   offer_type  活动本身的 slug：条目 id 去掉开头的品牌 / 来源站 / 市场标记后的剩余部分。
MARKET_TAGS = {
    "全球": ["GLOBAL"], "全球站": ["GLOBAL"], "全球/国际站": ["GLOBAL"],
    "全球/按发卡地": ["GLOBAL"], "全球/中国站": ["GLOBAL"], "全球/中国区": ["GLOBAL"],
    "中国区/全球": ["GLOBAL"], "中国区/国际版": ["GLOBAL"], "瑞士/全球": ["GLOBAL"],
    "英区": ["GB"], "仅限美国": ["US"], "美区": ["US"], "中国区": ["CN"],
    "日区": ["JP"], "日本区": ["JP"], "香港": ["HK"], "澳门": ["MO"],
    "阿联酋": ["AE"], "韩区": ["KR"], "印度区": ["IN"], "泰区": ["TH"],
    "新加坡": ["SG"], "缅区": ["MM"], "菲区": ["PH"], "澳区": ["AU"],
    "法区": ["FR"], "德区": ["DE"], "荷区": ["NL"], "波区": ["PL"],
    "克区": ["HR"], "爱尔兰": ["IE"], "沙特": ["SA"], "卡塔尔": ["QA"],
    "黎巴嫩": ["LB"], "阿根廷": ["AR"], "挪威": ["NO"], "多米尼加": ["DO"], "马来": ["MY"], "印尼": ["ID"], "秘鲁": ["PE"],
    "越南": ["VN"], "越南区": ["VN"], "巴西": ["BR"], "巴西区": ["BR"],
    "塞区": ["CY"], "东南亚": ["SEA"],
    "亚太发卡": ["APAC"], "亚洲 12 国": ["ASIA"], "欧区": ["EEA"],
    "EEA 欧区": ["EEA"], "欧区 17 国": ["EEA"], "欧洲+英国": ["EEA", "GB"],
    "多区": ["MULTI"], "美区/多区": ["MULTI"], "非美 47 国": ["MULTI"],
    "美/加区": ["US", "CA"], "美区/日本": ["US", "JP"], "美区/欧区": ["US", "EEA"],
    "英区/欧区": ["GB", "EEA"], "美/英/欧区": ["US", "GB", "EEA"],
    "英/美/加/澳": ["GB", "US", "CA", "AU"], "美/加/日/新/墨/澳": ["US", "CA", "JP", "SG", "MX", "AU"],
    "日/韩/美/加/澳/印": ["JP", "KR", "US", "CA", "AU", "IN"], "日区/韩区": ["JP", "KR"],
    "台/泰/马/越": ["TW", "TH", "MY", "VN"],
}

# 品牌规范 slug：中文名、带符号或容易拆错的名字在这里定死，其余走默认规则
# （品牌名第一个 ASCII 词，取不到就用 id 的第一个词）。
BRAND_SLUGS = {
    "中信银行": "citic", "中国工商银行": "icbc", "中国银行": "boc",
    "中国联通": "unicom", "中国电信香港 CTExcel": "ctexcel",
    "中国电信 星辰": "teleagent", "平安数字银行（PingAnDB）": "pingandb",
    "螞蟻銀行（澳門）": "antbank", "阿里云国际站": "alibabacloud", "阿里云": "aliyun",
    "腾讯云": "tencentcloud", "腾讯云 TokenHub": "tencentcloud",
    "腾讯云 WorkBuddy": "tencentcloud", "百度智能云千帆": "baidu-qianfan",
    "联通云（CUCloud）": "cucloud", "网易 UU 远程": "netease-uu",
    "华为云 CodeArts": "huaweicloud", "智谱 AutoClaw（澳龙）": "zhipu",
    "阶跃星辰 StepFun": "stepfun", "小米 MiMo": "xiaomi", "小米 × Google": "xiaomi",
    "さくらのAI Engine": "sakura-ai", "超算互联网 SCNet": "scnet", "七牛云": "qiniu",
    "ModelScope 魔搭 × AMD": "modelscope", "八达通 Octopus": "octopus",
    "我们WON모바일 (Woori Bank)": "wooriwon-mobile", "U.S. Bank": "usbank",
    "E*TRADE": "etrade", "J.P. Morgan Personal Investing": "jpmorgan",
    "Charles Schwab": "schwab", "Bank of America": "bofa", "Wells Fargo": "wellsfargo",
    "first direct": "firstdirect", "Co-operative Bank": "coop-bank",
    "Al Rajhi Bank": "alrajhi", "e& UAE (etisalat)": "eand", "e& UAE": "eand",
    "Y!mobile": "ymobile", "Y!mobile（Yahoo!ショッピング店）": "ymobile",
    "UQ mobile": "uq-mobile", "UQ mobile（KDDI）": "uq-mobile",
    "LG HelloVision Hello Mobile": "hellomobile", "LG AI Research": "lgai",
    "Kite × Bitrefill": "kite", "GigSky × Visa": "gigsky", "GigSky": "gigsky",
    "SoSIM（和记电讯 3HK）": "sosim", "SoSIM (3HK)": "sosim", "True Corporation": "true",
    "Apple Card（Goldman Sachs 发行）": "apple", "Rakuten × Alliant Credit Union": "rakuten",
    "Amazon Music": "amazon", "Google Cloud": "google", "Google Gemini": "google",
    "Google Flow": "google", "Microsoft Azure": "microsoft", "Nous Research": "nous",
    "Cognition / Poke": "cognition", "American Express": "amex", "A1 Hrvatska": "a1",
    "TD Bank": "td", "Citizens Bank": "citizens", "Ally Bank": "ally", "PNC Bank": "pnc", "KT M mobile": "kt", "kt M mobile": "kt",
    "T-Mobile": "tmobile", "Google Fi": "googlefi", "U Mobile": "umobile",
    "Yoho Mobile": "yoho", "TextNow": "textnow", "MobiFone": "mobifone",
}

MARKET_TOKENS = {
    "us", "uk", "gb", "cn", "hk", "mo", "tw", "jp", "kr", "sg", "my", "th",
    "vn", "ph", "id", "in", "mm", "lb", "qa", "ae", "sa", "il", "au", "nz",
    "ca", "mx", "br", "pe", "ch", "ie", "nl", "be", "pl", "cz", "sk", "hu",
    "ro", "hr", "de", "fr", "es", "it", "pt", "at", "dk", "se", "fi", "no",
    "gr", "ee", "lt", "lv", "bg", "cy", "mt", "tr", "eg", "eu", "eea", "sea",
    "apac", "asia", "global", "multi", "la", "tyo", "las", "4837",
}
SOURCE_PREFIXES = {"nodeseek", "vps-taxi", "reddit", "hackernews", "hn", "tg", "telegram"}
OFFER_STOP = {"bank", "card", "app", "official", "com", "www"}


def _tokens(text: str) -> list[str]:
    return [t for t in re.split(r"[^a-z0-9]+", str(text or "").lower()) if t]


def market_codes(deal: dict) -> list[str]:
    """从标题开头的 [区域] 标签取市场代号；取不到时退回 regions 字段的标签写法。"""
    text = str(deal.get("title") or "")
    match = re.match(r"^\s*[\[【]([^\]】]{1,32})[\]】]", text)
    tag = match.group(1).strip() if match else ""
    if tag in MARKET_TAGS:
        return MARKET_TAGS[tag]
    if tag:
        # 标签写成其它组合时按分隔符拆开逐段翻译，漏掉的段直接忽略
        codes: list[str] = []
        for piece in re.split(r"[/、，,+＋]", tag):
            piece = piece.strip()
            if piece in MARKET_TAGS:
                codes.extend(MARKET_TAGS[piece])
                continue
            for key, val in MARKET_TAGS.items():
                if not key.endswith("国") and piece.startswith(key):
                    codes.extend(val)
                    break
        if codes:
            return codes
    return ["MULTI"]


def market_code(deal: dict) -> str:
    codes = market_codes(deal)
    if "GLOBAL" in codes:
        return "global"
    if "MULTI" in codes or not codes:
        return "multi"
    return "-".join(sorted({c.lower() for c in codes}))


def brand_slug(deal: dict) -> str:
    brand = str(deal.get("brand") or "").strip()
    if brand in BRAND_SLUGS:
        return BRAND_SLUGS[brand]
    words = [w for w in _tokens(brand) if w not in MARKET_TOKENS and len(w) > 1]
    if not words:
        words = [w for w in _tokens(brand) if w not in MARKET_TOKENS]
    if words:
        slug = "-".join(words[:2])
        return slug if len(slug) <= 12 else words[0]
    ids = _tokens(deal.get("id"))
    return ids[0] if ids else "unknown"


def offer_slug(deal: dict, brand: str | None = None) -> str:
    """活动 slug：id 去掉开头的品牌 / 来源站 / 市场 / 通用词。"""
    brand = brand or brand_slug(deal)
    compact = brand.replace("-", "")
    tokens = _tokens(deal.get("id"))
    drop = set(_tokens(brand)) | MARKET_TOKENS | SOURCE_PREFIXES | OFFER_STOP

    # 品牌被 id 拆成几段（brand=eyesmobile，id=eyes-mobile-…）或只写了品牌前半（tencent / tencentcloud）
    # 时，只去掉「连起来仍是品牌前缀」的那一串开头 token；原来用子串判断（tokens[0] in compact），
    # 会把 eyes-mobile-l-special 里的「l」也当成品牌吃掉（eyesmobile 里含字母 l）。
    acc = ""
    while tokens:
        tok = tokens[0]
        if tok in drop:
            tokens.pop(0)
            acc = ""
            continue
        if compact.startswith(acc + tok):
            acc += tok
            tokens.pop(0)
            continue
        break
    slug = "-".join(tokens)
    return slug or "-".join(_tokens(deal.get("id"))) or "offer"


def dedup_key(deal: dict) -> str:
    """brand|category|market|offer_type；四个字段都不为空，可直接入库。"""
    brand = brand_slug(deal)
    category = str(deal.get("category") or "").strip().lower() or "unknown"
    return "|".join([brand, category, market_code(deal), offer_slug(deal, brand)])
