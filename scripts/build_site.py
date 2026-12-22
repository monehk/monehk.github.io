#!/usr/bin/env python3
"""CLMOW — 静态页面生成器。

读取 data/deals.json 与 data/meta.json，生成纯静态 index.html
（卡片全部是真实 HTML，方便搜索引擎抓取；筛选 / 手风琴 / 折叠由 app.js 增强）。

工程要点：
  · 时区统一北京时间（见 scripts/common.py）；
  · 分类区渲染完整 12 字段卡片，每个活动只出现一次（#deal-<id>）；首页每个分类只内联
    按 S 分排序的前 24 条（再加四个聚合分区用到的条目），其余由分类目录页承接；
  · 顶部热榜板（新收录 / 高价值榜 | 即将截止 / 抽奖）与各分区用精简跳转卡，
    点一下滚到分类区那张卡片并展开，这样 index.html 不重复三遍详情；
  · 所有图标抽成一份 <svg> sprite，卡片里只剩 <use href="#i-xxx">；
  · 搜索文本单独写成 /data/search-index.<lang>.json，首页只挂一个带内容哈希的地址，
    打开搜索弹窗时 app.js 才按需 fetch（首屏不再背这 70 KB）；
  · 单语渲染：`/` 只输出中文、`/en/` 只输出英文，不再内联 <span class="t-zh">/…t-en> 双份文案；
    文案仍以 (中文, English) 成对维护在 scripts/i18n.py，构建时按页面语言取一侧；
  · 图标在构建时下载成 assets/fav/<domain>.webp（48×48，透明通道），境内直连 GitHub Pages 即可显示。
"""
from __future__ import annotations

import csv
import hashlib
import html
import io
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
import urllib.parse
import urllib.request
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

from common import (  # noqa: E402
    GUIDES_PER_PAGE,
    BANNED_WORDS,
    guide_dates,
    value_num_live,
    ARCHIVE_DIR,
    ARCHIVE_DIR_EN,
    CAT_META,
    CAT_PAGE_SLUGS,
    CATEGORY_DIR,
    CATEGORY_DIR_EN,
    CLOSING_SLOTS,
    CLOSING_WINDOW_DAYS,
    DATA,
    DEALS_DIR,
    DEALS_DIR_EN,
    EXPIRING_DAYS,
    FAV_DIR,
    FRESH_PER_CATEGORY,
    FRESH_SLOTS,
    GUIDE_ORDER,
    GUIDE_SLUGS,
    HREFLANG_ZH,
    guide_has_en,
    guide_has_zh,
    guide_in,
    load_md_guides,
    md_guide_slugs,
    GUIDES_DIR,
    GUIDES_DIR_EN,
    META,
    OG_IMAGE,
    OG_IMAGE_EN,
    OUT,
    SITE_URL,
    TODAY_WINDOW_DAYS,
    TZ,
    added_date,
    archive_path,
    archive_url,
    cat_path,
    cat_url,
    compute_status,
    date_range_problem,
    deal_path,
    deal_url,
    ensure_added_at,
    guide_path,
    guide_url,
    guides_index_path,
    guides_index_url,
    http_url,
    lastmod_of,
    now_local,
    parse_date,
    short_date,
    sitemap_shards,
    today_local,
    value_expected,
    write_sitemap,
)
from i18n import (  # noqa: E402
    CATEGORY_PAGE,
    CAT_FAQ,
    CAT_SECTIONS,
    ascii_punct,
    CAT_EN,
    COST_EN,
    LEGAL_LINKS,
    LEGAL_PAGES,
    LEGAL_UPDATED,
    LINKS_PAGE,
    LINKS_SITES,
    LINKS_UPDATED,
    LINKBIO_LINKS,
    LINKBIO_PAGE,
    LINKBIO_TG_INVITE,
    LINKBIO_UPDATED,
    U,
    load_en,
    short_date_en,
    upair,
)
from check_schema import check_jsonld, expected_article, expected_offer  # noqa: E402
from check_brand_titles import hits as brand_title_hits  # noqa: E402
from eligibility import eligibility_entries, unknown_platforms  # noqa: E402
from md_guides import TOOL_CFG_DEFAULT, REL_KICK  # noqa: E402

# 英文版页面：/en/index.html（纯英文 DOM），中文首页 /index.html（纯中文 DOM）。
# 两页各自独立，语言切换直接跳转；老外链 /?lang=en 由 <head> 里的极短脚本转到 /en/。
EN_OUT = ROOT / "en" / "index.html"

try:
    from PIL import Image
except ImportError:  # Pillow 缺失时图标退化为字母块，不阻塞构建
    Image = None  # type: ignore[assignment]

FAV_UA = "Mozilla/5.0 (compatible; YangMaoBot/1.0; +https://bricksub.com/)"
FAV_SIZE = 48
FAV_QUALITY = 82
FAV_METHOD = 6

# 图标失败缓存（2026-12-06）：下载失败的域名每轮都会重走全部候选地址 + 首页解析，
# 一轮白等约 24 秒。失败结果记在 assets/fav/.failed.json（随仓库提交，CI 才能复用），
# 7 天内不再重试；成功或 TTL 到期后自动清掉重试。
FAV_FAIL_CACHE = FAV_DIR / ".failed.json"
FAV_FAIL_TTL_HOURS = 24 * 7

# 不用站点图标的域名：它自己的 favicon 不是自己的 Logo。nodaroo.com 首页把
# <link rel="icon"> 指向 horizon.embernix.org（另一家主机商 Horizon Hosting），
# 各大 favicon 服务也镜像了这张图，装上就是把别人的牌子挂到我们卡片上。
FAV_SKIP = {"nodaroo.com"}

# Cookie 同意开关：2026-12-03 起站内接入 GA4（Google Analytics 4，衡量 ID G-QJ0YZR8S9P），
# 所以改成 "1"：consent.js / consent.min.css 跟着每一页走，页脚出现「Cookie 设置」入口，
# 欧洲（EU/EEA/UK/CH）首次来访的访客先看到面板；已同意 / 已拒绝的访客不会再被重复打扰。
# 非同意地区（含中国大陆、北美等）默认加载 GA4，做了选择的访客一律按选择办。
CONSENT_REQUIRED = "1"

# ------------------------------------------------ 站点身份（Google 站点名 / 图标）
# Google 每个 hostname（域或子域）只认一个站点名，而且不支持子目录级：/en/ 是子目录，
# 只能沿用根域的名字。所以两个首页共用同一个 WebSite 节点——@id 固定在根域 #website，
# name 用主名 CLMOW，alternateName 依次给出中文名与域名，让 Google 自己挑。
# /en/ 不再单独声明另一个站名的 WebSite（那会跟根域的站点名互相打架，
# Google 打架时直接退回平台名 GitHub）。改主名只需要动这三行。
SITE_WEB_ID = SITE_URL + "#website"
# 2026-12-07 站长第二次拍板：主名改回 CLMOW（与域名一致）——JSON-LD 的 WebSite name 与
# 全站 og:site_name（中英统一）都取这个常量；<title>、H1、页头 Logo、页脚与 Organization 用
# 各自语言的内容名（CLMOW / CLMOW）。2026-12-12 站长下令「站内旧英文品牌全改 CLMOW」，
# 英文内容名换成 CLMOW，alternateName 里的旧英文名同时撤掉。
SITE_WEB_NAME = "CLMOW"
# 备用名顺序有意义：Google 按顺序挑写得最像站点名的那个，中文名在前、英文名随后。
SITE_WEB_ALT = ["CLMOW", "clmow.github.io"]


def ld_json(obj, **kw) -> str:
    r"""JSON-LD 序列化：json.dumps 之后把 < > & 转成 \u003c \u003e \u0026。

    JSON 解析器读回来还是原字符，HTML 解析器却不会再把这些序列当标签。
    以前只替换 "</"：标题里出现 "<!--<script" 时，<script> 会一直吞到页尾，
    整页正文被吃进 JSON-LD → 白屏（构建 rc=0，2026-12-07 审计 N-P1-A）。
    全站 8 处 JSON-LD 只从这一个函数出口，不要再单独 json.dumps。
    """
    return (
        json.dumps(obj, ensure_ascii=False, **kw)
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
    )

# ------------------------------------------------ 首页瘦身（2026-11-21 第七轮定稿）
# 分类区只内联按 S 分排序的前 N 条，其余全部交给分类目录页 /category/<slug>/ 承接；
# 四个聚合分区（新收录 / 高价值榜 / 即将截止 / 抽奖）用到的条目另外并入对应分类，
# 保证点跳转卡一定能滚到那张卡（#deal-<id> 必须存在）。
# 验收口径：首页 gzip ≤ 250KB、DOM ≤ 1.3 万、CLS = 0。
# 排序设置（2026-12-08 进 CMS）：content/settings/ranking.yml，缺项 / 非法值按这里的默认值
RANK_DEFAULTS: dict[str, tuple[float, float, float]] = {  # 键: (默认, 最小, 最大)
    "value_tier_worth": (1.5, 0, 10), "stale_days": (90, 1, 3650), "disputed_tiers": (2, 0, 20),
    "far_tiers": (1, 0, 20), "soon_days": (7, 0, 90), "soon_bonus": (8, 0, 99), "utility_bonus": (4, 0, 99),
    "cost_free": (0, 0, 20), "cost_trial": (1, 0, 20), "cost_invite": (2, 0, 20), "cost_topup": (3, 0, 20),
    "cost_volume": (3, 0, 20), "kyc_none": (0, 0, 20), "kyc_cn_ok": (0, 0, 20), "kyc_cn_ok_extra": (1, 0, 20),
    "kyc_foreign_only": (2, 0, 20), "diversity_top": (10, 0, 100), "diversity_per_provider": (2, 1, 100),
    "home_cat_cards": (24, 1, 200), "home_archive_cards": (8, 0, 200),
}
_RANK_INT = {k for k in RANK_DEFAULTS if k != "value_tier_worth"}


def load_rank_settings() -> dict:
    cfg: dict = {k: v[0] for k, v in RANK_DEFAULTS.items()}
    cfg["en_kyc_neutral"] = True
    path = ROOT / "content" / "settings" / "ranking.yml"
    try:
        import yaml  # type: ignore
        raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {} if path.exists() else {}
    except Exception as exc:  # 文件写坏了：整站照默认值排，不停更
        print(f"::warning file=content/settings/ranking.yml::排序设置读不了（{exc}），全部按默认值", file=sys.stderr)
        raw = {}
    if not isinstance(raw, dict):
        raw = {}
    for k, (dflt, lo, hi) in RANK_DEFAULTS.items():
        v = raw.get(k)
        if v in (None, ""):
            continue
        try:
            num = float(v)
        except (TypeError, ValueError):
            num = None
        if num is None or isinstance(v, bool) or not lo <= num <= hi or (k in _RANK_INT and num != int(num)):
            print(f"::warning file=content/settings/ranking.yml::{k} 填的「{v}」不合法（{lo:g}–{hi:g}），按默认 {dflt}", file=sys.stderr)
            continue
        cfg[k] = int(num) if k in _RANK_INT else num
    if isinstance(raw.get("en_kyc_neutral"), bool):
        cfg["en_kyc_neutral"] = raw["en_kyc_neutral"]
    return cfg


RANK = load_rank_settings()
HOME_CAT_CARDS = RANK["home_cat_cards"]
HOME_ARCHIVE_CARDS = RANK["home_archive_cards"]

# 搜索索引里只收导语的头一小段：整段导语占 ~30K 字、gzip 多 +20KB，而常见关键词
# （开户 / 试用 / 邀请 等）几乎都出现在前 60 个字内；截到前 N 字后「开户」「试用」
# 这类词的命中条数与全文入库时一致，页尾体积却只多 ~7KB。
SEARCH_HIGHLIGHT_CHARS = 40

# 评分解释表：构建时落到 reports/score_explain.csv，只做内部回测用，
# 不进 sitemap、不被任何页面链接，也不进仓库（.gitignore + robots.txt 双保险）。
SCORE_REPORT = ROOT / "reports" / "score_explain.csv"

# ------------------------------------------------------- 两枚 3D 质感小徽标
# 按 Jun 的参考图手绘：都靠「多层实色 + 渐变」堆出立体感，14–16px 下要的还是
# 一块完整的色块轮廓，所以线条都取整、不留发丝细节。两枚的渐变统一放在页面里
# 唯一的 <defs> 容器（见 vector_defs()），symbol 里只引用 vs- / hg- 前缀的 id。
#
# 已核验：圆润厚实的浅金/琥珀盾面 + 右下方一块焦糖厚边（就是把盾面整条路径平移
# 1.35/0.95 垫在后面）+ 内凹浅描边槽 + 居中纯白对勾（自带暖棕投影与上缘高光）。
# 2026-12-01 晚：原来是天蓝盾（#6399FF），在全站暖橙主题里是唯一一块冷色，
# 按 Jun「全站不放过每一个元素」改成暖金盾，与「截止」沙漏同族但更偏金。
_SHIELD_PATH = (
    'M5.4 3.6Q12 1.95 18.6 3.6Q20 4.25 20 5.9L20 11.9C20 16.5 16.7 19.45 12.35 21.45'
    'Q12 21.6 11.65 21.45C7.3 19.45 4 16.5 4 11.9L4 5.9Q4 4.25 5.4 3.6Z'
)
_SHIELD_INNER = (
    f'<path d="{_SHIELD_PATH}" fill="url(#vs-side)" stroke="none" transform="translate(1.35 .95)"/>'
    f'<path d="{_SHIELD_PATH}" fill="url(#vs-face)" stroke="none"/>'
    '<path d="M5.95 5.5Q12 4.05 18.05 5.5Q18.75 5.85 18.75 6.85L18.75 11.85C18.75 15.6 16.05 18.15 12 20.2'
    'C7.95 18.15 5.25 15.6 5.25 11.85L5.25 6.85Q5.25 5.85 5.95 5.5Z"'
    ' fill="none" stroke="#FFE6C2" stroke-opacity=".7" stroke-width=".6"/>'
    '<path d="M6.55 6.55Q12 5.25 17.45 6.55Q18.05 6.85 18.05 7.65L18.05 11.8C18.05 15.05 15.5 17.35 12 19.2'
    'C8.5 17.35 5.95 15.05 5.95 11.8L5.95 7.65Q5.95 6.85 6.55 6.55Z"'
    ' fill="none" stroke="#8A3B06" stroke-opacity=".18" stroke-width=".5"/>'
    '<path d="M7.55 12.95 10.25 15.65 16.1 9.1" stroke="#7A390C" stroke-opacity=".34" stroke-width="3.5"'
    ' fill="none" transform="translate(.28 .72)"/>'
    '<path d="M7.55 12.95 10.25 15.65 16.1 9.1" stroke="#FFFFFF" stroke-width="2.6" fill="none"/>'
    '<path d="M7.55 12.95 10.1 15.4 15.95 8.9" stroke="#FFFFFF" stroke-opacity=".5" stroke-width=".95"'
    ' fill="none" transform="translate(-.3 -.32)"/>'
)

# 截止徽标：整体顺时针倾斜 12° 的暖橘木框沙漏——上下两块陶土橙圆角盘 + 两根立柱，
# 中间玻璃腔（淡蓝白、带白色高光弧），上腔未流完的沙 + 中间细沙流 + 下腔沙堆。
# 截止：沙漏（2026-12-01 Jun #28602「截止徽标重绘」）。
# 原来是枚倾斜 12° 的 3D 玻璃沙漏（木框渐变 + 玻璃高光 + 沙面渐变），在 12–13px 的小徽标里
# 只剩一团糊影。现在换成与 _SYMBOLS 同一套焦糖双色线稿：盖子/玻璃体走 currentColor（容器给
# #9A4A10 焦糖，选中态自动转白），沙面用暖橙 #F38020 实填，小尺寸下也认得出是「沙漏」。
_HOURGLASS_INNER = (
    '<rect x="5.1" y="3.0" width="13.8" height="2.5" rx="1.25" fill="currentColor" fill-opacity=".28"/>'
    '<rect x="5.1" y="18.5" width="13.8" height="2.5" rx="1.25" fill="currentColor" fill-opacity=".28"/>'
    '<path d="M7.7 5.9h8.6v2.1c0 1.9-1.5 3-2.9 4.1-.5.4-.9.8-.9 1.4v1c0 .6.4 1 .9 1.4 1.4 1.1 2.9 2.2 2.9 4.1v2.1H7.7V19c0-1.9 1.5-3 2.9-4.1.5-.4.9-.8.9-1.4v-1c0-.6-.4-1-.9-1.4C9.2 10 7.7 8.9 7.7 7v-1.1Z"'
    ' fill="currentColor" fill-opacity=".12"/>'
    '<path d="M8.35 6.55h7.3c-.15 1.6-1.45 2.5-2.55 3.4-.45.35-.8.75-.95 1.2-.15-.45-.5-.85-.95-1.2-1.1-.9-2.4-1.8-2.55-3.4Z"'
    ' fill="#F38020" fill-opacity=".9" stroke="none"/>'
    '<path d="M8.55 17.8c.25-1.75 1.55-2.9 3.45-2.9s3.2 1.15 3.45 2.9Z" fill="#F38020" stroke="none"/>'
    '<path d="M11.6 11.5h.8" stroke="#F38020" stroke-width="1.9" stroke-linecap="round"/>',
)

# 投稿弹窗右上角的发送徽标（viewBox 0 0 40 40）：
# 2026-12-01 Jun #28539：原来的明黄 #FEE500 圆 + #191919 纸飞机改成
# orange-cloud #F38020 正圆 + 纯白纸飞机（零纯黑、零霓虹黄），机身折角不动。
SEND_BADGE_PATHS = (
    '<path d="M20,20m-20,0a20,20 0,1 1,40 0a20,20 0,1 1,-40 0" fill="#F38020"/>'
    '<path d="M12.614,12.413C12.148,10.818 13.83,9.445 15.299,10.222L29.148,17.548C31.15,18.607 31.145,21.476'
    ' 29.139,22.527L15.294,29.779C13.823,30.549 12.148,29.173 12.618,27.58L14.252,22.047L14.298,21.923'
    'C14.425,21.644 14.681,21.441 14.988,21.386L21.437,20.222C21.518,20.208 21.543,20.18 21.554,20.166'
    'C21.572,20.142 21.592,20.098 21.592,20.038C21.592,19.978 21.573,19.934 21.555,19.91'
    'C21.544,19.896 21.518,19.866 21.437,19.851L14.986,18.677C14.635,18.612 14.351,18.356 14.251,18.014'
    'L12.614,12.413Z" fill="#FFFFFF"/>'
)

# 渐变定义：单独一份 0×0 的可见 svg（见 vector_defs 的 CSS 说明），
# 页面里只出现一次，symbol 复用同一个 id，220 张卡不会各带一份渐变。
VECTOR_GRADS = (
    '<linearGradient id="vs-face" x1=".18" y1="0" x2=".8" y2="1">'
    '<stop offset="0" stop-color="#FFD9A6"/><stop offset=".42" stop-color="#F5A94B"/>'
    '<stop offset="1" stop-color="#E07C1B"/></linearGradient>'
    '<linearGradient id="vs-side" x1=".05" y1=".05" x2=".6" y2="1">'
    '<stop offset="0" stop-color="#D2691A"/><stop offset=".5" stop-color="#B45309"/>'
    '<stop offset="1" stop-color="#8F3E06"/></linearGradient>'
    '<linearGradient id="hg-wood" x1="0" y1="0" x2=".35" y2="1">'
    '<stop offset="0" stop-color="#F9B181"/><stop offset=".42" stop-color="#EE8449"/>'
    '<stop offset="1" stop-color="#BF5528"/></linearGradient>'
    '<linearGradient id="hg-wood-dark" x1="0" y1="0" x2="1" y2=".25">'
    '<stop offset="0" stop-color="#F29459"/><stop offset=".5" stop-color="#D2662F"/>'
    '<stop offset="1" stop-color="#A2451D"/></linearGradient>'
    '<linearGradient id="hg-sand" x1=".2" y1="0" x2=".7" y2="1">'
    '<stop offset="0" stop-color="#FFE98C"/><stop offset=".45" stop-color="#FBC846"/>'
    '<stop offset="1" stop-color="#EFA01F"/></linearGradient>'
    '<linearGradient id="hg-glass" x1=".1" y1="0" x2=".9" y2="1">'
    '<stop offset="0" stop-color="#FFFFFF" stop-opacity=".98"/>'
    '<stop offset=".45" stop-color="#DFEBFB" stop-opacity=".92"/>'
    '<stop offset="1" stop-color="#C3D9F4" stop-opacity=".9"/></linearGradient>'
)

# ---------------------------------------------------------------- svg sprite
# (viewBox 边长, 内部图形, stroke-width)。
#
# 2026-12-01 晚（Jun #28000「首页导航条锚点徽标适应整体风格重绘」）：滑轨 / 分类徽标这一套
# 重画成统一的 **焦糖双色描边图标**——全部用 currentColor 描边 + `fill-opacity` 做淡面，
# 颜色由容器给（.rail a svg → #9A4A10 焦糖；当前项整枚转奶白），所以同一枚图标
# 在暖奶油底上是焦糖线稿、在 #F38020 实心胶囊里自动变成白线稿，不需要第二套图。
# 不再有霓虹蓝芯片 / 四色折线 / 薄荷银行卡 / 淡蓝云 / 紫色宫格这些冷色或彩虹填充。
_SYMBOLS: dict[str, tuple[int, str, float]] = {
    # 新收录：暖色火苗
    "today": (24, '<path d="M12 2.9c2.9 3.1 4.6 5.7 4.6 8.5a4.6 4.6 0 1 1-9.2 0c0-2.8 1.7-5.4 4.6-8.5Z" fill="currentColor" fill-opacity=".26"/>'
                  '<path d="M12 9.4c1.3 1.5 2 2.7 2 4a2 2 0 1 1-4 0c0-1.3.7-2.5 2-4Z" fill="currentColor" fill-opacity=".5" stroke="none"/>', 1.7),
    # 发现（滑轨热榜入口）：一直向上跑的折线 + 上箭头，线下带一层淡焦糖面（趋势感）
    "trends": (24, '<path d="M3.5 17.4 8.6 11.9l3.2 3.05 5.6-6.1 1.9 1.9v6.65H3.5Z"'
                   ' fill="currentColor" fill-opacity=".16" stroke="none"/>'
                   '<path d="M3.5 17.4 8.6 11.9l3.2 3.05 5.6-6.1" stroke-width="2.05"/>'
                   '<path d="M13.6 8.6h5.4v5.4" stroke-width="2.05"/>', 1.7),
    # 榜单：奖杯
    "rank": (24, '<path d="M7.6 3.5h8.8v4.9a4.4 4.4 0 0 1-8.8 0V3.5Z" fill="currentColor" fill-opacity=".3"/>'
                 '<path d="M7.6 5.1H5.1a2.6 2.6 0 0 0 2.6 4.6"/>'
                 '<path d="M16.4 5.1h2.5a2.6 2.6 0 0 1-2.6 4.6"/>'
                 '<path d="M12 12.8v2.4"/><path d="M9.2 15.2h5.6v3.3H9.2z" fill="currentColor" fill-opacity=".2"/>'
                 '<path d="M7.8 18.5h8.4"/>', 1.7),
    # AI：方芯芯片（2026-12-01 Jun #28614「重绘」）——原来那版四周 12 根粗引脚 + 芯内歪斜的
    # 「A」在 20px 里糊成一团。现在：圆角芯片外框 1.7 描边 + 极淡芯片面，四边各 3 根细引脚（1.5），
    # 芯内换成严格居中的四角星（软填充），小尺寸下也一眼是「芯片 + AI」而不是一团墨点。
    "ai": (24, '<rect x="4.7" y="4.7" width="14.6" height="14.6" rx="4.3" fill="currentColor" fill-opacity=".12"/>'
                   '<rect x="4.7" y="4.7" width="14.6" height="14.6" rx="4.3"/>'
                   '<path d="M12 8.35c.5 2.05 1.25 2.8 3.3 3.3-2.05.5-2.8 1.25-3.3 3.3-.5-2.05-1.25-2.8-3.3-3.3 2.05-.5 2.8-1.25 3.3-3.3Z"'
                   ' fill="currentColor" fill-opacity=".5" stroke="none"/>'
                   '<path d="M9.15 2.8v1.9M12 2.8v1.9M14.85 2.8v1.9M9.15 19.3v1.9M12 19.3v1.9M14.85 19.3v1.9" stroke-width="1.5"/>'
                   '<path d="M2.8 9.15h1.9M2.8 12h1.9M2.8 14.85h1.9M19.3 9.15h1.9M19.3 12h1.9M19.3 14.85h1.9" stroke-width="1.5"/>', 1.7),
    # 币：金币 + ₿（正圆描边 + 淡焦糖币面 + 焦糖 ₿，选中态整枚转白）
    "crypto": (24, '<circle cx="12" cy="12" r="8.7" fill="currentColor" fill-opacity=".16"/>'
                   '<path d="M10.2 7.7v8.6" stroke-width="1.9"/>'
                   '<path d="M10.2 7.9h3a2 2 0 0 1 0 4h-3" stroke-width="1.8"/>'
                   '<path d="M10.2 11.9h3.3a2.05 2.05 0 0 1 0 4.1h-3.3" stroke-width="1.8"/>'
                   '<path d="M11.4 6.4v1.3M11.4 16.3v1.3" stroke-width="1.6"/>', 1.7),
    # 卡：银行卡（圆角卡面淡焦糖 + 磁条 + 芯片）
    "bank": (24, '<rect x="2.5" y="5.2" width="19" height="13.6" rx="3.3" fill="currentColor" fill-opacity=".14"/>'
                 '<path d="M2.5 9.5h19" stroke-width="2.2"/>'
                 '<rect x="5.3" y="12.3" width="4.7" height="3.5" rx="1.1" fill="currentColor" fill-opacity=".34" stroke="none"/>'
                 '<path d="M12.6 14h5.6"/>', 1.7),
    # 云：云朵（淡焦糖云面 + 焦糖轮廓）
    "cloud": (24, '<path d="M7.4 17.9h9.2a3.5 3.5 0 0 0 .35-6.98A5.35 5.35 0 0 0 7.1 10.25 3.85 3.85 0 0 0 7.4 17.9Z"'
                  ' fill="currentColor" fill-opacity=".16"/>', 1.7),
    # eSIM：SIM 卡（切角卡面 + 触点方片）
    "esim": (24, '<path d="M7.3 3.3h6.15l4.35 4.35v12.1a2 2 0 0 1-2 2H7.3a2 2 0 0 1-2-2V5.3a2 2 0 0 1 2-2Z"'
                ' fill="currentColor" fill-opacity=".14"/>'
                '<rect x="8.15" y="11.5" width="6.5" height="5.5" rx="1.3" fill="currentColor" fill-opacity=".3" stroke="none"/>'
                '<path d="M9.4 8.8h2.1"/>', 1.7),
    # 截止：闹钟
    "clock": (24, '<circle cx="12" cy="13.6" r="6.8" fill="currentColor" fill-opacity=".2"/>'
                  '<path d="M12 10.1v3.6l2.3 1.5"/>'
                  '<path d="M4.9 6.9 7 4.8M19.1 6.9 17 4.8"/>'
                  '<path d="M9 20.4l-1.1 1.2M15 20.4l1.1 1.2"/>', 1.7),
    # 软件：2×2 应用宫格（对角线两块实心、另两块描边，单色也能读出「宫格」）
    "software": (24, '<rect x="3.4" y="3.4" width="7.4" height="7.4" rx="2.1" fill="currentColor" fill-opacity=".32" stroke="none"/>'
                     '<rect x="13.2" y="3.4" width="7.4" height="7.4" rx="2.1"/>'
                     '<rect x="3.4" y="13.2" width="7.4" height="7.4" rx="2.1"/>'
                     '<rect x="13.2" y="13.2" width="7.4" height="7.4" rx="2.1" fill="currentColor" fill-opacity=".32" stroke="none"/>', 1.7),
    # 抽奖：礼物盒
    "gift": (24, '<path d="M3.9 9.5h16.2v3.4H3.9z" fill="currentColor" fill-opacity=".34"/>'
                '<path d="M5.3 12.9h13.4v7.2a1.7 1.7 0 0 1-1.7 1.7H7a1.7 1.7 0 0 1-1.7-1.7v-7.2Z" fill="currentColor" fill-opacity=".16"/>'
                '<path d="M12 9.5v12.1"/>'
                '<path d="M12 9.2C10.6 5.9 9.3 4.9 7.9 4.9a2.05 2.05 0 0 0 0 4.1H12Zm0 0c1.4-3.3 2.7-4.3 4.1-4.3a2.05 2.05 0 0 1 0 4.1H12Z"/>', 1.7),
    # 归档：旧木屋（Jun 定名「怀旧小屋」）——屋顶深一层、墙体淡、门最重，单色也分得出层次
    "archive": (24, '<path d="M12 3.3 21 10.5H3L12 3.3Z" fill="currentColor" fill-opacity=".38"/>'
                    '<path d="M5.1 10.5h13.8v9.2a1.5 1.5 0 0 1-1.5 1.5H6.6a1.5 1.5 0 0 1-1.5-1.5v-9.2Z" fill="currentColor" fill-opacity=".12"/>'
                    '<path d="M16.2 6.2h2.3v4.3"/>'
                    '<rect x="10.6" y="15.2" width="2.8" height="6" rx=".9" fill="currentColor" fill-opacity=".55" stroke="none"/>', 1.8),
    # 火箭（回到顶部）：箭体淡面 + 舷窗 + 两侧尾翼 + 尾焰
    "rocket": (24, '<path d="M12 2.8c2.9 2.3 4.5 5.6 4.5 9.1 0 2-.55 3.85-1.6 5.3H9.1c-1.05-1.45-1.6-3.3-1.6-5.3 0-3.5 1.6-6.8 4.5-9.1Z"'
                   ' fill="currentColor" fill-opacity=".16"/>'
                   '<circle cx="12" cy="10.1" r="1.85" fill="currentColor" fill-opacity=".34" stroke="none"/>'
                   '<path d="M9.1 17.2 6.7 19.7c.1-1.8.55-3.15 1.4-4.15"/>'
                   '<path d="M14.9 17.2l2.4 2.5c-.1-1.8-.55-3.15-1.4-4.15"/>'
                   '<path d="M12 20.6c-.85 0-1.5-.7-1.5-1.6h3c0 .9-.65 1.6-1.5 1.6Z" fill="currentColor" fill-opacity=".32" stroke="none"/>', 1.7),
    # 外链箭头
    "external": (12, '<path d="M3 9 9 3M4.5 3H9v4.5"/>', 1.6),
    # 复制网址：两页叠放的小纸片（「官方活动链接」那一行的点按复制提示）
    "copy": (12, '<rect x="2.4" y="2.4" width="5.4" height="5.4" rx="1.1"/>'
                 '<path d="M4.4 9.6h3.8c.8 0 1.4-.6 1.4-1.4V4.4"/>', 1.5),
    # 口径说明（ⓘ）：细圈 + 小写 i
    "info": (16, '<circle cx="8" cy="8" r="6.3"/><path d="M8 7.3v4.1"/><path d="M8 4.8v.1"/>', 1.35),
    # 展开箭头
    "chevron": (12, '<path d="m2.5 4.5 3.5 3.5 3.5-3.5"/>', 1.8),
    # 搜索（2026-12-01 Jun #28539「按新风格重绘」）：焦糖描边 ✕ 暖橙镜面双色放大镜。
    # 镜面用 #F38020 低透明度填面，镜框与手柄走 currentColor（容器给 #9A4A10 焦糖），
    # 线宽 1.85 / 24 网格，和上面这批重绘符号同一档描边，不再是一根发灰的粗线。
    "search": (24, '<circle cx="10.4" cy="10.4" r="6.7" fill="#F38020" fill-opacity=".18"/>'
               '<circle cx="10.4" cy="10.4" r="6.7"/>'
               '<path d="m15.4 15.4 4.7 4.7" stroke-width="2.1"/>', 1.7),
    # 风险提示
    "warn": (16, '<path d="M8 2.6 14.2 13H1.8L8 2.6Z"/><path d="M8 6.6v3.1M8 11.6v.1"/>', 1.4),
    # 已核验：3D 蓝盾白勾（见文件上方 _SHIELD_INNER）
    "verified-shield": (24, _SHIELD_INNER, 1.7),
    # 截止：3D 倾斜沙漏（见文件上方 _HOURGLASS_INNER）
    "hourglass": (24, _HOURGLASS_INNER, 1.7),
    # 投稿：纸飞机 + 暖色尾迹
    "send": (24, '<path d="M20.8 3.5 3.6 10.6c-.9.4-.9 1.6 0 1.9l5.5 2 2 5.5c.4.9 1.6.9 1.9 0l7.1-17.2c.3-.8-.5-1.6-1.3-1.3Z" fill="#FDBA74"/>'
               '<path d="M9.1 14.5 20.3 4.1" stroke="#FFFFFF" stroke-opacity=".85"/>'
               '<path d="M11.2 13.9l-2.1 4.6" stroke="#C2410C" stroke-opacity=".55"/>', 1.7),
}

# 详情页专用符号：只在某条详情页真的用到时才写进那份小 sprite，
# 首页与分类页的全量 sprite 不带它们（首页 gzip 一字节不涨）。
_DP_SYMBOLS: dict[str, tuple[int, str, float]] = {
    # 可用平台：iOS 咬一口的苹果 / Android 小机器人 / Web 浏览器窗口（详情页资格行 14px 内联，
    # 零额外请求；fills 直接写死品牌色，strokes 也写死，跟旁边小字一起读得清）。
    # 2026-12-02 补齐桌面端：macOS（苹果标） / Windows（四格旗） / Linux（终端窗口） /
    # 桌面端（显示器）。macOS 与 iOS 图形同源但仍是两枚 symbol，macOS 旁边带文字不会混淆。
    "plat-ios": (24, '<path d="M16.15 12.55c-.02-2.06 1.68-3.05 1.76-3.1-.96-1.4-2.45-1.6-2.98-1.62-1.27-.13-2.48.75-3.12.75-.64 0-1.64-.73-2.7-.71-1.39.02-2.67.81-3.38 2.05-1.44 2.5-.37 6.2 1.04 8.23.69.99 1.51 2.1 2.58 2.06 1.03-.04 1.42-.67 2.67-.67s1.6.67 2.7.65c1.11-.02 1.82-1.01 2.5-2 .79-1.14 1.11-2.24 1.13-2.3-.02-.01-2.17-.83-2.2-3.34Z" fill="#27272A" stroke="none"/>'
                     '<path d="M14.15 6.1c.55-.68.93-1.62.83-2.56-.8.03-1.77.53-2.35 1.2-.51.59-.96 1.55-.84 2.46.9.07 1.81-.45 2.36-1.1Z" fill="#27272A" stroke="none"/>', 0),
    "plat-android": (24, '<path d="M3 18.3a9 9 0 0 1 18 0Z" fill="#34A853" stroke="none"/>'
                         '<path d="M7.2 12 4.8 8.3M16.8 12 19.2 8.3" stroke="#34A853" stroke-width="2.3"/>'
                         '<circle cx="9.1" cy="14.6" r="1.35" fill="#FFFFFF" stroke="none"/>'
                         '<circle cx="14.9" cy="14.6" r="1.35" fill="#FFFFFF" stroke="none"/>', 1.9),
    "plat-web": (24, '<rect x="2.7" y="4.5" width="18.6" height="15" rx="3" stroke="#3B7DD8"/>'
                     '<path d="M3 9.2h18" stroke="#3B7DD8"/>'
                     '<circle cx="6" cy="6.85" r="1.3" fill="#3B7DD8" stroke="none"/>'
                     '<circle cx="9.3" cy="6.85" r="1.3" fill="#3B7DD8" stroke="none"/>', 1.9),
    "plat-macos": (24, '<path d="M16.15 12.55c-.02-2.06 1.68-3.05 1.76-3.1-.96-1.4-2.45-1.6-2.98-1.62-1.27-.13-2.48.75-3.12.75-.64 0-1.64-.73-2.7-.71-1.39.02-2.67.81-3.38 2.05-1.44 2.5-.37 6.2 1.04 8.23.69.99 1.51 2.1 2.58 2.06 1.03-.04 1.42-.67 2.67-.67s1.6.67 2.7.65c1.11-.02 1.82-1.01 2.5-2 .79-1.14 1.11-2.24 1.13-2.3-.02-.01-2.17-.83-2.2-3.34Z" fill="#27272A" stroke="none"/>'
                       '<path d="M14.15 6.1c.55-.68.93-1.62.83-2.56-.8.03-1.77.53-2.35 1.2-.51.59-.96 1.55-.84 2.46.9.07 1.81-.45 2.36-1.1Z" fill="#27272A" stroke="none"/>', 0),
    "plat-windows": (24, '<path d="M3.1 5.7 10.9 4.6v6.7H3.1Z" fill="#0F7BD4" stroke="none"/>'
                         '<path d="M12 4.5 20.9 3.3v8H12Z" fill="#0F7BD4" stroke="none"/>'
                         '<path d="M3.1 12.7h7.8v6.7L3.1 18.3Z" fill="#0F7BD4" stroke="none"/>'
                         '<path d="M12 12.7h8.9v8L12 19.5Z" fill="#0F7BD4" stroke="none"/>', 0),
    "plat-linux": (24, '<rect x="2.9" y="4.6" width="18.2" height="14.8" rx="3" stroke="#B45309"/>'
                       '<path d="m7.1 9.7 3.1 2.6-3.1 2.6" stroke="#B45309"/>'
                       '<path d="M12.6 15.1h4.2" stroke="#B45309"/>', 1.9),
    "plat-desktop": (24, '<rect x="2.8" y="4.1" width="18.4" height="12.3" rx="2.6" stroke="#5B524B"/>'
                         '<path d="M9.3 20.1h5.4M12 16.4v3.7" stroke="#5B524B"/>', 1.9),
}

# 投稿：纯原生 <dialog> 弹窗 → fetch 直接 POST 到 Google Apps Script Web App，
# 由脚本用 MailApp 发信到 vvotzs@gmail.com（免费，不占第三方表单额度，也没有水印）。
# 换接口只改这一处再重建；app.js 从弹窗的 data-endpoint 读地址。
SUBMIT_ENDPOINT = (
    "https://script.google.com/macros/s/"
    "AKfycbytBigdTS4LTwtRh6K_jiTPXHOf-6MvljhVuYFDZ9VLfUuTmzgNqNATK_oX2UELJzCJTg/exec"
)
TG_GROUP_URL = LINKBIO_TG_INVITE
# 中文群的邀请链接只留 i18n.LINKBIO_TG_INVITE 一处（2026-12-12）：这里原本另存一条 +aAqP…，
# 和 /i/ 页的 +O3jo…（@bricksub_bot 现场生成的那条）是同一个群的两个邀请链接——群换一次链接
# 就会一个能进一个进不去。页头 / 滑轨 / 投稿弹窗的「交流群」全走这个别名。
# 2026-12-03：顶栏右上角原来的 Blogger 徽标与首页挂件栈（Sendwave 徽标 + 小企鹅）
# 全部下线，换成一枚指向「实操指南」汇总页 /guides/ 的暖橙胶囊（中英各自跳本语言版）。
# 旧的 BLOGGER_URL / SENDWAVE_URL 常量一并删除；deals.json 里正常的 Sendwave 优惠条目不受影响。

# OG / Twitter 分享封面（og-cover*.jpg，线上引用；同名 PNG 只是母版）的缓存版本参数。
# Telegram、X、WhatsApp 等平台会把抓过的封面长缓存，换图后不加新参数就不会重抓；
# 每次重制 og-cover.jpg / og-cover-en.jpg 时，把这里改成当天日期（YYYYMMDD）。
OG_IMAGE_VER = "20261215"  # 占位；asset_ver() 定义后改成封面内容哈希，换图自动刷新缓存


# 2026-12-05 每篇指南独立分享图：assets/og/guides/<slug>.jpg（中文）与 <slug>-en.jpg（英文），
# 1200×630。文件存在就用它（?v= 取文件内容哈希，换图即刷新缓存），没有就回退全站封面。
GUIDE_OG_DIR = ROOT / "assets" / "og" / "guides"


def guide_og_image(slug: str, is_en: bool, cover: str = "") -> tuple[str, str]:
    """返回 (绝对图片 URL, 缓存参数)。

    2026-12-08 用户：指南表单「分享封面」（cover / cover_en，中英各一）传了就用它；
    没传照旧取 assets/og/guides/<slug>(-en).jpg，再没有回退全站封面。
    """
    if cover:
        cpath = ROOT / cover.lstrip("/")
        if cpath.is_file():
            ver = hashlib.md5(cpath.read_bytes()).hexdigest()[:8]
            return SITE_URL + cover.lstrip("/"), ver
        print(f"  ! 指南 {slug} 的分享封面 {cover} 不存在，改用默认封面")
    name = f"{slug}-en.jpg" if is_en else f"{slug}.jpg"
    path = GUIDE_OG_DIR / name
    if path.is_file():
        ver = hashlib.md5(path.read_bytes()).hexdigest()[:8]
        return SITE_URL + "assets/og/guides/" + name, ver
    return (OG_IMAGE_EN if is_en else OG_IMAGE), OG_IMAGE_VER


def sprite_svg(keys: tuple[str, ...] | None = None) -> str:
    """整页共用的一份图标 sprite：<symbol> 定义一次，各处 <use> 引用。

    keys 只为详情页准备：那 440 个独立页每种图标只用得到几个，
    只带需要的 symbol 能把每页体积压到一半。
    """
    parts = [
        '<svg class="sprite" style="display:none" aria-hidden="true" focusable="false">',
    ]
    items = (
        list(_SYMBOLS.items())
        if keys is None
        else [(k, _SYMBOLS.get(k) or _DP_SYMBOLS[k]) for k in dict.fromkeys(keys) if k in _SYMBOLS or k in _DP_SYMBOLS]
    )
    for key, (size, inner, sw) in items:
        parts.append(
            f'<symbol id="i-{key}" viewBox="0 0 {size} {size}" fill="none" stroke="currentColor" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{inner}</symbol>'
        )
    parts.append("</svg>")
    return "".join(parts)


_SPRITE_USE_RE = re.compile(r'<use href="#i-([a-z0-9-]+)"')
_SPRITE_DEF_RE = re.compile(r'<symbol id="i-([a-z0-9-]+)"')


def ensure_sprite(page: str) -> str:
    """页面里 <use> 引用到、但精简 sprite 没带的图标补进第一份 sprite（防止出现空图标）。"""
    i = page.find('<svg class="sprite"')
    if i < 0:
        return page
    j = page.find("</svg>", i)
    have = set(_SPRITE_DEF_RE.findall(page[i:j]))
    miss = [k for k in dict.fromkeys(_SPRITE_USE_RE.findall(page))
            if k not in have and (k in _SYMBOLS or k in _DP_SYMBOLS)]
    if not miss:
        return page
    extra = sprite_svg(tuple(miss))
    extra = extra[extra.index(">") + 1:-len("</svg>")]
    return page[:j] + extra + page[j:]


def icon(key: str, cls: str = "") -> str:
    return f'<svg class="i{" " + cls if cls else ""}" aria-hidden="true"><use href="#i-{key}"/></svg>'


def icon3d(key: str, cls: str = "") -> str:
    """3D 小徽标（蓝盾 / 沙漏）：行内排在文字前面，尺寸由 .ic3d 与各处的 class 决定。

    外层 svg 不写 viewBox / focusable：symbol 自带 viewBox，只留 class + aria-hidden，
    每处引用压到 80 字节上下（一张列表 200+ 处，省下来的都是 HTML 体积）。
    """
    return f'<svg class="ic3d{" " + cls if cls else ""}" aria-hidden="true"><use href="#i-{key}"/></svg>'


# iOS 苹果 / Android 小机器人的图形本身够认，徽标只留图标：可见文字去掉，
# 悬停靠 <title> 出「iOS」「Android」小提示，读屏靠 role="img" + aria-label。
# 其余平台（网页端 / macOS / Windows / Linux / 桌面端）都出「图标 + 短文字」：
# 桌面的几种图形共识不如前两个，光看图容易认错，短词反而更省心。
_PLAT_ICON_ONLY = {"ios": "iOS", "android": "Android"}


def plat_badges(items: list[tuple[str, str]]) -> str:
    """可用平台：紧挨成一排的小徽标（任何分类的详情页资格行都可用）。

    图标走同一份 sprite 的 #i-plat-*，14×14、currentColor 以外的颜色写在 symbol 里。
    iOS / Android 只出图标（title 提示 + aria-label），其余平台出图标 + 短文字。
    """
    parts = []
    for key, text in items:
        if key in _PLAT_ICON_ONLY:
            label = _PLAT_ICON_ONLY[key]
            parts.append(
                f'<span class="dp-plat is-icon" title="{label}">'
                f'<svg class="dp-plat-i" role="img" aria-label="{label}">'
                f'<use href="#i-plat-{key}"/></svg></span>'
            )
        else:
            parts.append(
                f'<span class="dp-plat"><svg class="dp-plat-i" aria-hidden="true">'
                f'<use href="#i-plat-{key}"/></svg>{e(text)}</span>'
            )
    return "".join(parts)


def vector_defs() -> str:
    """3D 蓝盾 / 3D 沙漏用到的渐变，全页只写一次。

    必须是一个「0×0 但可见」的 svg：放进 display:none 的精灵里，Chrome/Android 会让
    symbol 内的 url(#id) 失效（跟页头精灵那个坑同源）。所以用 position:absolute 压成
    0×0，既不占位也不影响 CLS。
    """
    return (
        '<svg class="vdefs" aria-hidden="true" focusable="false">'
        f"<defs>{VECTOR_GRADS}</defs></svg>"
    )


def send_badge(cls: str = "") -> str:
    """投稿弹窗发送键的明黄圆徽标（Jun 原始 SVG，viewBox 0 0 40 40）。"""
    return (
        f'<svg class="{cls}" viewBox="0 0 40 40" aria-hidden="true" focusable="false">{SEND_BADGE_PATHS}</svg>'
    )


# Telegram 纸飞机（圆底 + 折角）徽标：投稿弹窗顶栏与首屏行内的小徽标共用一份，
# 保证两处的图形完全一致；颜色走 currentColor，尺寸由各自的 class 决定。
def telegram_svg(cls: str = "") -> str:
    return (
        f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">'
        '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm4.62 7.06-1.53 7.2c-.11.51-.42.63-.85.39'
        'l-2.34-1.73-1.13 1.09c-.13.13-.24.24-.48.24l.17-2.4 4.38-3.95c.19-.17-.04-.27-.29-.1'
        'l-5.41 3.41-2.33-.73c-.5-.16-.51-.5.11-.74l9.11-3.51c.42-.15.79.1.65.83Z" fill="currentColor"/>'
        '</svg>'
    )


def tg_logo_svg(gid: str = "top-tg-g") -> str:
    """Telegram 官方标志（蓝色圆底 + 白色纸飞机，形状取自 Telegram 品牌资源 / Simple Icons 同一路径）。

    2026-12-05 站长：首页 TG 入口挪进顶栏、只留图标，与搜索按钮同尺寸的圆钮。
    渐变 id 每页唯一（默认 top-tg-g，首页只出现一次）；2026-12-12 /i/ 页两个群钮同屏，
    由调用方传入不同的 gid，避免同页重复 id。
    2026-12-12 起页头那枚不再用它（换成 community_icon_svg），/i/ 页的群体按钮仍用官方标志。
    """
    return (
        '<svg class="top-tg-i" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
        f'<defs><linearGradient id="{gid}" x1="12" y1="0" x2="12" y2="24" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#2AABEE"/><stop offset="1" stop-color="#229ED9"/></linearGradient></defs>'
        f'<circle cx="12" cy="12" r="12" fill="url(#{gid})"/>'
        '<path fill="#FFFFFF" d="M16.906 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472'
        '-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653'
        '-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212'
        's-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865'
        '-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332'
        '-1.386 4.025-1.627 4.476-1.635z"/>'
        '</svg>'
    )


def community_icon_svg() -> str:
    """页头「社区」圆钮图标（2026-12-12 点单）：圆角对话气泡 + 三个点。

    形状自绘，不搬任何品牌素材：圆角矩形气泡、左下带一个小尾巴、里面三个圆点。
    配色走页头同一套：奶白圆底 + 品牌橙 --amber(#F38020) 实心气泡 + 奶白圆点，
    外圈一道 --accent-line(#FDE4D0)，与 .top-home / 指南胶囊的边同一档。
    尺寸不靠这个改：图片依旧 class="top-tg-i"、100% 铺满 .top-tg 的 34/30px 圆钮。
    """
    return (
        '<svg class="top-tg-i" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
        '<circle cx="12" cy="12" r="12" fill="#FFFDFB"/>'
        '<circle cx="12" cy="12" r="11.4" fill="none" stroke="#FDE4D0" stroke-width="1.1"/>'
        '<path d="M7.8 4.9H16.2A3.2 3.2 0 0 1 19.4 8.1V11.7A3.2 3.2 0 0 1 16.2 14.9H10.4L6.3 18.6'
        'C5.7 19.1 4.6 18.8 4.6 17.9V8.1A3.2 3.2 0 0 1 7.8 4.9Z" fill="#F38020"/>'
        '<g fill="#FFFDFB"><circle cx="9.3" cy="9.9" r="1.12"/><circle cx="12" cy="9.9" r="1.12"/>'
        '<circle cx="14.7" cy="9.9" r="1.12"/></g>'
        '</svg>'
    )


def guides_icon() -> str:
    """「实操指南」胶囊左侧的自制小图标：一页折角的手册 + 两条正文线。

    2026-12-03 按 orange-cloud 双色调自制（不用旧的 Blogger / 书本图标）：
    页身纯白（在浅桃胶囊上才立得住，浅桃填充会糊成一团）、亮橙 #F38020 1.9 描边、
    右上折角用浅桃 #FDE4D0 垫底、正文两条亮橙短线；24×24 viewBox，缩到 15px 仍是
    一张清清楚楚的「折页指南」，桌面 3 倍图下折角也看得出来。
    """
    return (
        '<svg class="top-guides-i" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
        # 页身：白底 + 亮橙描边，右上角留出折角的位置
        '<path d="M6.1 3.4h8.1l4.1 4.1v13.1H6.1z" fill="#FFFFFF" stroke="#F38020" '
        'stroke-width="1.9" stroke-linejoin="round"/>'
        # 折角：浅桃底 + 亮橙折线（折页的辨识点）
        '<path d="M14.2 3.4v4.1h4.1" fill="#FDE4D0" stroke="#F38020" stroke-width="1.9" '
        'stroke-linejoin="round"/>'
        # 正文两条线：上长下短
        '<path d="M9.1 12.6h6.1M9.1 16.3h4.2" stroke="#F38020" stroke-width="1.9" '
        'stroke-linecap="round"/>'
        '</svg>'
    )


def dp_guides_pill(current: bool = False) -> str:
    """非首页顶栏右组里的「实操指南 / Guides」胶囊（2026-12-04：页脚入口下线后挪到这里）。

    首页与分类页顶栏右组 .top-right 里也用它（2026-12-05 起两处同一套标记，位置像素级一致）；
    折页图标 + 实操指南，手机只留「指南」短胶囊，
    放在 .dp-top 里随 flex 排布（样式见 .dp-top .top-guides）；EN 语言圆钮 2026-12-05 审计起与首页同位，在右下角（dp_float_html）。
    汇总页 /guides/ 自身传 current=True：不自链，改成带 aria-current 的静态胶囊。
    """
    label = ui("top_guides")
    short = ui("top_guides_short")
    aria_zh, aria_en = U["top_guides_aria"]
    inner = (f'{guides_icon()}'
             f'<span class="top-guides-t">{e(label)}</span>'
             f'<span class="top-guides-s">{e(short)}</span>')
    if current:
        return f'<span class="top-guides is-cur" aria-current="page">{inner}</span>'
    return (f'<a class="top-guides" href="/{e(guides_index_path(CUR_LANG))}" '
            f'{al(aria_zh, aria_en)} {tt(aria_zh, aria_en)}>{inner}</a>')


def calendar_badge(num: int, tone: str = "amber") -> str:
    """迷你日历小标：日历框里直接印数字（参考 Jun 的日历 App 图标）。

    15×16 的内联 SVG，不引额外请求；只能画在页面上，不走 <use>。
    tone="amber"（默认七天窗口）或 "mint"（这批用到了三十天窗口补足）。
    2026-12-01 晚：mint 这一档也从薄荷绿改成焦糖/暖橙（全站语义绿只留给
    进行中 / 真正免费 / 大陆可用），两档靠「琥珀 vs 焦糖」区分。
    """
    ink, head = ("#B45309", "#F59E0B") if tone == "amber" else ("#9A4A10", "#E06D0E")
    return (
        '<svg class="cal" viewBox="0 0 15 16" aria-hidden="true" focusable="false">'
        f'<rect x="1.1" y="2.6" width="12.8" height="12.4" rx="2.6" fill="#FFFDF9" '
        f'stroke="{ink}" stroke-width="1.2"/>'
        f'<path d="M1.1 5.2a2.6 2.6 0 0 1 2.6-2.6h7.6a2.6 2.6 0 0 1 2.6 2.6v1.1H1.1z" fill="{head}"/>'
        f'<rect x="4.1" y="1" width="1.5" height="2.9" rx=".75" fill="{ink}"/>'
        f'<rect x="9.4" y="1" width="1.5" height="2.9" rx=".75" fill="{ink}"/>'
        f'<text x="7.5" y="13.8" text-anchor="middle" font-family="Menlo, Consolas, monospace" '
        f'font-size="7" font-weight="700" fill="{ink}">{num}</text></svg>'
    )


# 右侧滑轨：新收录 / 高价值榜 / 即将截止 三块板同在页面顶部的一个聚合看板里，
# 合成一个「发现」锚点指向 .hot-board 顶部（#hot），放在原来「新收录」的位置。
NAV = [
    ("hot", "nav_hot", "trends"),
    ("ai", "nav_ai", "ai"),
    ("bank", "nav_bank", "bank"),
    ("cloud", "nav_cloud", "cloud"),
    ("esim", "nav_esim", "esim"),
    ("software", "nav_software", "software"),
    ("archive", "nav_archive", "archive"),
]

# 首页有落地模块的分类（顺序就是 render_home 里 modules 的顺序，见那里的 module_html 调用）。
# crypto 2026-12-09 撤并后没有首页模块（编辑 12-12 拍板也不加）：聚合看板（最新 / 高价值榜 /
# 即将截止 / 抽奖）里的卡是跳转卡，点一下滚到 #deal-<id>，别的分类没有那张落地卡就是点了
# 没反应的死卡（2026-12-12 全检 P1：Gno.land 黑客松那条）。所以四个看板只从这几个分类里挑条目。
HOME_MODULE_CATS = ("ai", "bank", "cloud", "esim", "software")

# 英文首页聚合看板的排除清单（2026-12-13 站长「币圈拿掉」；外部评审 ⑤「英文首页降币圈权重：
# Gate US 这类换到分类里，别上首页横条」）。这几个 id 不进 /en/ 首页那四个跳转看板
# （最新收录 / 高价值榜 / 即将截止 / 抽奖·高上限），也不进英文首页的 ItemList 结构化数据。
# 条目本身、分类页、详情页、搜索照旧；中文首页照旧（那句话的上下文是英文首页）。
# 只按 id 排除，不动条目自己的 category —— 改分类会把它们从 bank 分类页也一起挪走。
EN_HOME_BOARD_EXCLUDE: tuple[str, ...] = (
    "gate-us-35-usdt-new-user",
    "coinbase-new-user-bonus",
    "binance-lite-vouchers",
    "bybit-referral-tasks",
    "okx-new-user-bonus",
    "ethena-pay-virtual-visa-4pct",
)

# 成本门槛的英文代号：页面 data-cost、筛选按钮与搜索索引都用它（中英页一致，英文页不出中文）
COST_SLUG = {"真正免费": "free", "免费试用": "trial", "需要充值": "deposit", "需要交易量": "volume", "需要邀请条件": "invite"}

COST_CLASS = {
    "真正免费": "cost-free",
    "免费试用": "cost-trial",
    "需要充值": "cost-deposit",
    "需要交易量": "cost-volume",
    "需要邀请条件": "cost-invite",
}


ZH_DESC = (
    "全球优惠与免费资源情报平台，持续收录并人工核验免费 AI Token、Crypto 空投、海外银行开户奖励、"
    "跨境汇款优惠、免费 VPS 和 eSIM 流量。提供参与条件、适用地区、领取步骤、官方来源与截止时间。"
)
EN_TITLE = "CLMOW – Free AI Credits, eSIM Trials & Bank Bonuses"
EN_DESC = (
    "Hand-checked free deals that still work: free AI credits, eSIM trial data, VPS and bank "
    "bonuses, each with cost, region and deadline."
)
EN_OG_DESC = (
    "AI tools and credits, crypto airdrops and points, bank and remittance bonuses, VPS and cloud credits, "
    "free eSIM data and student software — value, requirements and deadline at a glance."
)

# 老外链兼容：页面上只有一种语言，语言由 URL 决定。之前发到 X / Dev.to / Hashnode / Medium
# 的 `/?lang=en` 链接会在 <head> 最前面立刻跳到 /en/（反之 /en/?lang=zh 跳回 /），
# 保留 #hash 与 ?q= 等其他参数；脚本失败时页面照常按自己的语言渲染。
LANG_BOOT = (
    "<script>!function(){try{var p=new URLSearchParams(location.search),l=p.get('lang'),to='';"
    "if(/^\\/en(\\/|$)/.test(location.pathname)){if(l==='zh')to='/';}"
    "else if(l==='en'){to='/en/';}"
    "if(to){p.delete('lang');var q=p.toString();"
    "location.replace(to+(q?'?'+q:'')+location.hash);}}catch(e){}}();</script>"
)


def asset_ver(rel: str) -> str:
    """给静态资源带上内容哈希，避免 GitHub Pages CDN 缓存旧样式。"""
    path = ROOT / rel
    if not path.exists():
        return "1"
    return hashlib.sha1(path.read_bytes()).hexdigest()[:8]


# 分享封面的 ?v= 改成封面文件的内容哈希：换图即自动刷新缓存，不用再手工改日期常量
# （2026-12-20：旧的手工常量在每次自动重建时会把新的 ?v= 盖回旧值，平台缓存就会继续吐旧图）
OG_IMAGE_VER = asset_ver("assets/og-cover.jpg")


# ------------------------------------------- 静态资源压缩 + 样式按页拆文件
# PageSpeed Insights（移动端，2026-11-28）给了三条静态资源警告：
#   · Minify CSS 16 KiB / Minify JS 9 KiB —— 源码里大量给人看的注释与缩进，浏览器要照单全收；
#   · Reduce unused CSS 27 KiB —— 详情页 / 分类页 / 合规页才用得到的 .dp-* / .cat-* /
#     .legal-* 规则，首页一条也用不上，却要下载、要参与样式计算。
# 源码（style.css / app.js）照旧保持可读可改，压缩与拆分全在构建期做：
#   assets/css/style.css   → assets/css/style.min.css    （全站公共 + 首页）
#                          → assets/css/detail.min.css   （只有 .dp-* / .cat-* / .legal-*
#                                                        规则，详情 / 分类 / 合规页才引用）
#   assets/js/app.js       → assets/js/app.min.js
# 拆分的判据不是硬编码的规则清单，而是「选择器全部落在详情/分类/合规命名空间里」——
# 以后新加的 .dp-* / .cat-* / .legal-* 规则会自动跟着走，不用再维护一份表。
CSS_SRC = ROOT / "assets" / "css" / "style.css"
CSS_MIN = ROOT / "assets" / "css" / "style.min.css"
CSS_DETAIL = ROOT / "assets" / "css" / "detail.min.css"
CSS_CONSENT = ROOT / "assets" / "css" / "consent.min.css"
# eSIM 激活码 → 二维码工具块（2026-12-08）：单独的源文件 → 单独一份 min.css，
# 只给指南工具页与 eSIM 详情页用，不碰 style.css / detail.css。
ESIMQR_CSS_SRC = ROOT / "assets" / "css" / "esim-qr.css"
ESIMQR_CSS_MIN = ROOT / "assets" / "css" / "esim-qr.min.css"
# 指南目录小标折叠（2026-12-08）：同样单独一份，只挂指南页 —— style.css / detail.css 不动，
# 其它页面 ?v= 与产物逐字节不变。源码 assets/css/gd-toc.css。
GDTOC_CSS_SRC = ROOT / "assets" / "css" / "gd-toc.css"
GDTOC_CSS_MIN = ROOT / "assets" / "css" / "gd-toc.min.css"
JS_SRC = ROOT / "assets" / "js" / "app.js"
JS_MIN = ROOT / "assets" / "js" / "app.min.js"
JS_AUX_DIR = ROOT / "assets" / "js"
# 只有详情页 / 分类页 / 合规页才会出现的类名命名空间
DETAIL_NS = re.compile(r"\.dp(?![\w-])|\.dp-[\w-]+|\.cat-[\w-]+|\.gd-[\w-]+|\.legal-[\w-]+")
# Cookie 同意抽屉：只有 CONSENT_REQUIRED = "1"（接了 GA4 / AdSense）才会渲染出来，
# 现在是 "0"，所以单独一份、按需引用 —— 首页不必为它背 5 KB。
CONSENT_NS = re.compile(r"\.consent(?![\w-])|\.consent-[\w-]+")


def _css_scan(text: str):
    """把一份 CSS 扫成顶层条目：('comment'|'at-stmt'|'at-block'|'rule', start, end,
    prelude, body_start, body_end)。字符串与嵌套括号都按字面跳过，不会被花括号骗到。"""
    items = []
    i, n = 0, len(text)
    while i < n:
        if text[i] in " \t\r\n":
            i += 1
            continue
        if text.startswith("/*", i):
            j = text.find("*/", i + 2)
            j = n if j < 0 else j + 2
            items.append({"kind": "comment", "start": i, "end": j})
            i = j
            continue
        j = i
        while j < n and text[j] not in "{;":
            c = text[j]
            if c in "\"'":
                j += 1
                while j < n and text[j] != c:
                    j += 2 if text[j] == "\\" else 1
                j += 1
                continue
            j += 1
        if j >= n:
            break
        prelude = text[i:j].strip()
        if text[j] == ";":
            items.append({"kind": "at-stmt", "start": i, "end": j + 1, "prelude": prelude})
            i = j + 1
            continue
        k, depth = j, 0
        while k < n:
            c = text[k]
            if c in "\"'":
                k += 1
                while k < n and text[k] != c:
                    k += 2 if text[k] == "\\" else 1
                k += 1
                continue
            if c == "/" and text.startswith("/*", k):
                e2 = text.find("*/", k + 2)
                k = n if e2 < 0 else e2 + 2
                continue
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
                if depth == 0:
                    break
            k += 1
        items.append({"kind": "at-block" if prelude.startswith("@") else "rule",
                      "start": i, "end": k + 1, "prelude": prelude,
                      "body_start": j + 1, "body_end": k})
        i = k + 1
    return items


def _css_split_sel(prelude: str) -> list[str]:
    """按逗号切选择器（括号里的逗号不切：:is(a, b)、[title=\"a,b\"]）。"""
    out, cur, depth = [], "", 0
    for c in prelude:
        if c in "([":
            depth += 1
        elif c in ")]":
            depth -= 1
        if c == "," and depth == 0:
            out.append(cur.strip())
            cur = ""
        else:
            cur += c
    if cur.strip():
        out.append(cur.strip())
    return out


def _css_minify(text: str) -> str:
    """保守压缩：只删注释与多余空白，不动任何声明、简写、单位、自定义属性。
    calc() 里 + - 两侧的空格、字符串内部、url() 一律原样 —— 压完还要跟源码逐条
    对账（见 _css_audit），少一条规则、多一条规则都会让构建停手。"""
    out: list[str] = []
    i, n = 0, len(text)
    # 空白只在这两种位置整段删掉：紧贴 { } ; , : ( 之前 / 紧贴 { } ; , : 之后。
    # 注意 ")" 只在「之前」的集合里 —— .module:not(.a) .b 的那个空格是后代选择器，删了选择器就变味。
    no_space_before = set("{};,:)")
    no_space_after = set("{};,:(")
    while i < n:
        c = text[i]
        if c == "/" and text.startswith("/*", i):
            j = text.find("*/", i + 2)
            i = n if j < 0 else j + 2
            continue
        if c in "\"'":
            j = i + 1
            while j < n and text[j] != c:
                j += 2 if text[j] == "\\" else 1
            out.append(text[i:j + 1])
            i = j + 1
            continue
        if c in " \t\r\n":
            prev = out[-1][-1] if out else ""
            if prev and prev not in no_space_after:
                out.append(" ")
            i += 1
            continue
        if c in no_space_before:
            while out and out[-1] == " ":
                out.pop()
            if c == ";":
                # 右键前的那一个分号省掉（中间隔着空白也算，所以压缩是幂等的）
                k = i + 1
                while k < n and text[k] in " \t\r\n":
                    k += 1
                if k < n and text[k] == "}":
                    i += 1
                    continue
            out.append(c)
            i += 1
            continue
        out.append(c)
        i += 1
    return "".join(out).strip()


def _css_partition(text: str) -> tuple[str, str]:
    """把 CSS 按命名空间分成 (公共, 详情/分类/合规) 两份源码，各自保留原有先后顺序。
    @media / @supports 里逐条拆开，拆完仍包回同样的条件块；@keyframes / @property /
    @font-face 这类声明块一律留在公共文件（体积小，且被谁引用不好静态判断）。
    判据：一条规则的所有选择器都落在 .dp / .dp-* / .cat-* / .legal-* 命名空间里 →
    它只可能在详情页 / 分类目录页 / 合规页生效。这条判据已用无头浏览器逐页比对过
    （首页 617 条、详情 192 条、分类 122 条、合规 92 条命中，零例外）。"""
    pub: list[tuple[int, str]] = []
    det: list[tuple[int, str]] = []
    con: list[tuple[int, str]] = []
    seq = [0]

    def take(n: int = 1) -> int:
        seq[0] += n
        return seq[0]

    def bucket(prelude: str) -> str:
        sels = _css_split_sel(prelude)
        if not sels:
            return "pub"
        if all(CONSENT_NS.search(s) for s in sels):
            return "consent"
        if all(DETAIL_NS.search(s) for s in sels):
            return "detail"
        return "pub"

    def walk(source: str) -> dict[str, list[str]]:
        """把一段源码按桶分好（保持原有先后顺序）。"""
        mine: dict[str, list[str]] = {"pub": [], "detail": [], "consent": []}
        for it in _css_scan(source):
            kind = it["kind"]
            if kind == "comment":
                continue
            if kind in ("at-stmt", "rule"):
                chunk = source[it["start"]:it["end"]]
                mine[bucket(it["prelude"]) if kind == "rule" else "pub"].append(chunk)
                continue
            prelude = it["prelude"].strip()
            inner = source[it["body_start"]:it["body_end"]]
            if prelude.startswith(("@media", "@supports")):
                sub = walk(inner)
                for name in ("pub", "detail", "consent"):
                    if sub[name]:
                        mine[name].append(prelude + "{" + "".join(sub[name]) + "}")
                continue
            mine["pub"].append(source[it["start"]:it["end"]])
        return mine

    # 逐条扫一遍源文件，按原始顺序落进三个桶（顶层条目逐个入桶，保证顺序）
    for it in _css_scan(text):
        kind = it["kind"]
        if kind == "comment":
            continue
        if kind in ("at-stmt", "rule"):
            chunk = text[it["start"]:it["end"]]
            name = bucket(it["prelude"]) if kind == "rule" else "pub"
            {"pub": pub, "detail": det, "consent": con}[name].append((take(), chunk))
            continue
        prelude = it["prelude"].strip()
        inner = text[it["body_start"]:it["body_end"]]
        if prelude.startswith(("@media", "@supports")):
            sub = walk(inner)
            for name, sink in (("pub", pub), ("detail", det), ("consent", con)):
                if sub[name]:
                    sink.append((take(), prelude + "{" + "".join(sub[name]) + "}"))
            continue
        pub.append((take(), text[it["start"]:it["end"]]))

    pub.sort(key=lambda x: x[0])
    det.sort(key=lambda x: x[0])
    con.sort(key=lambda x: x[0])
    return ("\n".join(x[1] for x in pub),
            "\n".join(x[1] for x in det),
            "\n".join(x[1] for x in con))


def _css_audit(src: str, outputs: dict[str, str]) -> list[str]:
    """压完逐条对账：源码里每一条规则的「选择器 + 声明体」都必须原样出现在某份产物里，
    产物里也不能多出源码没有的东西（声明体的比较用同一套压缩规则归一）。"""
    def sig(text: str) -> set:
        got = set()
        for it in _css_scan(text):
            if it["kind"] == "rule":
                got.add((tuple(_css_split_sel(it["prelude"])),
                         _css_minify(text[it["body_start"]:it["body_end"]]).rstrip(";")))
            elif it["kind"] == "at-block":
                prelude = it["prelude"].strip()
                body = text[it["body_start"]:it["body_end"]]
                if prelude.startswith(("@media", "@supports")):
                    for sub in sig(body):
                        got.add(sub)
                else:
                    got.add(((prelude,), _css_minify(body).rstrip(";")))
        return got

    src_sig = sig(src)
    out_sig: set = set()
    for text in outputs.values():
        out_sig |= sig(text)
    missing = src_sig - out_sig
    extra = out_sig - src_sig
    errs = []
    if missing:
        errs.append(f"压缩/拆分后丢了 {len(missing)} 条规则，第一条：{sorted(missing)[0][0][:1]}")
    if extra:
        errs.append(f"产物里多出 {len(extra)} 条源码没有的规则：{sorted(extra)[0][0][:1]}")
    return errs


def consent_css_link() -> str:
    """Cookie 同意抽屉的样式：只有 data-consent-required="1" 时才跟着页面走。
    consent.js 认的就是 <html data-consent-required>，两边同一个开关，不会出现
    「抽屉弹出来了但没有样式」的错配。"""
    if CONSENT_REQUIRED != "1":
        return ""
    return ('<link rel="stylesheet" href="/assets/css/consent.min.css'
            f'?v={asset_ver("assets/css/consent.min.css")}">')


def consent_js() -> str:
    """Cookie 同意脚本：只有 data-consent-required="1" 时才跟着页面走。

    现在（2026-12-03 起）接的是 GA4，开关为 "1"：每页都发一份 consent.min.js,
    由它按同意状态决定是否加载 gtag.js。*/"""
    if CONSENT_REQUIRED != "1":
        return ""
    return ('<script src="/assets/js/consent.min.js'
            f'?v={asset_ver("assets/js/consent.min.js")}" defer></script>')



# 2026-12-06 AdSense 站点验证：所有内容页 <head> 末尾加载官方 loader。
# 顺序要求：先内联 Consent Mode v2 的 default=denied，再加载 adsbygoogle.js；
# 这样广告脚本读取同意状态时默认值已经在 dataLayer 里。consent.js 稍后加载时看到
# window.__dhConsentDefault 就不会重复入队 default，只做 update。
#
# 调试免统计（noga，2026-12-07 站长令「把自己的调试IP屏蔽后台统计」）：出口 IP
# 拿不到且会轮换，所以用 localStorage 标记代替。?noga=1 打开时写入标记，?noga=0
# 清除（留一个解除口）；带标记时 consent.js 整条 GA 链路短路——不加载 gtag.js、
# 不发 config、同意项一律保持 denied（见 assets/js/consent.js 的 NOGA）。这里是
# 最早的一段，保证标记在任何 defer 脚本之前就落盘并交给 window.__dhNoGA。
# 无标记时这段只是多读一次 localStorage，后面的行为与以前逐字一致。
# 2026-12-08 站长令：带 noga 标记时 AdSense loader 也不加载（避免调试流量成无效流量）；
# 无标记时由内联脚本插入同一个 loader，默认仍全部 denied。
# 2026-12-12 站长令「noga值改成每天的日历」：localStorage 不再存永久开关 "1"，改存「当天日期」
# （YYYY-MM-DD，浏览器本地时区）；只有「存值 == 今天」才算生效，过了午夜自动失效、广告与统计
# 一起恢复。写入后顺手用 replaceState 把地址栏上的 noga 参数清掉：自己用 ?noga=1 照旧生效
# （本次与当天的站内跳转都算），但复制 / 分享出去的链接不再带参数——旧版谁点了以后整站永久
# 无广告（2026-12-10 审计 P1 收入 bug）。旧版留在 localStorage 里的 "1" 不等于今天，第一次
# 访问时顺手清掉，老访客自动恢复广告。其他调试参数（gah / addebug）不动：前者每次带参数才生效，
# 后者自带 24 小时过期，都不会被分享链接带成永久状态。
#
# 拆成模块级常量：404 页不挂 AdSense（noindex 错误页不需要广告），但也需要同一段 noga，
# 否则在那里 ?noga=1 只能靠 consent.js 自己兜底（2026-12-07 低危批 #11）。
_NOGA_INLINE = (
    "(function(){var m=/[?&]noga=([01])(?:&|$)/.exec(location.search),v=m?m[1]:\"\",n=false;"
    "var d=new Date(),k=d.getFullYear()+\"-\"+(\"0\"+(d.getMonth()+1)).slice(-2)+\"-\"+(\"0\"+d.getDate()).slice(-2);"
    "try{if(v===\"1\")localStorage.setItem(\"noga\",k);else if(v===\"0\")localStorage.removeItem(\"noga\");"
    "var s=localStorage.getItem(\"noga\");if(s&&s!==k)localStorage.removeItem(\"noga\");"
    "n=v===\"1\"||s===k;}catch(e){n=v===\"1\";}"
    "if(n)window.__dhNoGA=1;"
    "if(m){try{var u=new URL(location.href);u.searchParams.delete(\"noga\");"
    "history.replaceState(null,\"\",u.pathname+u.search+u.hash);}catch(e){}}"
    # 2026-12-09 回归修复：原来 CSS 用 html:not(.js) 判断「没 JS 就不占位」，但 js 类只有 app.min.js 才加，
    # 详情页 / 指南文章页不加载 app.min.js，于是这两类页（1600+ 详情页 + 指南）广告格整页 display:none。
    # 改成 ga-js：凡是挂了 AdSense 内联脚本的页面（本行在 adsense_head 里）都先打上，没 JS 时才缺这个类。
    "document.documentElement.className+=\" ga-js\";})();"
)

# 2026-12-09 四 AI 会诊批准：?addebug=1 广告调试开关（站长验收广告格用）。
# 持久化方式与 noga 同类：?addebug=1 写入 localStorage.addebug=1（站内跳转不带参数也继续生效），
# ?addebug=0 清除。只在 noga 未生效时有意义——noga 是「整页不加载 AdSense」，它优先：
# 两个同时带时广告格照旧被摘除，console 里提示一句。开着的页面 <html> 带 ga-debug 类：
# CSS 里「未填充 / .is-ga-dead 收起」两条规则不生效，格子常显，另加虚线框与 DEBUG 角标。
_ADDEBUG_INLINE = (
    "(function(){var m=/[?&]addebug=([01])(?:&|$)/.exec(location.search),v=m?m[1]:\"\",d=false,e=0;"
    # 2026-12-09 Hark 评审建议③：localStorage 存过期时间戳（写入时 +24h），超过就自动失效并清掉，
    # 防忘了关、调试流量一直当无效流量打广告；?addebug=1 每次带参数重开一个新 24h 窗，?addebug=0 立即清。
    "try{"
    "if(v===\"1\"){e=Date.now()+864e5;localStorage.setItem(\"addebug\",String(e));}"
    "else if(v===\"0\")localStorage.removeItem(\"addebug\");"
    "e=parseInt(localStorage.getItem(\"addebug\")||\"\",10)||0;"
    "if(e&&e<=Date.now()){e=0;localStorage.removeItem(\"addebug\");}"
    "d=v===\"1\"||e>0;}catch(err){d=v===\"1\";e=d?Date.now()+864e5:0;}"
    "if(!d)return;"
    "if(window.__dhNoGA){try{console.info(\"[addebug] noga=1 优先：AdSense 已整页摘除，addebug 不生效\");}catch(e){}return;}"
    "window.__dhAdDebug=1;document.documentElement.className+=\" ga-debug\";"
    "try{console.info(\"[addebug] 已开启（24 小时后自动失效，至 \"+new Date(e).toLocaleString()+\"；?addebug=0 立即关）：未填充 / 空盒保持可见（虚线框 + DEBUG 角标），事件输出到 console\");}catch(x){}"
    "})();"
)

# 2026-12-09 手机正文格尺寸实验（?gah=108|288|auto）：只对当前页第一个 .ga-slot 生效，且只在手机断点（<769px）
# 生效；不进 localStorage——每次带参数才生效，忘不了关；不带参数的访问一个字节都不变。
# 108 = 现状（正文格现在也是 108）；288 = 300×250 素材位（288 − 上下边框 2 − 上下内边距 6 = 280）；
# auto = 不限高、去掉 overflow，把尺寸交回 Google（官方对响应式单元的建议形态）。
# 这是实验开关，不是正式方案：填充验证通过后再把 288 写进 CSS 全量。
_GAH_INLINE = (
    "(function(){var m=/[?&]gah=(108|288|auto)(?:&|$)/.exec(location.search);if(!m)return;"
    "window.__dhGah=m[1];"
    "try{console.info(\"[gah] 正文格尺寸实验：\"+m[1]+\"（只对当前页第一个广告格生效，去掉参数即还原）\");}catch(e){}"
    "})();"
)


# 2026-12-08 AdSense「防广告屏蔽恢复」（Ad blocking recovery）标签：AdSense 后台
# Privacy & messaging → Ad blocking recovery 当天已发布（Published，pub-6092071115962598），
# 后台给出的两段标签原样放在这里，跟着 adsense_head() 进每个挂广告的页面 <head> 末尾。
#   ① fundingchoicesmessages …/i/pub-…?ers=1  防屏蔽消息主体
#   ② signalGooglefcPresent                  给广告 iframe 的「本页有恢复脚本」信号
# 与 AdSense loader 同一道 noga 门控：?noga=1（或 localStorage 里存着今天的日期）时两段都不加载、
# iframe 也不插——站长调试流量绝不能触发防屏蔽检测。第①段原本是静态 <script src>，
# 为了能门控改成同一写法（内联判 __dhNoGA 后动态插入 <script async>），src 与参数不变。
# CSP 2026-12-08 已放行 fundingchoicesmessages.google.com（script-src / connect-src /
# frame-src），内联段走 script-src 的 'unsafe-inline'。
# 后台另有一段更长的「error protection」可选标签，本站暂不装（主标签才是功能本体）。
_ADBLOCK_RECOVERY = (
    "<script>if(!window.__dhNoGA){var fcs=document.createElement(\"script\");fcs.async=true;"
    "fcs.src=\"https://fundingchoicesmessages.google.com/i/pub-6092071115962598?ers=1\";"
    "document.head.appendChild(fcs);}</script>\n"
    "<script>if(!window.__dhNoGA){(function() {function signalGooglefcPresent() {"
    "if (!window.frames['googlefcPresent']) {if (document.body) {const iframe = "
    "document.createElement('iframe'); iframe.style = 'width: 0; height: 0; border: none; "
    "z-index: -1000; left: -1000px; top: -1000px;'; iframe.style.display = 'none'; "
    "iframe.name = 'googlefcPresent'; document.body.appendChild(iframe);} else "
    "{setTimeout(signalGooglefcPresent, 0);}}}signalGooglefcPresent();})();}</script>"
)


# 2026-12-09 CF Web Analytics 从「边缘注入」改成「手动嵌入 + noga 门控」（站长批「改」）。
# 原状：CF 后台 = Automatic setup，beacon 由 Cloudflare 在边缘塞进 HTML，页内没有标签可关，
# 所以 ?noga=1 的调试访问照样进 CF 统计（GA / AdSense 早有 window.__dhNoGA 门控，CF 是最后一处漏网）。
# 现在：后台切「Enable with JS Snippet installation」，beacon 改由这里内联判断后才动态插入，
# 与 AdSense loader 同一套写法、同一道门；没有标记时与官方 snippet 等价（beacon.min.js +
# data-cf-beacon 里的 token）。代价：动态插入比边缘注入晚一点，首屏前就离开的极短停留可能不计，
# 换来调试流量彻底不进统计。token 是 bricksub.com 在 Web Analytics 的站点 tag，不是密钥；换站点才要改。
_CF_BEACON_TOKEN = "f0bf781ae01a42b3b256774125d28cb2"


def cf_analytics_head() -> str:
    """CF Web Analytics beacon（手动嵌入 + noga 门控，2026-12-09）。"""
    return (
        "<script>if(!window.__dhNoGA){var b=document.createElement(\"script\");b.defer=true;"
        "b.src=\"https://static.cloudflareinsights.com/beacon.min.js\";"
        "b.setAttribute(\"data-cf-beacon\",'{\"token\": \"" + _CF_BEACON_TOKEN + "\"}');"
        "document.head.appendChild(b);}</script>"
    )


# 2026-12-09 Consent Mode v2 静态地区默认值（二审方案 B 节，站长批「全修」）。
# Google 只对「看到欧洲同意消息的人」在 CMP 里 update 同意状态，EEA/英/瑞之外必须由站点自己
# 下默认值（Google 原文）；所以这里是两层，按 IP 匹配 ISO 3166-2 码（写 "EU"/"EEA"/"UK" 会被
# 静默忽略）。region 段必须排在全局段之前；同一信号在更具体的一段里出现过，就以那一段为准。
#   ① 需事前同意的法域 → 四个信号全部 denied（欧洲的放行交给 Google 认证 CMP 的 update）
#   ② 其余地区（美国、日本、港台韩、加澳、中国、新加坡、印度、巴西…）→ 全部 granted，
#      访客可在页脚「Cookie 设置」一键关
# 2026-12-13 站长拍板「cn也开」：原来单独一段给 CN/SG/IN/BR 只关广告的三层变成两层，这四国
# 改走 ② 的全局 granted。依据：AdSense 强制事前同意的只有 EEA/英国/瑞士；这四国的广告收入本来
# 可忽略，锁非个性化换不到合规收益。以后不要再把这段加回来（要加先问站长）。
# 数组是「数据不是代码」：只增不减，季度复核一次；改这里必须同步 build 断言（见 _assert_consent_regions）。
_CONSENT_DENIED_ALL = (
    # EU 27
    "AT", "BE", "BG", "HR", "CY", "CZ", "DK", "EE", "FI", "FR", "DE", "GR", "HU",
    "IE", "IT", "LV", "LT", "LU", "MT", "NL", "PL", "PT", "RO", "SK", "SI", "ES", "SE",
    # EEA 其余三国
    "IS", "LI", "NO",
    # 英国、瑞士（Google 把 CH 并入欧洲三地）
    "GB", "CH",
    # 欧盟领土但独立 ISO 码的海外省 / 领地：漏一个就是法国 / 西班牙公民拿 granted
    "GF", "GP", "MQ", "RE", "YT", "AX",
    # fail-closed（二审 §B「暂缓」：魁北克 25 号法 / 土耳其 KVKK / 俄罗斯 152-FZ 偏同意制，
    # 核完法条前先 denied；三国流量对收入的贡献可忽略，宁可少收不可漏判）
    "CA", "TR", "RU",
)


def _assert_consent_regions() -> None:
    """二审 R4：数组漏国 / 重复 / 误删在构建期就拦住，不带上线。

    只查结构不查法条：长度、重复、关键码必须在位（欧洲三地 + 海外领地 + fail-closed 三国）。
    数组只增不减——真要多加国家，改上面的常量并同步这里的数量。"""
    for name, codes, want in (
        ("_CONSENT_DENIED_ALL", _CONSENT_DENIED_ALL, 41),
    ):
        if len(set(codes)) != len(codes):
            raise SystemExit(f"{name} 有重复的 ISO 码：{sorted({c for c in codes if codes.count(c) > 1})}")
        if len(codes) != want:
            raise SystemExit(f"{name} 应有 {want} 个 ISO 码，实际 {len(codes)} 个（漏国就是漏判）")
        for code in codes:
            if not (len(code) == 2 and code.isalpha() and code.isupper()):
                raise SystemExit(f"{name} 里的 {code!r} 不是 ISO 3166-2 两位大写码")
    for must in ("DE", "FR", "GB", "CH", "NO", "GF", "RE", "AX", "CA", "TR", "RU"):
        if must not in _CONSENT_DENIED_ALL:
            raise SystemExit(f"_CONSENT_DENIED_ALL 缺关键码 {must}")


ADSENSE_ENABLED = False  # 2026-12-20 站长「先把网站的广告关掉」：整站不再加载 AdSense，也不出广告位。
                         # 改回 True 即恢复原来的 adsense_head() 与广告位脚本（代码保留，未删）。

# 2026-12-20 站长「现在修」：重开广告时 AdSense 只允许在生产域名输出。
# Hark 广告数据分析：2,976 次浏览只有 140 次展示，其中 754 次来自 127.0.0.1 的本地预览——
# 本地构建出的 HTML 和线上一模一样，所以闸门必须放在运行时按 hostname 判断，不能只在构建期判断。
# 广告代码本身（client / slot / push 逻辑）一字不改，这里只控制「什么时候输出」。
ADSENSE_PROD_HOSTS = ("clmow.github.io",)
ADSENSE_HOST_GATE_JS = (
    "window.__dhAdHost=window.__dhAdHost||function(){try{var h=String(location.hostname||\"\").toLowerCase();"
    "return " + "||".join(f'h==="{x}"' for x in ADSENSE_PROD_HOSTS) + ";"
    "}catch(e){return false;}};"
)


def adsense_head() -> str:
    denied = ",".join(f'"{c}"' for c in _CONSENT_DENIED_ALL)
    if not ADSENSE_ENABLED:
        # 只留 GA4 的 Consent Mode 默认值与 __dhNoGA 兼容位，广告 loader 与广告位一律不输出
        return (
            "<script>" + _NOGA_INLINE +
            "window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
            "window.__dhConsentDefault=true;"
            'gtag("consent","default",{ad_storage:"denied",ad_user_data:"denied",'
            'ad_personalization:"denied",analytics_storage:"denied",wait_for_update:500,'
            f'region:[{denied}]}});'
            'gtag("consent","default",{ad_storage:"denied",ad_user_data:"denied",'
            'ad_personalization:"denied",analytics_storage:"granted",wait_for_update:500});</script>\n'
        )
    return (
        "<script>" + _NOGA_INLINE + _ADDEBUG_INLINE + _GAH_INLINE +
        "window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
        "window.__dhConsentDefault=true;"
        'gtag("consent","default",{ad_storage:"denied",ad_user_data:"denied",'
        'ad_personalization:"denied",analytics_storage:"denied",wait_for_update:500,'
        f'region:[{denied}]}});'
        'gtag("consent","default",{ad_storage:"granted",ad_user_data:"granted",'
        'ad_personalization:"granted",analytics_storage:"granted",wait_for_update:500});</script>\n'
        "<script>" + ADSENSE_HOST_GATE_JS +
        "if(!window.__dhNoGA&&window.__dhAdHost()){var s=document.createElement(\"script\");s.async=true;"
        "s.src=\"https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6092071115962598\";"
        "s.crossOrigin=\"anonymous\";"
        # 2026-12-09 评审终审：loader 明确没加载成（拦截插件 / 网络）才立即收起格子；
        # 普通超时走广告格自己的 12 秒计时（见 _GA_PUSH_JS），5 秒会把慢网络的正常填充误收起。
        # 2026-12-15 站长批「修」：那条 12 秒后来改成 5 秒、硬顶 60 秒改成 15 秒，理由见 _GA_PUSH_JS 里的注释。
        # 2026-12-09 Hark 评审建议②：loader 慢加载时，12s 到点格子先收起，之后填进来就永不再显示。
        # onload 记两个标记（__dhGaLoaded / __dhGaLoadedAt）并广播 dh:ga-loaded，_GA_PUSH_JS 的收起计时据此顺延。
        "s.onerror=function(){window.__dhGaFailed=1;"
        "try{document.dispatchEvent(new Event(\"dh:ga-failed\"));}catch(e){}};"
        "s.onload=function(){window.__dhGaLoaded=1;window.__dhGaLoadedAt=Date.now();"
        "try{document.dispatchEvent(new Event(\"dh:ga-loaded\"));}catch(e){}};"
        "document.head.appendChild(s);}</script>"
        "\n" + _ADBLOCK_RECOVERY +
        # CF Web Analytics beacon 挂在这里，让 7 个内容页模板一次到位（同一道 noga 门控）；
        # 404 页不挂 AdSense，单独在 head 里调 cf_analytics_head()。
        "\n" + cf_analytics_head()
    )


# 模块级跑一次（不是每页跑 3000 次）：数组坏了就在构建一开始就停
_assert_consent_regions()


# 2026-12-06 安全 meta：全站每一页都在 <head> 前部带 referrer 策略与 CSP。
# 静态托管（GitHub Pages + Cloudflare 代理）给不了响应头，只能走 <meta>；
# 因此 frame-ancestors 不写（规范里在 meta 中会被忽略，防点击劫持留给 Cloudflare 头）。
#
# CSP 白名单的每一条都有出处（2026-12-06 用 headless Chromium 实测线上首页/详情页/
# 指南页/英文首页，抓到的第三方请求 + Google 官方 AdSense/GA4 CSP 文档）：
#   pagead2.googlesyndication.com   AdSense loader / show_ads_impl / bg 脚本、SODAR 像素
#   *.googlesyndication.com         tpc（广告位 iframe）、其它广告子域（官方文档）
#   *.doubleclick.net               广告 iframe（googleads.g / bid.g）、GA 的 g.doubleclick
#   *.adtrafficquality.google       ep1/ep2 SODAR 脚本、iframe、图片、xhr
#   *.google.com / *.gstatic.com    广告与 GA 的脚本/图片/连通（含 recaptcha aframe）
#   www.googletagmanager.com        gtag.js（GA4 唯一加载入口）
#   *.google-analytics.com / *.analytics.google.com  GA4 收集端点
#   script.google.com              投票 / 提交 API（fetch）
#   *.googleusercontent.com         上面 Apps Script 的 302 落地域
#   static.cloudflareinsights.com   Cloudflare 在边缘注入的 Web Analytics beacon
#   csp.withgoogle.com              Google 广告用来探测 frame-ancestors 的 iframe 探针
#                                   （线上实测出现），拦了会影响广告位判定
#   fundingchoicesmessages.google.com   AdSense「隐私和消息」（Google 认证 CMP）的脚本、
#                                   同意弹窗 iframe 与回调（2026-12-08 #12 补；启用前先放行，
#                                   否则 EEA/英/瑞士访客的同意弹窗会被 CSP 静默拦掉）
#   站内：6553 段内联 script、8 段 <style>、5127 个行内 style、3450 个 onerror 兜底
#   → 只能 'unsafe-inline'（不为了 CSP 去重构脚本）；'unsafe-eval' 按 AdSense 官方
#   严格 CSP 模板带上，避免广告脚本静默失效。
#   img-src 放开 https:：广告素材/统计像素来自轮换的 Google 域（含各地区 google.* TLD，
#   CSP 不支持 google.* 通配），图片不能执行脚本，漏放一个域就是静默没广告。
#   upgrade-insecure-requests 不加：站内有 2 条指向 www.ftoday.co.kr 的 http:// 外链，
#   强行升级可能把「原文」链接打不开。
SECURITY_CSP = " ".join([
    "default-src 'self';",
    "base-uri 'self';",
    "object-src 'none';",
    "form-action 'self';",
    "script-src 'self' 'unsafe-inline' 'unsafe-eval'"
    " https://pagead2.googlesyndication.com https://*.googlesyndication.com"
    " https://*.doubleclick.net https://*.g.doubleclick.net"
    " https://*.adtrafficquality.google"
    " https://www.googletagmanager.com https://*.googletagmanager.com"
    " https://*.google-analytics.com https://*.analytics.google.com"
    " https://*.googleadservices.com https://*.googletagservices.com"
    " https://adservice.google.com https://*.gstatic.com"
    " https://fundingchoicesmessages.google.com"
    " https://static.cloudflareinsights.com;",
    "style-src 'self' 'unsafe-inline';",
    "img-src 'self' data: https:;",
    "font-src 'self' data:;",
    "media-src 'self';",
    "connect-src 'self' https://script.google.com https://*.googleusercontent.com"
    " https://pagead2.googlesyndication.com https://*.googlesyndication.com"
    " https://*.doubleclick.net https://*.g.doubleclick.net"
    " https://*.adtrafficquality.google https://*.google.com"
    " https://www.googletagmanager.com https://*.googletagmanager.com"
    " https://*.google-analytics.com https://*.analytics.google.com"
    " https://*.googleadservices.com https://*.gstatic.com"
    " https://fundingchoicesmessages.google.com"
    " https://cloudflareinsights.com;",
    "frame-src 'self' https://*.googlesyndication.com https://*.doubleclick.net"
    " https://*.adtrafficquality.google https://*.google.com"
    " https://www.googletagmanager.com https://*.googleadservices.com"
    " https://*.googletagservices.com https://*.2mdn.net https://csp.withgoogle.com"
    " https://fundingchoicesmessages.google.com;",
    "worker-src 'self' blob:;",
    "manifest-src 'self'",
])


# 指南合集 / 分类页的 <html> 也要有 js 类（2026-12-08）：这两类页不加载 assets/js/app.js，
# 而 html.js 是 app.js 第一行才加上的；style.css 里
# `html:not(.js) .card.is-sp, html:not(.js) .cat-sp, html:not(.js) .gd-sp{display:none}`
# 于是把它们服务端渲染的广告格整卡藏掉了（广告从「app.js 插回来」改成服务端直出之后，
# 这条按老逻辑写的隐藏规则成了死标记）。这两个模板各插一行内联脚本顶上，语义与 app.js 一致：
# 真·无 JS 的浏览器仍旧命中隐藏规则，空广告框不会出现。
JS_CLASS_JS = "<script>document.documentElement.classList.add('js')</script>"

def security_meta() -> str:
    """所有页面 <head> 前部：referrer 策略 + CSP（meta 下发，静态托管没有响应头）。"""
    return ('<meta name="referrer" content="strict-origin-when-cross-origin">\n'
            f'<meta http-equiv="Content-Security-Policy" content="{SECURITY_CSP}">')


def _js_minify(src: str) -> tuple[str, str]:
    """压 JS：优先 rjsmin（PyPI，纯 Python），并用 quickjs 真编译一遍确认语法零错误；
    两个都没装就原样输出（页面照常工作，只是不省字节）。返回 (代码, 说明)。"""
    note = "原样输出"
    out = src
    try:
        import rjsmin
        out = rjsmin.jsmin(src)
        note = f"rjsmin {len(src)}→{len(out)} B"
    except Exception as exc:                                    # pragma: no cover
        note = f"未压缩（rjsmin 不可用：{exc}）"
    try:
        import quickjs
        # 只解析、不执行：外面再包一层函数，函数体照常编译，但一行都不会跑
        # （app.js 是 IIFE，直接 eval 会因为没有 DOM 而报错，那不算语法问题）。
        quickjs.Context().eval("void function(){" + out + "}")
    except ImportError:                                         # pragma: no cover
        note += " · 未做语法校验（quickjs 不可用）"
    except Exception as exc:                                    # pragma: no cover
        if out != src:
            raise SystemExit(f"压缩后的 app.min.js 语法错误，已停止构建：{exc}")
        note += f" · 语法校验问题：{exc}"
    else:
        note += " · 语法校验通过"
    return out, note


def build_assets() -> None:
    """构建期生成 style.min.css / detail.min.css / app.min.js（每次构建都重写）。"""
    src = CSS_SRC.read_text(encoding="utf-8")
    pub, det, con = _css_partition(src)
    pub_min, det_min, con_min = _css_minify(pub), _css_minify(det), _css_minify(con)
    errs = _css_audit(src, {"style": pub_min, "detail": det_min, "consent": con_min})
    if errs:
        print("样式压缩/拆分对账未通过，已停止构建：", file=sys.stderr)
        for line in errs:
            print("  · " + line, file=sys.stderr)
        raise SystemExit(1)
    CSS_MIN.write_text(pub_min, encoding="utf-8")
    CSS_DETAIL.write_text(det_min, encoding="utf-8")
    CSS_CONSENT.write_text(con_min, encoding="utf-8")
    js_out, js_note = _js_minify(JS_SRC.read_text(encoding="utf-8"))
    JS_MIN.write_text(js_out, encoding="utf-8")
    # 四个小脚本（复制按钮 / 赞踩 / 分类胶囊条 / Cookie 同意）同样在构建期压成 .min.js：
    # 源码留在 assets/js/*.js 给人看，页面只引用 .min.js。
    aux_bits = []
    for name in ("copy", "votes", "jump", "consent", "qrcode", "esim-qr"):
        aux_src = JS_AUX_DIR / f"{name}.js"
        if not aux_src.exists():
            continue
        aux_out, aux_note = _js_minify(aux_src.read_text(encoding="utf-8"))
        (JS_AUX_DIR / f"{name}.min.js").write_text(aux_out, encoding="utf-8")
        aux_bits.append(f"{name}.js {len(aux_src.read_bytes()) / 1024:.1f} KB → "
                        f"{name}.min.js {len(aux_out.encode()) / 1024:.1f} KB")
        if "语法校验通过" not in aux_note:
            print(f"  ! {name}.min.js {aux_note}", file=sys.stderr)
    raw, pub_b, det_b = len(src.encode()), len(pub_min.encode()), len(det_min.encode())
    # 工具块样式：单独一个文件（不并进 style.css / detail.css，否则全站 ?v= 缓存键都会变）；
    # 只有指南工具页与 eSIM 详情页引用它。源码在 assets/css/esim-qr.css 给人看。
    if ESIMQR_CSS_SRC.exists():
        eq_min = _css_minify(ESIMQR_CSS_SRC.read_text(encoding="utf-8"))
        ESIMQR_CSS_MIN.write_text(eq_min, encoding="utf-8")
        print(f"  工具样式：esim-qr.css {len(ESIMQR_CSS_SRC.read_bytes()) / 1024:.1f} KB → "
              f"esim-qr.min.css {len(eq_min.encode()) / 1024:.1f} KB（只挂在工具指南与 eSIM 详情页）")
    # 指南目录折叠样式：同样单独压一份，只有指南页引用（style.css 不动，别的页面 ?v= 不变）
    if GDTOC_CSS_SRC.exists():
        gt_min = _css_minify(GDTOC_CSS_SRC.read_text(encoding="utf-8"))
        GDTOC_CSS_MIN.write_text(gt_min, encoding="utf-8")
        print(f"  目录样式：gd-toc.css {len(GDTOC_CSS_SRC.read_bytes()) / 1024:.1f} KB → "
              f"gd-toc.min.css {len(gt_min.encode()) / 1024:.1f} KB（只挂在指南页）")
    print(f"  样式：style.css {raw / 1024:.1f} KB → style.min.css {pub_b / 1024:.1f} KB"
          f" + detail.min.css {det_b / 1024:.1f} KB（详情/分类/合规页才加载）"
          f" + consent.min.css {len(con_min.encode()) / 1024:.1f} KB"
          f"（只有 CONSENT_REQUIRED=1 才引用，现在是 {CONSENT_REQUIRED}）")
    print(f"  脚本：app.js {len(JS_SRC.read_bytes()) / 1024:.1f} KB → app.min.js {len(js_out.encode()) / 1024:.1f} KB（{js_note}）")
    if aux_bits:
        print("  辅助脚本：" + " · ".join(aux_bits))




def e(value: object) -> str:
    return html.escape("" if value is None else str(value), quote=True)


def safe_url(value: object) -> str:
    """只放行 http:// 与 https://。

    href 里的 `javascript:` / `data:` / `vbscript:` 在 HTML 转义后依然可执行，
    所以外链（url / source_url / source 里抓到的原帖）在渲染前统一过一遍协议白名单。
    不通过就返回空串，调用处渲染成不可点的文本。

    规则与 md_deals 并入前、validate 数据体检共用 common.http_url（2026-12-07 #3）。
    """
    return http_url(value)


def display_url(value: object) -> str:
    """页面「给人看」的网址：把 %E7%89%A1... 这类百分号编码还原成中文原字。

    工行那类中文路径存下来就是 388 个字符的编码串，直接印在页面上没法看、也没法
    抄给别人。展示文本一律过这里；href / JSON-LD / 剪贴板仍用原始地址（见 copy_url）。
    """
    s = ("" if value is None else str(value)).strip()
    if not s:
        return ""
    try:
        return urllib.parse.unquote(s)
    except Exception:
        return s


def copy_url(value: object) -> str:
    """写进剪贴板的地址：只把非 ASCII 字符按 UTF-8 百分号编码。

    中文原网址直接复制出去，粘到微信 / Telegram / 邮件里常常不会被识别成链接；
    统一成纯 ASCII 的编码形式，href 与粘贴两处都能直接用。safe 里留着 % 是为了
    不把数据里本来就编码好的地址二次编码。
    """
    s = ("" if value is None else str(value)).strip()
    if not s:
        return ""
    return urllib.parse.quote(s, safe=":/?#[]@!$&'()*+,;=%")


# 当前正在渲染的页面语言。main() 里每个页面渲染前设置一次，`bi()` / `ui()` 据此只取一侧文案，
# 页面里不再同时存在中英两份 DOM。
CUR_LANG = "zh"


def set_lang(lang: str) -> None:
    global CUR_LANG
    CUR_LANG = "en" if lang == "en" else "zh"


def bi(zh: str, en: str, cls: str = "") -> str:
    """单语片段：只输出当前页面语言的一份文案（zh / en 都已转义）。

    文案仍在调用处成对书写，方便一处维护两种语言；构建时按页面语言取一侧，
    不再生成 <span class="t-zh"> + <span class="t-en"> 的双份 DOM（体积与节点数减半）。
    cls 参数保留给旧调用点，单语输出下已无需要。
    """
    return en if CUR_LANG == "en" else zh


def ui(key: str, **fmt) -> str:
    """界面文案的单语片段；带占位符的 key 用 fmt 填。"""
    zh, en = U[key]
    if fmt:
        return bi(zh.format(**fmt), en.format(**fmt))
    return bi(zh, en)


def al(zh: str, en: str) -> str:
    """无障碍标签：构建时按当前语言直接写成 aria-label，不用再在 DOM 上挂 data-al-zh/-en 让 JS 回填。"""
    return f'aria-label="{e(en if CUR_LANG == "en" else zh)}"'


_SRC_CUE = r"实读|复核|重核|实测|核对|复测|重测|重刷|结账实测|倒计时|Last Updated|rechecked|recheck|verified|checked"
_SRC_DATE_AUDIT = re.compile(r"\s*20\d{2}[-/年][\d\-/.]*\s*[^，,。;；｜|]{0,10}?(?:" + _SRC_CUE + r")", re.I)
_SRC_SPLIT_CUE = re.compile(r"(?:" + _SRC_CUE + r")", re.I)


def _strip_parens(text: str) -> str:
    """去掉所有成对括号里的内容（中文（）与英文 ()，支持嵌套）。"""
    out: list[str] = []
    depth = 0
    for ch in text:
        if ch in "（(":
            depth += 1
            continue
        if ch in "）)":
            if depth > 0:
                depth -= 1
            continue
        if depth == 0:
            out.append(ch)
    return "".join(out)


_AMT_RE = re.compile(
    r"(?<![A-Za-z0-9.$])((?:US\$|A\$|HK\$|S\$|NZ\$|C\$|\$|€|£|¥|￥|zł)\s?\d[\d,.]*|[\d][\d,.]*\s?%)"
)


def _bold_amounts(escaped: str) -> str:
    """在已经转义过的纯文本里给金额/百分比加 <strong>（不会碰到 URL 与属性）。"""
    return _AMT_RE.sub(lambda m: f"<strong>{m.group(1)}</strong>", escaped)


def _split_prose_bullets(text: str) -> list[str] | None:
    """长段落按分号切成 2–6 条要点；太短的尾巴并回上一条，避免「至」这类 1–2 字条目。

    合并用的分号跟随段落语言：英文页用半角 ";"，否则 EN 正文会出现全角标点（构建体检会拦）。
    """
    sep = "；" if re.search(r"[\u4e00-\u9fff]", text) else "; "
    parts = [p.strip(" 　") for p in re.split(r"[；;]", text) if p.strip(" 　")]
    if len(parts) < 2:
        return None
    merged: list[str] = []
    for part in parts:
        if merged and len(part) <= 6:
            merged[-1] = merged[-1] + sep + part
        else:
            merged.append(part)
    if len(merged) < 2:
        return None
    if len(merged) > 6:
        merged = merged[:5] + [sep.join(merged[5:])]
    return merged


def prose_html(text: str, cls: str = "") -> str:
    """详情页的长段落（优惠内容 / 参与条件）：>80 字且带分号时切成要点列表。

    只用于详情页；首页卡片的 .row2 仍是一行摘要，不动。
    """
    if not text:
        return ""
    bullets = _split_prose_bullets(text) if len(text) > 80 else None
    if bullets:
        lis = "".join(f"<li>{_bold_amounts(e(b))}</li>" for b in bullets)
        return f'<ul class="dp-list{(" " + cls) if cls else ""}">{lis}</ul>'
    return f"<p{(' class="' + cls + '"') if cls else ''}>{e(text)}</p>"


def shots_html(deal: dict, is_en: bool) -> str:
    """条目配图（2026-12-09 JegoTrip）：md 里 shots 列表逐项渲染成图，跟在「优惠内容」正文后。

    只放行站内路径（/assets/...）：中英页共用同一组图，alt / 说明按语言取。
    图放 assets/deals/<id>/（构建不清这个目录），懒加载、写死宽高防布局抖动。
    """
    out: list[str] = []
    for item in deal.get("shots") or []:
        if not isinstance(item, dict):
            continue
        src = str(item.get("src") or "")
        if not (src.startswith("/") and not src.startswith("//")):
            continue
        alt = (item.get("alt_en") if is_en else item.get("alt")) or item.get("alt") or item.get("alt_en") or ""
        cap = (item.get("caption_en") if is_en else item.get("caption")) or item.get("caption") or item.get("caption_en") or ""
        w, h = int(item.get("w") or 0), int(item.get("h") or 0)
        dims = f' width="{w}" height="{h}"' if w and h else ""
        cap_html = f"<figcaption>{e(cap)}</figcaption>" if cap else ""
        out.append(
            f'<figure class="gd-fig dp-shot"><img src="{e(src)}"{dims} loading="lazy" decoding="async" alt="{e(alt)}">{cap_html}</figure>'
        )
    return "".join(out)


def clean_source_label(src: object, max_seg: int = 2, max_len: int = 72) -> str:
    """把「来源」压成只写来源名的一句话（Zov 2026-12-02 #30173/#30176：来源就是来源）。

    deals.json 里的 source 是审计记录，带（2026-… 实读：…）这类括号长注与
    「；2026-… 复核…」尾巴。渲染时只取前 2 个来源名：剥括号、在一句里的
    实读/复核/verified 处截断、按 + / ； / ｜ 分段，最长 72 字符。
    原始数据不删，只影响输出。
    """
    if src is None:
        return ""
    text = str(src).strip()
    if not text:
        return ""
    text = _strip_parens(text)
    text = re.split(r"[｜|]", text)[0]
    text = _SRC_DATE_AUDIT.split(text)[0]
    parts: list[str] = []
    for chunk in re.split(r"\s*[＋+；;]\s*", text):
        chunk = _SRC_SPLIT_CUE.split(chunk)[0].strip(" ·，,、:：+＋")
        if chunk:
            parts.append(chunk)
        if len(parts) >= max_seg:
            break
    out = re.sub(r"\s+([,，.;；])", r"\1", " + ".join(parts))
    if len(out) > max_len:
        out = out[:max_len].rstrip(" +·、,，;；:：") + "…"
    return out or "官方页面"


# ---------------------------------------- 首页展开卡「来源」只留文字（2026-12-12 Zov）
# 站长：「检查一下所有情报，首页卡片展开之后来源那里删掉网址只留简单文字」。
# 只用于首页卡片的 detail-foot（详情页 / 分类页 / 归档页的来源与链接照旧）。
_SRC_URL_RX = re.compile(r"(?:https?:)?//[^\s\u3000，,。；;、：（）()【】\[\]<>\"'「」《》]+", re.I)
_SRC_WWW_RX = re.compile(r"www\.[^\s\u3000，,。；;、：（）()【】\[\]<>\"'「」《》]+", re.I)
# 裸域名（含子域与后面的路径）；.js / .ts 这类是「Node.js」等技术名，不当域名删
_SRC_HOST_RX = re.compile(
    r"(?<![A-Za-z0-9@._/:\-])"
    r"(?:[A-Za-z0-9](?:[A-Za-z0-9\-]{0,61}[A-Za-z0-9])?\.)+"
    r"(?!(?:js|ts|py|rb|rs|go|java|css|scss|json|yml|yaml|html|htm)(?![A-Za-z0-9]))"
    r"[A-Za-z]{2,24}(?![A-Za-z0-9])(?::\d+)?"
    r"(?:/[^\s\u3000，,。；;、：（）()【】\[\]<>\"'「」《》]*)?"
)
# 域名被删后掉下来的纯路径片段（/pack/、/hc/en-gb/articles/…）
_SRC_PATH_RX = re.compile(r"(?<![\w:/])/(?:[A-Za-z0-9._~%\-]+)(?:/[A-Za-z0-9._~%\-]+)*/?")
# 论坛帖的相对路径片段（detail/128、t/topic/3241976）
_SRC_REL_RX = re.compile(r"(?<![\w/])(?:[a-z][a-z0-9_-]{0,15}/)+\d{2,}(?![\w-])")
# 「的 .pp.ua 页」这类前头带点的后缀残留
_SRC_DOT_HOST_RX = re.compile(
    r"(?<![\w])\.(?:[A-Za-z0-9-]+\.)*[A-Za-z]{2,24}(?![A-Za-z0-9])"
    r"(?:/[^\s\u3000，,。；;、：（）()【】\[\]<>\"'「」《》]*)?"
)
_SRC_EDGE = " ·，,、:：+＋；;-–—/／|。.．"
# 网址被删后只剩这些泛词的片段（「perq.sh 目录」→「目录」），整段丢掉
_SRC_DROP_SEG = {
    "目录", "报道", "帖", "帖子", "团队", "官方", "官网", "官方网站", "官方页面", "页面", "网站", "站点",
    "blog", "post", "report", "listing", "directory", "team", "page", "site",
}
_SRC_GENERIC_ONLY = _SRC_DROP_SEG | {
    "官方主页", "网页", "online", "website", "official", "official site", "official page", "official website",
}


def _src_cut_blank(m: re.Match) -> str:
    """删网址；左右都是英文 / 数字时留一个空格，免得两个词粘在一起。"""
    s, end = m.span()
    text = m.string
    if s and end < len(text) and text[s - 1].isascii() and text[s - 1].isalnum() \
            and text[end].isascii() and text[end].isalnum():
        return " "
    return ""


def _strip_source_urls(text: str) -> str:
    for rx in (_SRC_URL_RX, _SRC_WWW_RX, _SRC_DOT_HOST_RX, _SRC_HOST_RX, _SRC_PATH_RX, _SRC_REL_RX):
        text = rx.sub(_src_cut_blank, text)
    return re.sub(r"[ \u3000]{2,}", " ", text).strip()


def _tidy_source_label(label: str) -> str:
    """删完网址收拾标点：空括号、空段、开头的 + / 、 / 冒号、挂在 + 上的「与和及」、连着顿号。

    只动 URL 被删掉的来源行；没有网址的条目仍走上游 clean_source_label 的老结果。
    """
    label = re.sub(r"（\s*）|\(\s*\)", " ", label)
    label = re.sub(r"[「『《【]\s*[」』》】]", "", label)
    label = re.sub(r"[\"“]\s*[\"”]", "", label)
    parts: list[str] = []
    for part in label.split(" + "):
        part = part.strip(_SRC_EDGE + " \u3000")
        part = re.sub(r"^(?:and|plus)\s+", "", part, flags=re.I)
        part = re.sub(r"^的\s*", "", part)
        part = re.sub(r"\s*的\s*(?:页|页面|网站|站|帖|文|说明|文档)\s*$", "", part)
        if part and part.lower() not in _SRC_DROP_SEG:
            parts.append(part)
    out = " + ".join(parts)
    out = re.sub(r"(?:\s*[+＋]\s*)+", " + ", out)
    out = re.sub(r"\s*[与和及、]\s*\+\s*", " + ", out)
    out = re.sub(r"\s*\+\s*[与和及、]\s*", " + ", out)
    out = re.sub(r"\s*[与和及、]\s*$", "", out)
    # 删域名后掉下来的英文衔接词：「page at + …」「… plus」「+ and the …」「server.com's」
    out = re.sub(r"(?:^|(?<=\s))['’]s\s+", "", out)
    out = re.sub(r"^(?:site|website|page)\s+and\s+", "", out, flags=re.I)
    out = re.sub(r"\b(?:at|on|from|via|in|to|by|with)\s+(and|plus)\b", r"\1", out, flags=re.I)
    out = re.sub(r"\band\s+plus\b", "and", out, flags=re.I)
    for _ in range(3):
        out = re.sub(
            r"\s+(?:at|and|plus|from|on|via|of|by|with|in|to|for|the|its|their|official)\s*(?=$|\+|[,，;；])",
            "", out,
        )
    out = re.sub(r"\s*\+\s*", " + ", out)
    out = re.sub(r"(官网首页|官方网站|官网|官方)\s+(?=[\u4e00-\u9fff])", r"\1", out)
    out = re.sub(r"[ \u3000]{2,}", " ", out)
    out = re.sub(r"\s+([，,、；;：。])", r"\1", out)
    out = re.sub(r"\s*([，,、；;])(?:\s*[，,、；;])+", r"\1", out)
    out = out.strip(_SRC_EDGE + " \u3000")
    if out[:1].isascii() and out[:1].islower():
        out = out[:1].upper() + out[1:]
    return out


def card_source_label(src: object, empty_label: str) -> str:
    """首页展开卡「来源」：先删网址与裸域名，再收拾标点；删空了用 empty_label 兜底，不留空行。"""
    raw = "" if src is None else str(src)
    stripped = _strip_source_urls(raw)
    if stripped == raw.strip():
        # 没有网址：与改动前一致；只有空来源的兜底跟着语言走
        label = clean_source_label(raw)
        return empty_label if label in ("", "官方页面") else label
    label = _tidy_source_label(clean_source_label(stripped))
    if not label or label.lower() in _SRC_GENERIC_ONLY:
        return empty_label
    return label


def tt(zh: str, en: str) -> str:
    """原生 title 提示：纯图形徽标（没有可见文字）鼠标悬停时用同一句文案补一句说明。"""
    return f'title="{e(en if CUR_LANG == "en" else zh)}"'


def end_day(deal: dict, today=None) -> tuple[str, str]:
    """截止日的短写法 (中文, English)：「7月6日」/「Jul 6」。

    截止年份与今年不同时带上年份（「2028年7月6日」/「Jul 6, 2028」），
    否则 2028 年才截止或 2025 年就已结束的活动看上去像今年（审计 B-L1）。
    """
    end = parse_date(deal.get("end", ""))
    if not end:
        return "", ""
    zh, en = short_date(deal["end"]), short_date_en(end)
    if today is not None and end.year != today.year:
        zh, en = f"{end.year}年{zh}", f"{en}, {end.year}"
    return zh, en


def iso_day(deal: dict) -> str:
    """截止日的 ISO 写法 YYYY-MM-DD（2026-12-13 站长批「统一」：绝对日期全站一种写法）。

    只给「绝对截止日」用（分类卡 >30 天的截止、归档卡的「X结束」）；「剩 N 天 / 今天截止 /
    长期有效」这类语义标签不动，详情页的年份+M/D 堆叠块也不动。
    """
    end = parse_date(deal.get("end", ""))
    return end.isoformat() if end else ""


def deadline_html(deal: dict, today) -> str:
    """首页卡片第 3 行的截止信息。

    2026-12-05 Jun：首页卡片收起、展开都不再显示截止日 / 剩余天数 / 长期有效
    （剩余天数挪到详情页会标下）。只有已结束的条目保留「X结束 / Ended X」，归档卡照旧。
    行内 3D 沙漏只在卡片展开后出现（CSS `.card.open .dl-hg`）。
    """
    end = parse_date(deal.get("end", ""))
    if not end or end >= today:
        return ""
    hg = icon3d("hourglass", "hg-i dl-hg")
    dz, de = end_day(deal, today)
    return f'<span class="deadline">{hg}{bi(dz + "结束", "Ended " + de)}</span>'


def added_day(deal: dict, today) -> str:
    """卡片上展示的收录日期（YYYY-MM-DD）。

    数据里理论上一定有 added，但外部脚本 / 手工追加可能只写了 added_at，
    渲染层再兜一层，保证不会出现空的「收录 · 」。
    """
    return str(deal.get("added") or deal.get("added_at") or today.isoformat())[:10]


def added_epoch_ms(deal: dict) -> int:
    """入库时刻的整数毫秒时间戳（搜索索引里给 .hit 结果行排序用）。

    前端原来只能比较 added_at / added 这类字符串，.hit 行与首页卡片的排序口径对不齐；
    构建期把它折成一个数字，按「最新」排序时两边就能用同一个刻度比较。
    解析不了就退到日期零点，再不行给 0（排到最后，不会报错）。
    """
    raw = str(deal.get("added_at") or "").strip()
    if raw:
        try:
            return int(datetime.fromisoformat(raw).timestamp() * 1000)
        except ValueError:
            pass
    d = parse_date(deal.get("added"))
    if d:
        return int(datetime(d.year, d.month, d.day, tzinfo=TZ).timestamp() * 1000)
    return 0


def short_deadline(deal: dict, today) -> tuple[str, str]:
    """跳转卡第二行用的极短截止提示（(中文, English)）。"""
    end = parse_date(deal.get("end", ""))
    if not end:
        return U["ongoing"]
    left = (end - today).days
    if left < 0:
        return (U["ended_word"][0], U["ended_word"][1])
    if left == 0:
        return U["ends_today"]
    if left == 1:
        return U["ends_tomorrow"]
    if left <= 30:
        return (f"剩{left}天", f"{left}d left")
    iso = iso_day(deal)
    return (iso, iso)


# ---------------------------------------------------------------- 价值展示
# 只看「上限」会把 Coinbase 的 $2,000 排到第一，所以排序与展示都优先用
# value_expected（可预期到手金额）。单位统一折成 ≈$ 后再附原币，方便横向对比。
_USD_RATE = {
    "$": 1.0,
    "USDT": 1.0,
    "USD": 1.0,
    "£": 1.27,
    "€": 1.08,
    "¥": 0.14,
    "HKD": 0.128,
    "₹": 0.0119,
    "JPY": 0.0065,  # 「¥」在日区条目里是日元（见 _yen_is_jpy），按数据里各条「≈$」的口径约 1 USD ≈ 154 JPY
}
_MONEY_RE = re.compile(r"(USDT|USD|HKD|[$€£¥₹])\s*([\d,]+(?:\.\d+)?)")
_MONEY_SUFFIX_RE = re.compile(r"([\d,]+(?:\.\d+)?)\s*(USDT|USD|HKD)")


_EST_NUM = r"[≈约]\s*(?:US)?\$\s*([\d,]+(?:\.\d+)?)(?:\s*[–-]\s*(?:US)?\$?\s*([\d,]+(?:\.\d+)?))?"
# 括号里折算值后面只剩一个计价周期（「约 $10/月」「≈$70 a month」）：把周期挂回折算值上，
# 不再留下一个孤零零的「（/月）」（2026-12-04 详情页体检 #3）
_EST_UNIT_RE = re.compile(r"^(?:[/／]\s*\S{1,3}|a month|a year|per month|per year|monthly|yearly)$", re.I)


def _paren_estimate(raw: str) -> tuple[str | None, str]:
    """把「（≈$42）」里的折算值抽出来（返回「$42」「$4–5」「$10/月」这种标签），并把那段数字从原文里去掉。"""
    m = re.search(r"[（(]([^）()]*?[≈约]\s*(?:US)?\$\s*[\d,]+(?:\.\d+)?[^）()]*)[）)]", raw)
    if not m:
        return None, raw
    inner = m.group(1)
    found = re.search(_EST_NUM, inner)
    if not found:
        return None, raw
    est = float(found.group(1).replace(",", ""))
    label = f"${est:,.0f}"
    if found.group(2):
        label += f"–{float(found.group(2).replace(',', '')):,.0f}"
    rest = re.sub(r"[,，\s]*" + _EST_NUM, "", inner).strip(" ，,、")
    if rest and _EST_UNIT_RE.match(rest):
        label += rest.replace("／", "/").replace(" ", "") if rest[0] in "/／" else " " + rest
        rest = ""
    if rest:
        lp, rp = ("(", ")") if CUR_LANG == "en" else ("（", "）")
        new = raw[: m.start()] + lp + rest + rp + raw[m.end():]
    else:
        new = raw[: m.start()] + raw[m.end():]
    return label, new.strip()


def value_text(raw: str, deal: dict) -> str:
    """对任意语言的 value 原文做同一套折算：
    括号里的折算值提前、非美元金额补 ≈$ 对照、上限型补期望值。"""
    exp = value_expected(deal)

    # 原文自己就以「≈$67 / 约 $1,200」开头：它就是作者给的折算值，不再去括号里另抽一个
    # （「≈$67 返现（…倒赚约 $11）」以前会被抽成 ≈$11，2026-12-06 修）
    if _EST_PREFIX_RE.match(raw):
        return raw

    est, rest = _paren_estimate(raw)
    if est is not None:
        return f"≈{est} · {rest}" if rest else f"≈{est}"

    if is_high_cap(deal):
        return f"≈${exp:,.0f} · {raw}" if raw else f"≈${exp:,.0f}"

    m = _MONEY_RE.search(raw) or None
    cur = num = None
    if m:
        cur, num = m.group(1), m.group(2)
    else:
        m2 = _MONEY_SUFFIX_RE.search(raw)
        if m2:
            num, cur = m2.group(1), m2.group(2)
    if cur and num:
        if cur in ("$", "USD", "USDT"):
            return raw  # 本来就是美元，不用再折一次
        if cur == "¥" and _yen_is_jpy(raw, deal):
            cur = "JPY"
        usd = float(num.replace(",", "")) * _USD_RATE.get(cur, 1.0)
        return f"≈${usd:,.0f} · {raw}"

    if exp <= 0:
        return raw
    return f"≈${exp:,.0f} · {raw}" if raw else f"≈${exp:,.0f}"


_JPY_HINT_RE = re.compile(r"日元|円|日本|JPY|\byen\b", re.I)


def _yen_is_jpy(raw: str, deal: dict) -> bool:
    """「¥」中日两用：原文写了日元 / 円 / 日本，或条目区服是日区时按日元折算，其余仍按人民币。"""
    if _JPY_HINT_RE.search(raw):
        return True
    return bool(re.match(r"\s*\[(?:日区|日本区|日本)\]", str(deal.get("regions") or "")))


# 中文价值文案开头的折算值：「≈$22 · …」「≈$60/年 · …」「≈$119.88（…）」「约 $1,200+（…）」
_ZH_LEAD_EST_RE = re.compile(
    r"^[≈约]\s*\$\s*(\d[\d,]*(?:\.\d+)?(?:–\d[\d,]*(?:\.\d+)?)?)(/[^\s·（(，,；;]{1,2})?"
)
_EST_UNIT_EN = {"月": "/mo", "年": "/yr", "天": "/day", "日": "/day", "周": "/wk", "季": "/qtr"}
# 英文原文里作者手写的折算值（about / approx. / roughly / ~ / ≈ + $金额 + 可选周期）
_EN_EST_CORE = (
    r"(?:about|approx\.?|approximately|roughly|around|~|≈)\s*(?:US)?\$\s*\d[\d,]*(?:\.\d+)?"
    r"(?:\s*[–-]\s*\$?\s*\d[\d,]*(?:\.\d+)?)?"
    r"(?:\s*/\s*[A-Za-z]{1,5}\b|\s+(?:a|per)\s+(?:month|year|day|week)|\s+monthly|\s+yearly)?"
)
_EN_EST_LEAD_RE = re.compile(rf"^{_EN_EST_CORE}", re.I)
_EN_EST_PAREN_RE = re.compile(rf"\s*[（(]\s*{_EN_EST_CORE}\s*[)）]", re.I)
_EN_EST_PAREN_HEAD_RE = re.compile(rf"([（(])\s*{_EN_EST_CORE}\s*[,;，；]\s*", re.I)
_EN_EST_PAREN_TAIL_RE = re.compile(rf"\s*[,;，；]\s*{_EN_EST_CORE}\s*(?=[)）])", re.I)
_EN_EST_TAIL_RE = re.compile(rf"\s*[,;，；]\s*{_EN_EST_CORE}\s*$", re.I)


def _en_value_text(raw_en: str, deal: dict) -> str:
    """英文价值文案：折算值一律用中文那边算好的（value_estimate），英文原文里手写的折算值去掉，免得两个数打架。"""
    zh_txt = value_text((deal.get("value") or "").strip(), deal)
    m = _ZH_LEAD_EST_RE.match(zh_txt)
    if not m:
        return raw_en
    unit = m.group(2) or ""
    if unit:
        unit = _EST_UNIT_EN.get(unit.lstrip("/／")[:1], "")
    est = f"≈${m.group(1)}{unit}"
    lead = _EN_EST_LEAD_RE.match(raw_en)
    if lead:
        return est + raw_en[lead.end():]
    rest = _EN_EST_PAREN_RE.sub("", raw_en)
    rest = _EN_EST_PAREN_HEAD_RE.sub(r"\1", rest)
    rest = _EN_EST_PAREN_TAIL_RE.sub("", rest)
    rest = _EN_EST_TAIL_RE.sub("", rest)
    rest = " ".join(rest.split())
    return f"{est} · {rest}" if rest else est


def value_pair(deal: dict, en: dict) -> tuple[str, str]:
    """卡面价值徽标：中文取 value，英文取 value_en（缺字段时退回原文）；「≈$」折算值两边同源。"""
    raw_en = (en.get("value") or "").strip() or (deal.get("value") or "").strip()
    return value_text((deal.get("value") or "").strip(), deal), _en_value_text(raw_en, deal)


def check_value_estimates(deals: list[dict], en_map: dict) -> list[str]:
    """中英卡面「≈$」必须一致：完整价值文案开头的折算值、折叠卡胶囊里的 ≈$ 都比一遍。"""
    out: list[str] = []
    for deal in deals:
        v_zh, v_en = value_pair(deal, en_map.get(deal["id"], {}))
        mz, me = _ZH_LEAD_EST_RE.match(v_zh), _ZH_LEAD_EST_RE.match(v_en)
        a, b = (mz.group(1) if mz else None), (me.group(1) if me else None)
        bz, be = value_badge(v_zh, "zh"), value_badge(v_en, "en")
        bz_est = bz if bz.startswith("≈") else None
        be_est = be if be.startswith("≈") else None
        if a != b or bz_est != be_est:
            out.append(f"{deal['id']}: 中文 {v_zh[:40]!r}（胶囊 {bz}） / 英文 {v_en[:40]!r}（胶囊 {be}）")
    return out


# ------------------------------------------------------- 收起态价值胶囊
# 折叠卡右上角只放「一眼就知道值多少钱」：≈$ 折算值，或核心金额 + 极短单位。
# 括号里的补充说明、第二段条件全部留给展开态那个完整的「实际价值」气泡，
# 胶囊不再靠 text-overflow: ellipsis 截断成「$500 GLM-5.3 月用…」。
_EST_PREFIX_RE = re.compile(r"^[≈约]\s*\$\s*(\d[\d,]*(?:\.\d+)?)")
_BADGE_MONEY_RE = re.compile(
    r"(?:US|HK|A|C|NZ)?\$\s*\d[\d,]*(?:\.\d+)?"
    r"|[£€¥₹₩]\s*\d[\d,]*(?:\.\d+)?"
    # 2026-12-06：币种代码写在金额前也算（CNY 150,000 / PLN 1,300 / JPY 20,000）。
    # 以前只认「金额 + 代码」和后缀代码，这三条英文卡在去掉括号后就找不到金额，
    # 退到介词前收口只剩一个「Up」。
    r"|(?:USD|USDT|CNY|RMB|JPY|KRW|EUR|GBP|HKD|AUD|CAD|SGD|NZD|CHF|TWD|THB|MYR|RM|INR"
    r"|AED|SAR|PLN|CZK|HUF|RON|SEK|NOK|DKK|BRL|MXN|ZAR|TRY|IDR|PHP|VND|ILS|EGP|PKR)"
    r"\s?\d[\d,]*(?:\.\d+)?"
    r"|\d[\d,]*(?:\.\d+)?\s*(?:USDT|USD|HKD|AUD|CAD|EUR|GBP)"
)
# 紧跟在金额后面的型号 / 规格记号（GLM-5.3、GPT-5、H100、v2）：带着它才说得清
# 这笔额度是给哪个模型的，「$500/mo」去掉它就成了通用额度。
_MODEL_AFTER_RE = re.compile(
    r"\s*(?:of|on|for)?\s*([A-Za-z][A-Za-z0-9.\-]*)"
)
# 期间词：判定「/月」「/年」这类单位，以及它是挂在哪个金额上
_VAL_PERIOD_RE = re.compile(
    r"(月用量|年用量|每月|每年|每日|每周|每晚|/月|/年|/mo\b|/yr\b|monthly|per month|a month|per year|a year)",
    re.I,
)
_VAL_PAREN_RE = re.compile(r"[（(][^（）()]*[）)]")
# 句末逗号只认「全角，」和「后面跟空格的半角 ,」——“100,000”里的千位逗号不能当分句
_VAL_CLAUSE_RE = re.compile(r"\s*(?:[；;，]|,(?=\s)).*$")
_VAL_EDGE_RE = re.compile(r"^[\s/／·→+、]+|[\s/／·→+、]+$")


# 英文徽标的长度预算：手机端卡片胶囊内容宽约 109px（.value 的 max-width:46% +
# 10px 等宽字体），实测 18 个字符以内完整显示，19 个字符起会被省略号截断
# （Hark 复查点名 8 条：19–23 字符）。中文页的 17 个视觉单位是老口径，保持不变。
_EN_BADGE_BUDGET = 18

# 英文长徽标的等价短写：只在超预算时才用，改完仍是完整的说法
_EN_BADGE_SHORT = (
    (r"^Free for a limited time$", "Free (limited)"),
    (r"^Free and open source$", "Free & open source"),
    (r"^A year of (.+)$", r"\1 1yr"),
    (r"^Unlimited for (\d+) hours?$", r"\1h unlimited"),
    (r"\bsandbox minutes\b", "sandbox min"),
    (r"\bwon Naver Pay$", "won"),
    (r"\btokens a night$", "tokens/night"),
    (r"^(\d+) fractional shares$", r"\1 free shares"),
    (r"^(\d+) hours of (.+)$", r"\1h \2"),
    (r"^(.+) daily$", r"\1/day"),
)


def _val_width(s: str) -> int:
    """视觉宽度：中文/全角算 2、半角算 1，用来估算胶囊放不放得下。"""
    return sum(2 if unicodedata.east_asian_width(c) in "WFA" else 1 for c in s)


def value_badge(text: str, lang: str = "zh") -> str:
    """折叠卡胶囊文案：能短就短，但不留半截话。

    1. 「≈$130 · £100 返现」这类已折算的，只留 ≈$130——横向可比的那个数；
    2. 先剥掉括号补充、分句补充，短得了就原样用；
    3. 还是太长，就退到「核心金额（+ 极短单位）」，绝不输出截断的残句。
    """
    t = " ".join((text or "").split())
    if not t:
        return ""
    est = _EST_PREFIX_RE.match(t)
    if est:
        return f"≈${est.group(1)}"

    t = _tight_value(_VAL_PAREN_RE.sub("", t), lang)
    t = _VAL_CLAUSE_RE.sub("", t)
    t = _VAL_EDGE_RE.sub("", " ".join(t.split()))
    # 英文的「a month / a year」尾巴收成 /mo、/yr（中文那头由下面的「每月→/月」管）
    t = re.sub(r"\s+(?:a|per)\s+month$", "/mo", t, flags=re.I)
    t = re.sub(r"\s+(?:a|per)\s+year$", "/yr", t, flags=re.I)
    t = re.sub(r"\s+(?:a|per)\s+day$", "/day", t, flags=re.I)
    t = re.sub(r"\s+(?:a|per)\s+week$", "/wk", t, flags=re.I)
    if lang == "en":
        for pat, rep in _EN_BADGE_SHORT:
            t = re.sub(pat, rep, t, flags=re.I)
    # 手机端胶囊内容宽约 109px：中文 17 个视觉单位 / 英文 18 个字符以内不截断；
    # 中文结尾是 /月、/年 这类单位后缀时再多给 3 个视觉单位的余量
    budget = 17 if lang == "zh" else _EN_BADGE_BUDGET
    if _val_width(t) <= budget + (
        3 if lang == "zh" and re.search(r"/(?:mo|yr|day|wk|月|年|日|周|晚)$", t) else 0
    ):
        return t

    amounts = list(_BADGE_MONEY_RE.finditer(t))
    if amounts:
        def _cash(match: re.Match) -> str:
            return re.sub(r"((?:US|HK|A|C|NZ)?\$|[£€¥₹₩])\s+", r"\1", match.group(0))

        core = _cash(amounts[0])
        # 「Up to …」开头的英文价值：金额本身就是核心，前缀能放下就一起留（与短徽标口径一致）
        up_prefix = ""
        if lang == "en" and re.match(r"(?i)^up to\b", t):
            if _val_width("Up to " + core) <= budget:
                up_prefix = "Up to "
        period = _VAL_PERIOD_RE.search(t)
        if period:
            # 期间词只属于离它最近的那个金额。原文「$40 兑换码 + 每月 $10」里 /月 是 $10 的，
            # 一律套到第一个金额上就会变成「$40/月」——金额与期间张冠李戴。
            near = [a for a in amounts if a.end() <= period.start()]
            far = [a for a in amounts if a.start() >= period.end()]
            cands = [(period.start() - near[-1].end(), near[-1])] if near else []
            cands += [(far[0].start() - period.end(), far[0])] if far else []
            owner = min(cands, key=lambda c: c[0])[1] if cands else amounts[0]
            word = period.group(1).lower()
            if "month" in word or word in ("月用量", "每月", "/月", "/mo"):
                unit = "/mo" if lang == "en" else "/月"
            elif "year" in word or word in ("年用量", "每年", "/年", "/yr"):
                unit = "/yr" if lang == "en" else "/年"
            else:
                unit = ""   # 每日 / 每周 / 每晚没有短单位，就只留金额
            if owner is not amounts[0]:
                # 一次性部分 + 持续的每月部分，两段都留着：$40 + $10/月
                return f"{core} + {_cash(owner)}{unit}"
            model = _MODEL_AFTER_RE.match(t[owner.end():])
            # 只收带数字的型号记号（GLM-5.3 / GPT-5 / H100）；「monthly」「Go」这类词不算
            if model and re.search(r"\d", model.group(1)):
                core = f"{core} {model.group(1)}"
            return f"{up_prefix}{core}{unit}"
        return f"{up_prefix}{core}"
    # 没有金额（免费 / 流量 / 名额类）：英文先把千分位收成 K（90,000 → 90K），
    # 再按介词断句——「90K Qantas points plus 50 status credits」才能在 plus 前收口。
    if lang == "en":
        t = re.sub(r"(\d{1,3}),000\b", r"\1K", t)
    # 先把开头的时间状语收成后缀
    # （「每月 100,000 次请求」→「100,000 次请求/月」），再从分隔符或介词前收住
    suffix = ""
    for pre, suf in (("每月", "/月"), ("每年", "/年"), ("每日", "/日"), ("每周", "/周"), ("每晚", "/晚")):
        if t.startswith(pre):
            t, suffix = t[len(pre):].strip(), suf
            break
    # 英文的 /mo、/night 结尾先摘下来，避免下面按「/」分段时把单位切成半截
    if lang == "en":
        m_period = re.search(r"/(mo|yr|day|wk|night)$", t)
        if m_period:
            suffix = "/" + m_period.group(1)
            t = t[: m_period.start()].strip()
    # 先在符号处分段（「4GB global + 4GB APAC」→「4GB global」），
    # 再在介词前收住（「… plus 15 GB」→ 前半句）；短句宁可整句留着，不把话说半截
    for _ in range(2):
        sym = re.split(r"\s*[/／+·]\s*", t)
        if len(sym) > 1 and sym[0].strip():
            t = sym[0].strip()
            continue
        if _val_width(t + suffix) > (budget if lang == "en" else 23):
            # 在所有介词 / 连词断点里挑「最长的、仍然放得下」的那一段：
            # 不能像以前那样 re.split()[0] 取第一个断点——「Up to 600MB for 30 days」
            # 的第一个断点是 to，会把徽标收成只剩一个「Up」。
            best_cut = ""
            for m in re.finditer(
                r"\s+\b(?:for|on|with|plus|from|after|that|when|and|of|at|to)\b\s*", t
            ):
                piece = t[: m.start()].strip()
                if not piece or (not re.search(r"\d", piece) and _val_width(piece) < 8):
                    continue
                if _val_width(piece) <= (budget if lang == "en" else 23):
                    best_cut = piece
            if best_cut:
                t = best_cut
                continue
        break
    # 英文还超预算：先去掉「Up to 」这种前缀（金额已经在前面优先保留了），
    # 再把千分位收成 K（100,000 requests → 100K requests）
    if lang == "en" and _val_width(t + suffix) > budget:
        t = re.sub(r"(?i)^up to\s+", "", t).strip()
    # 加了单位仍放不下：宁可留着完整短语，也不要半截单位
    if lang == "en" and _val_width(t + suffix) > budget:
        return _VAL_EDGE_RE.sub("", t)
    # 找不到语义断点就整句留着：宁可胶囊略宽，也不输出「Unlimited for 24」这种半截话
    return _VAL_EDGE_RE.sub("", t) + suffix


def title_parts(raw_title: str) -> tuple[str, str]:
    """拆出标题前的 [地区] 标签与正文。"""
    m = re.match(r"^\[([^\]]{1,24})\]\s*(.*)$", raw_title)
    return (m.group(1), m.group(2)) if m else ("", raw_title)


def strip_region_bracket(value: str) -> str:
    """卡片第三行的地区说明去掉 [美区] 这类前缀——标题前的胶囊已经有了。"""
    return re.sub(r"^\s*\[[^\]]{1,24}\]\s*", "", (value or "").strip())


# ------------------------------------------------------------------ 地区代码
# 2026-12-05 Jun：「适用地区」显示改成大写英文地区代码（[美区] → US、[美/加区] → US / CA）。
# 只在渲染层换显示，data 文件里的方括号原文不动：cn_badge / strip_region_bracket /
# _region_key 等仍按方括号原文判定。整标签优先查 REGION_TAG_CODE，查不到再按「/」拆开逐段查
# REGION_TOKEN_CODE（去掉「区 / 站 / 版 / 为主」后缀再查一次）；任何一段查不到就保留原中文。
# 2026-12-06 Jun：地区小标签 GLOBAL 太长，缩成 GLO（中英两站一起改，只是显示层缩写）。
REGION_TAG_CODE = {
    "美股": "US",                 # RackNerd 美国机房，实为美区
    "非美47国": "EX-US",
    "亚洲12国": "ASIA",
    "北欧": "NORDIC",
    "亚太区发卡": "APAC",
    "亚太发卡": "APAC",
    "欧洲+英国": "EU / UK",
    "欧区17国": "EU",
    "全球/按发卡地": "GLO",
    "美/澳/德/港/新马泰/台韩等13国": "MULTI",
    "美/日/港等多区": "MULTI",
    "仅限美国": "US",
    "塞区": "CY",
    "东南亚": "SEA",
}
REGION_TOKEN_CODE = {
    "全球": "GLO", "国际": "GLO", "多": "MULTI",
    "中国": "CN", "中国大陆": "CN", "大陆": "CN",
    "美": "US", "美国": "US", "加": "CA", "加拿大": "CA", "墨": "MX", "墨西哥": "MX",
    "英": "UK", "英国": "UK", "欧": "EU", "EEA欧": "EEA", "德": "DE", "德国": "DE",
    "法": "FR", "法国": "FR", "荷": "NL", "荷兰": "NL", "意": "IT", "西": "ES",
    "波": "PL", "波兰": "PL", "爱尔兰": "IE", "瑞士": "CH", "奥地利": "AT",
    "克": "HR", "罗": "RO", "北欧": "NORDIC",
    "日": "JP", "日本": "JP", "韩": "KR", "韩国": "KR", "台": "TW", "台湾": "TW",
    "港": "HK", "香港": "HK", "澳门": "MO", "新": "SG", "新加坡": "SG",
    "泰": "TH", "泰国": "TH", "马": "MY", "马来": "MY", "马来西亚": "MY",
    "越": "VN", "越南": "VN", "印尼": "ID", "菲": "PH", "菲律宾": "PH",
    "缅": "MM", "缅甸": "MM", "印": "IN", "印度": "IN", "土": "TR",
    "澳": "AU", "澳洲": "AU", "阿联酋": "AE", "卡塔尔": "QA", "沙特": "SA",
    "黎巴嫩": "LB", "哈萨克斯坦": "KZ", "巴西": "BR", "秘鲁": "PE", "萨摩亚": "WS",
    "阿根廷": "AR", "挪威": "NO", "多米尼加": "DO",
}
REGION_CODE_MAX = 4   # 超过 4 个地区写 MULTI，标题前的小标签不被撑长


def region_code(tag: str) -> str:
    """方括号地区标签 → 大写英文代码；无法确定时原样返回。"""
    tag = (tag or "").strip()
    if not tag:
        return ""
    if tag in REGION_TAG_CODE:
        return REGION_TAG_CODE[tag]
    codes: list[str] = []
    for part in re.split(r"\s*/\s*", tag):
        if part in REGION_TAG_CODE:
            code = REGION_TAG_CODE[part]
        else:
            base = re.sub(r"(为主)$", "", part)
            base2 = re.sub(r"(区|站|版)$", "", base)
            code = REGION_TOKEN_CODE.get(base) or REGION_TOKEN_CODE.get(base2) or ""
        if not code:
            return tag
        for c in code.split(" / "):
            if c not in codes:
                codes.append(c)
    if len(codes) > REGION_CODE_MAX:
        return "MULTI"
    return " / ".join(codes)


def region_bracket(value: str) -> str:
    """regions 字段开头的方括号标签原文（没有就空）。"""
    m = re.match(r"^\s*\[([^\]]{1,24})\]", str(value or ""))
    return m.group(1) if m else ""


def region_code_of(deal: dict) -> str:
    """一条 deal 的地区代码：按中文 regions 的方括号算，中英两端一致。"""
    return region_code(region_bracket(deal.get("regions", "")))


def title_region_code(deal: dict) -> str:
    """标题前地区小标签的代码：一律按中文标题的方括号算，英文页（[Global] / [Japan]…）同样出代码。"""
    return region_code(title_parts(deal.get("title", ""))[0])


def region_label_text(tag: str) -> str:
    """标题方括号原文直接当小标签用时（关联卡「地区 · 价值」）：GLOBAL 与地区标签同一缩写口径。"""
    return "GLO" if (tag or "").strip().upper() == "GLOBAL" else tag


def region_value_html(code: str, note: str) -> str:
    """「适用地区」格：代码作主值，方括号后的说明挪到下方灰色小字。"""
    out = f'<span class="rg-code">{e(code)}</span>' if code else ""
    if note:
        out += f'<span class="rg-note">{e(note)}</span>'
    return out


def is_high_cap(deal: dict) -> bool:
    """上限远高于可预期到手金额：抽奖 / 随机 / 阶梯类。"""
    exp = deal.get("value_expected")
    vn = value_num_live(deal)
    return isinstance(exp, (int, float)) and vn > 0 and float(exp) < vn * 0.9


# ------------------------------------------------------------------ favicons
def fav_name(domain: str) -> str:
    return re.sub(r"[^a-z0-9.-]+", "_", (domain or "").lower()).strip("._") or "site"


def _download(url: str, timeout: float = 8.0) -> bytes | None:
    req = urllib.request.Request(url, headers={"User-Agent": FAV_UA, "Accept": "image/*,*/*;q=0.8"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = resp.read(2_000_000)
        return data or None
    except Exception:
        return None


def _save_icon(raw: bytes, dest: Path) -> bool:
    """把任意格式（png / ico / svg 转出的位图）统一成 48×48 WebP（保留透明通道）。"""
    if Image is None or not raw:
        return False
    try:
        icon = Image.open(io.BytesIO(raw))
        icon.load()
    except Exception:
        return False
    if icon.width < 8 or icon.height < 8:
        return False
    icon = icon.convert("RGBA")
    side = max(icon.size)
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    canvas.paste(icon, ((side - icon.width) // 2, (side - icon.height) // 2), icon)
    resample = Image.LANCZOS if side >= FAV_SIZE else Image.BICUBIC
    canvas.resize((FAV_SIZE, FAV_SIZE), resample).save(
        dest, "WEBP", quality=FAV_QUALITY, method=FAV_METHOD
    )
    return True


def _same_site(host: str, domain: str) -> bool:
    """图标地址是否还属于这个域名（含子域、www、同一注册域）。

    有站点把首页的 <link rel="icon"> 指向别家域名（Nodaroo 的 favicon 就指向
    horizon.embernix.org，那是另一家主机商的 Logo），照搬会把别人的牌子挂到我们
    卡片上，所以跨站图标一律不用，退回字母块。
    """
    host = (host or "").lower().split(":")[0]
    domain = (domain or "").lower().split(":")[0]
    if not host or not domain:
        return False
    if host == domain or host.endswith("." + domain) or domain.endswith("." + host):
        return True
    # 同一注册域：比较最后两级；co.uk / com.cn 这类两级公共后缀要比最后三级（2026-12-06 审计）
    h, d = host.split("."), domain.split(".")
    n = 3 if len(d) >= 3 and len(d[-1]) == 2 and d[-2] in _SLD_SUFFIX else 2
    return len(h) >= n and h[-n:] == d[-n:]


_SLD_SUFFIX = {"co", "com", "net", "org", "gov", "edu", "ac", "or", "ne", "go", "gob", "nic"}


def _icon_from_homepage(domain: str) -> bytes | None:
    """兜底：读首页 <link rel="...icon..."> 指到的图标（有些站点不在 /favicon.ico）。"""
    for base in (f"https://{domain}/", f"https://www.{domain}/"):
        page = _download(base)
        if not page:
            continue
        text = page.decode("utf-8", "ignore")
        for tag in re.findall(r"<link[^>]+>", text, re.I):
            if not re.search(r"rel=[\"'][^\"']*icon[^\"']*[\"']", tag, re.I):
                continue
            href = re.search(r"href=[\"']([^\"']+)[\"']", tag, re.I)
            if not href:
                continue
            url = urllib.parse.urljoin(base, href.group(1))
            if not _same_site(urllib.parse.urlsplit(url).netloc, domain):
                continue
            raw = _download(url)
            if raw:
                return raw
    return None


_FAV_FAILURES: dict[str, str] | None = None


def _fav_failures() -> dict[str, str]:
    """读失败缓存；只保留 TTL 内的条目（过期的当作没失败过，允许重试）。"""
    global _FAV_FAILURES
    if _FAV_FAILURES is not None:
        return _FAV_FAILURES
    _FAV_FAILURES = {}
    try:
        raw = json.loads(FAV_FAIL_CACHE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return _FAV_FAILURES
    if not isinstance(raw, dict):
        return _FAV_FAILURES
    now = datetime.now(timezone.utc)
    for dom, stamp in raw.items():
        try:
            at = datetime.fromisoformat(str(stamp))
        except ValueError:
            continue
        if at.tzinfo is None:
            at = at.replace(tzinfo=timezone.utc)
        if (now - at).total_seconds() < FAV_FAIL_TTL_HOURS * 3600:
            _FAV_FAILURES[str(dom)] = at.isoformat()
    return _FAV_FAILURES


def _fav_save_failures() -> None:
    if _FAV_FAILURES is None:
        return
    try:
        FAV_DIR.mkdir(parents=True, exist_ok=True)
        FAV_FAIL_CACHE.write_text(
            json.dumps(_FAV_FAILURES, ensure_ascii=False, indent=0, sort_keys=True) + "\n",
            encoding="utf-8",
        )
    except OSError:
        pass


def ensure_favicon(domain: str) -> bool:
    """把域名图标缓存成 assets/fav/<domain>.webp；有缓存就直接复用。

    失败的域名写进 assets/fav/.failed.json，TTL 内直接返回 False，不再重走网络。
    """
    if not domain:
        return False
    if domain in FAV_SKIP:
        # 站点自己的 favicon 指向别家的 Logo（见 FAV_SKIP），宁可回退字母块
        return False
    FAV_DIR.mkdir(parents=True, exist_ok=True)
    dest = FAV_DIR / f"{fav_name(domain)}.webp"
    if dest.exists() and dest.stat().st_size > 100:
        return True
    failures = _fav_failures()
    if domain in failures:
        return False
    if Image is None:
        return False

    candidates = [
        f"https://www.google.com/s2/favicons?domain={domain}&sz=64",
        f"https://icons.duckduckgo.com/ip3/{domain}.ico",
        f"https://{domain}/favicon.ico",
    ]
    if not domain.startswith("www."):
        # 有些站点裸域不解析（例如 www.antbank.mo），补一轮 www 变体
        candidates += [
            f"https://www.google.com/s2/favicons?domain=www.{domain}&sz=64",
            f"https://www.{domain}/favicon.ico",
        ]
    for url in candidates:
        if _save_icon(_download(url) or b"", dest):
            failures.pop(domain, None)
            _fav_save_failures()
            return True

    raw = _icon_from_homepage(domain)
    if _save_icon(raw or b"", dest):
        failures.pop(domain, None)
        _fav_save_failures()
        return True
    failures[domain] = datetime.now(timezone.utc).isoformat()
    _fav_save_failures()
    return False


# --------------------------------------------------------------------- cards
# 标点两侧的宽松空格全部收窄：「$10 / 月」→「$10/月」、「（Go 」→「（Go」
_VAL_TIGHT_RE = re.compile(r"\s*([/／·→;；])\s*")
_VAL_PAREN_TIGHT_RE = re.compile(r"\s*([（(])\s*")
_VAL_PAREN_END_RE = re.compile(r"\s+([）)])")
# 断点：符号留在上一块末尾（「$10/」「月；」），左括号自己开一块（「（Go ……」）
_VAL_BREAK_RE = re.compile(r"(?<=[/／·→;；])|(?=[（(])")


def _tight_value(text: str, lang: str = "zh") -> str:
    """收窄价值串里符号周围的松散空格（数据里人手写的「 $40 → $1,000 」）。

    英文只在「/」「·」「→」两侧收，括号与分号保留正常英文间距
    （「on Go ($10/month); Go Plus」不能变成「Go($10/month);Go」）；
    中文连括号、分号一起收，避免中文标点前后多出一整格空白。
    """
    t = " ".join((text or "").split())
    if lang == "en":
        t = re.sub(r"\s*([/·→])\s*", r"\1", t)
        return t.replace("·", "\u2009·\u2009")  # 「≈$13 · £10」留一道细缝，不糊成一个词
    t = _VAL_TIGHT_RE.sub(r"\1", t)
    t = _VAL_PAREN_TIGHT_RE.sub(r"\1", t)
    t = _VAL_PAREN_END_RE.sub(r"\1", t)
    return t.replace("·", "\u2009·\u2009")


def value_tokens(text: str, lang: str = "zh") -> str:
    """把价值串切成小块（块之间包着分隔符）。

    手机端气泡宽度不够时要能换行，但优先只在「/」「·」「→」「；」「（」这些
    断点折行——「AUD 10」这类单个金额不会被拆成两行；英文整句说明这类长块
    仍可在词间断行，气泡不会越过卡片右边被裁掉。
    """
    t = _tight_value(text, lang)
    if not t:
        return ""
    blocks = [b for b in _VAL_BREAK_RE.split(t) if b.strip()]
    # 分隔符后面跟着的短块并回前一块：「$10/月」「$40→$1,000」不被拆开
    merged: list[str] = []
    for b in blocks:
        if merged and merged[-1][-1:] in "/／·→;；" and (
            len(b) <= 8 or len(merged[-1]) + len(b) <= 14
        ):
            merged[-1] += b
        else:
            merged.append(b)
    out = []
    for b in merged:
        # 中文块只焊「币种代码 + 金额」这种短搭配（AUD 10 / USD 5），其余空格
        # 一律保留：全焊成 \u00a0 会把「+Adobe 100份3个月Firefly Pro Plus」
        # 变成一整块不可折行的长 token，气泡只能在中途硬断（Firefly Pr / o Plus），
        # 还会留出半空行（Zov 2026-12-02 #30217）。
        if lang == "zh":
            b = re.sub(r"([A-Z]{2,4}) (?=\d)", "\\1\u00a0", b)
        out.append(f'<span class="dval-t">{e(b)}</span>')
    return "".join(out)


def caut_html(deal: dict, cls: str = "caution-tag") -> str:
    """可选的风控小徽标：条目带 caution_badge 时在卡片 / 详情页顶部渲染一枚紧凑胶囊。

    主要给第三方机器人、非官方渠道这类需要先提醒一句的条目用：
      "caution_badge": "谨慎使用第三方机器人"
      "caution_badge_en": "Caution: Third-party bot"
    没写这两个字段的条目完全不出任何元素，布局与以前一模一样。
    """
    zh = (deal.get("caution_badge") or "").strip()
    if not zh:
        return ""
    en = (deal.get("caution_badge_en") or "").strip() or zh
    return f'<span class="{cls}">{bi(e(zh), e(en))}</span>'


def detail_tags(deal: dict, en: dict) -> str:
    cat = deal.get("category", "")
    cat_zh = CAT_META.get(cat, {"label": cat})["label"]
    cat_en = CAT_EN.get(cat, (cat, ""))[0]
    if deal.get("verified"):
        check = f'<span class="dcheck ok">{icon3d("verified-shield", "vs-i")}{ui("verified")}</span>'
    else:
        check = f'<span class="dcheck wait">{ui("unverified")}</span>'
    # 一行紧凑标签：分类、核验状态。展开后的「实际价值」气泡已下线（2026-12-05 Jun），
    # 金额只留卡片右上角的价值徽标。
    # 费用胶囊这里不再重复（2026-12-12 Yet：首页展开后同一个「真正免费」出现两次，
    # 标题下 row2 已经有一枚，展开区只留分类 + 核验）。
    return (
        '<div class="detail-tags">'
        f'<span class="dtag cat">{bi(e(cat_zh), e(cat_en))}</span>'
        f"{check}"
        "</div>"
    )


# 「直达」按钮指向抓取来源（nodeseek / nodeloc / linux.do / Reddit 等原帖），
# 只有条目显式给了 source_url，或 source 里写了原帖链接时才切换；官网链接始终留在详情里。
_SRC_URL_RE = re.compile(r"https?://[^\s）)，,；;】]+")


def monogram_for(deal: dict, en: dict | None) -> str:
    """图标兜底的字母块。

    中文页取品牌首字（「币」「华」），英文页取英文标题的首个字母数字
    （标题带 [Global] 这类前缀时先剥掉），拿不到再退域名首字母——
    英文页不能出现中文字符。
    """
    if CUR_LANG == "en":
        _, title = title_parts((en or {}).get("title") or deal.get("title", ""))
        hit = re.search(r"[A-Za-z0-9]", title)
        if hit:
            return hit.group(0).upper()
        dom = (deal.get("domain") or "").strip()
        return dom[:1].upper() if dom else "?"
    return (deal.get("brand") or "?")[:1].upper()


def brand_name(deal: dict, en: dict | None = None, is_en: bool = False) -> str:
    """品牌名：英文页优先用 deals_en 里的 brand_en，别让 JSON-LD 的 seller 出现中文机构名。

    没有 brand_en 时把原文的半角 / 全角括号统一成英文写法（「Cloady（NeptoLab）」→
    「Cloady (NeptoLab)」）；中文页原样返回。
    """
    raw = str((en or {}).get("brand_en") or deal.get("brand") or "")
    if not is_en:
        return raw
    raw = str(ascii_punct(raw))
    return re.sub(r"\s*\(([^()]*)\)", r" (\1)", raw).strip()


def search_brand_en(deal: dict, en: dict | None = None) -> str:
    """英文搜索索引里的品牌词（2026-12-05 审计：英文索引不留全角括号与韩文商户名）。

    有 brand_en 用 brand_en；否则把品牌名按括号拆开（全角括号先统一成半角），只留纯 ASCII 的段：
    「mobi（kt M모바일）」→「mobi」，「우리WON모바일 (Woori Bank)」→「Woori Bank」，
    「Cloady（NeptoLab）」→「Cloady (NeptoLab)」。一段都不剩（「A모바일（에이모바일）」）就不写品牌，
    英文标题里本来就有英文名（A Mobile）。
    """
    if (en or {}).get("brand_en"):
        return brand_name(deal, en, True)
    raw = str(ascii_punct(str(deal.get("brand") or "")))
    segs = [x.strip() for x in re.split(r"[()]", raw) if x.strip()]
    keep = [x for x in segs if all(0x20 <= ord(ch) < 0x7F for ch in x)]
    if not keep:
        return ""
    return keep[0] + "".join(f" ({x})" for x in keep[1:])


def fav_html(deal: dict, size: int, en: dict | None = None) -> str:
    """站点图标：构建时已落地的用 <img>（WebP）；个别域名下载不到就直接给字母块，避免页面上出现 404。"""
    name = fav_name(deal.get("domain", ""))
    monogram = e(monogram_for(deal, en))
    # 品牌图标的 alt 用品牌名（2026-12-01 SEO 一期）：原来一律 alt=""，等于把图片搜索
    # 与品牌词的关联整段丢掉；纯装饰的站点 logo（.brand-mark）仍然留空。
    alt_raw = str((en or {}).get("brand_en") or deal.get("brand") or deal.get("domain") or "")
    if CUR_LANG == "en":
        # 英文页的 alt 只能有 ASCII：品牌名里的「Cloady（NeptoLab）」「mobi（kt M모바일）」
        # 会把全角括号与韩文带进英文页，build 的 CJK 稽核直接拦下。英文页取括号前的
        # 品牌主名（mobi / UQ mobile），空了再退回域名。
        alt_raw = re.split(r"[（(]", alt_raw)[0]
        alt_raw = re.sub(r"[^\x20-\x7e]", "", ascii_punct(alt_raw)).strip()
        if not alt_raw:
            alt_raw = str(deal.get("domain") or "")
    logo_alt = e(alt_raw)
    if (FAV_DIR / f"{name}.webp").exists():
        return (
            f'<img class="fav" src="/assets/fav/{name}.webp" width="{size}" height="{size}" alt="{logo_alt}" '
            f'loading="lazy" decoding="async" data-fallback="{monogram}" '
            f'onerror="window.__favFallback&&window.__favFallback(this)">'
            f'<span class="fav-fallback" style="display:none" aria-hidden="true">{monogram}</span>'
        )
    return f'<span class="fav-fallback" style="display:grid" aria-hidden="true">{monogram}</span>'


def main_link_kind(deal: dict) -> tuple[str, str]:
    """卡片主按钮的去向与性质，返回 (kind, url)。

    kind = "source"：指向真正的来源原帖（source_url，或 source 里写的原帖链接），
    也包含「条目 url 本身就是第三方报道/论坛帖」的情况——那种页面点过去看到的
    是别人写的文章，不该冒充品牌官网。
    kind = "official"：确实只有官方活动页可点，按钮就老实写「官网」。
    """
    src = safe_url(deal.get("source_url"))
    if not src:
        m = _SRC_URL_RE.search(deal.get("source") or "")
        src = safe_url(m.group(0).rstrip("。.,；;") if m else "")
    official = safe_url(deal.get("url"))
    if src and official and src.rstrip("/") != official.rstrip("/"):
        return "source", src
    if not official:
        return "source", src
    host = (urllib.parse.urlparse(official).hostname or "").lower()
    dom = (deal.get("domain") or "").strip().lower()
    if dom and (host == dom or host.endswith("." + dom)):
        return "official", official
    return "source", official


def deal_affiliate(deal: dict) -> tuple[bool, str]:
    """推广 / 返佣条目的主链接：(是否推广条目, 实际跳转地址)。

    `aff_url` 存在时优先用它，只标了 `affiliate: true` 的条目退回官方 `url`；
    两个字段都没有就返回 (False, "")，现有 236 条数据不会有任何渲染变化。
    跳转地址同样过 safe_url() 白名单，`javascript:` 这类值不会变成可点链接。
    """
    aff_url = safe_url(deal.get("aff_url"))
    if aff_url:
        return True, aff_url
    if deal.get("affiliate"):
        return True, safe_url(deal.get("url"))
    return False, ""


def link_rel(aff: bool) -> str:
    """外链 rel：推广链接按广告披露要求标 sponsored，其他链接沿用 nofollow。"""
    return "sponsored noopener noreferrer" if aff else "noopener nofollow"


def official_link(deal: dict) -> str:
    return safe_url(deal.get("url"))


def url_copy_button(url: object, cls: str = "") -> str:
    """「官方活动链接」那一行的网址：点按复制，不再跳转。

    2026-11-23 Jun 要求：卡片上的网址只用来抄走，不再当作另一个跳转入口（要跳转用右上 /
    底部的官网 ↗、原文 ↗ 按钮）。所以这里是个 <button>：data-copy 里放纯 ASCII 的地址，
    可见文字是人能读的原始网址（中文路径已由 display_url 还原）。
    """
    shown = display_url(url)
    if not shown:
        return ""
    payload = copy_url(url)
    classes = "url-link url-copy" + ((" " + cls) if cls else "")
    aria = al(*U["url_copy_aria"])
    return (
        f'<button class="{classes}" type="button" data-copy="{e(payload)}" {aria} '
        f'{tt(*U["url_copy_aria"])}><span class="uc-text">{e(shown)}{icon("copy", "uc-i")}</span>'
        f'</button>'
    )


def cf_excerpt(text: str, is_en: bool) -> str:
    """展开卡里的「优惠内容」只露开头：中文前 50 字、英文前约 120 字符（尽量落在词边界），
    超出补 ...；完整正文另存在 .cf-body 里，点一下弹浮层看全文。"""
    t = (text or "").strip()
    limit = 120 if is_en else 50
    if len(t) <= limit:
        return t
    cut = t[:limit]
    if is_en:
        sp = cut.rfind(" ")
        if sp >= int(limit * 0.6):
            cut = cut[:sp]
        cut = cut.rstrip(" ,.;:—-")
    return cut + "..."


# 首页卡片展开区的「怎么参与」（2026-12-05 用户）：参与条件 + 参与步骤合成一节，与详情页
# 「怎么参与」同一思路——编号步骤；资格限制并进第 1 步，排除项压成一行「注意：…」；无框无底色。
_HOW_EXCL_ZH = re.compile(r"不计|不返|不再|不含|不包括|不适用|不可|不能|不支持|不得|无法|除外|排除|不参与|不叠加|不退")
_HOW_EXCL_EN = re.compile(r"\b(?:not|no|nothing|never|stops?|except|excluded?|cannot|can't|won't|ineligible|without)\b", re.I)


def how_merged_html(conditions: str, steps: list[str], is_en: bool) -> str:
    """把条件拆成「资格」（并进第 1 步）与「注意」（一行），步骤原样保留、编号列出。"""
    conditions = (conditions or "").strip()
    parts = _split_prose_bullets(conditions) or ([conditions] if conditions else [])
    excl_re = _HOW_EXCL_EN if is_en else _HOW_EXCL_ZH
    elig = [x.strip() for x in parts if x.strip() and not excl_re.search(x)]
    notes = [x.strip() for x in parts if x.strip() and excl_re.search(x)]
    sep = "; " if is_en else "；"
    steps = [x for x in (steps or []) if str(x).strip()] or [ui("see_official")]
    lis = []
    for i, st in enumerate(steps):
        text = _bold_amounts(e(st))
        if i == 0 and elig:
            label = "Eligibility: " if is_en else "资格："
            end = "" if re.search(r"[.。!！?？）)]$", elig[-1]) else ("." if is_en else "。")
            text = f'{text}<span class="how-elig"><b>{label}</b>{_bold_amounts(e(sep.join(elig)))}{end}</span>'
        lis.append(f"<li>{text}</li>")
    note = ""
    if notes:
        label = "Note: " if is_en else "注意："
        note = f'<p class="how-note"><b>{label}</b>{_bold_amounts(e(sep.join(notes)))}</p>'
    return f'<ol class="how-steps">{"".join(lis)}</ol>{note}'


def card(deal: dict, en: dict, today) -> str:
    cost = deal.get("cost", "")
    cost_cls = COST_CLASS.get(cost, "cost-invite")
    expired = bool(deal.get("status") == "expired")
    classes = "card is-expired" if expired else "card"

    steps_src = (en.get("steps") or []) if CUR_LANG == "en" else deal.get("steps", [])
    cond_src = (en.get("conditions") or deal["conditions"]) if CUR_LANG == "en" else deal["conditions"]
    how_html = how_merged_html(cond_src, steps_src, CUR_LANG == "en")

    v_zh, v_en = value_pair(deal, en)

    region_text_zh = strip_region_bracket(deal["regions"])
    region_text_en = strip_region_bracket(en.get("regions") or deal["regions"])
    # 第 3 行打头是截止信息（只有已结束条目才有）。
    # 2026-12-05 Jun：首页卡片不再显示地区说明（region_text_* 只给展开详情里的「适用地区」用），
    # 收起态只留亮点；地区代码仍在标题小标里。row3 只剩截止（归档条目）+ 大陆可用 + 官网/原文 + 详情，靠右。
    # 首页卡片不再显示截止 / 结束字样（deadline_html 保留给其他调用方）。
    # 2026-12-05 Jun（20:58 更正）：「官网 / 原文 ↗」放在金额正上方、与标题首行对齐（.vcol），「详情 ⌄」按钮删除（点卡片头部开合），
    # 「大陆可用」并进第 2 行门槛小标后；第 3 行只剩归档条目的截止字样，其余卡片没有第 3 行。
    # 2026-12-05 21:06 Jun：归档卡底部的「X结束」行也去掉，首页所有卡片都没有第 3 行。
    row3_html = ""

    rtag, title_text = title_parts(
        (en.get("title") or deal.get("title", "")) if CUR_LANG == "en" else deal.get("title", "")
    )
    # 2026-12-13：徽标不再依赖「当前语言的标题里有没有方括号」——英文标题剥掉 [Japan] 这类手写前缀后
    # 仍要出地区徽标，统一按中文标题的 title_region_code 生成（二字码，UK 不用 GB、EU 与 EEA 不合并）。
    region_tag = title_region_code(deal) or rtag
    title_html = f'<span class="rtag">{e(region_tag)}</span>' if region_tag else ""
    title_html += e(title_text)

    hl_zh = e(deal.get("highlight", ""))
    hl_en = e(en.get("highlight") or deal.get("highlight", ""))

    deal_id = e(deal["id"])

    # 外链一律过协议白名单：只有 http(s) 才渲染成可点的 <a>，
    # javascript: / data: 这类值退化成纯文本，不会变成可执行的链接。
    # 只有真原帖才写「原文」，只剩官方活动页的写「官网」，别让人以为点的是原帖。
    # 2026-12-08 站长拍板 B 方案（「首页不放 aff」「都挤不下」）：首页卡片的「官网」按钮
    # **永远跳真官网**（deal["url"]），推广条目也一样——aff_url 只留给详情页的推广按钮，
    # 首页既不跳推广链接、也不挂 aff 小标，rel 回到普通的 nofollow。
    # 没有推广字段的条目照旧走 main_link_kind()（官网 / 原文），行为不变。
    aff, _aff_link = deal_affiliate(deal)
    if aff:
        link_kind, link = "official", official_link(deal)
    else:
        link_kind, link = main_link_kind(deal)
    link = safe_url(link)
    if link_kind == "official":
        go_full, go_short = ui("go_official_full"), ui("go_official_short")
        go_aria = al(*U["go_official_aria"])
    else:
        go_full, go_short = ui("go_full"), ui("go_short")
        go_aria = al(*U["go_aria"])
    if link:
        go_html = (
            f'<a class="go" href="{e(copy_url(link))}" target="_blank" rel="{link_rel(False)}"\n'
            f'             {go_aria}><span class="go-full">{go_full}</span>'
            f'<span class="go-short">{go_short}</span>{icon("external")}</a>'
        )
    else:
        go_html = f'<span class="go">{go_short}</span>'

    official = safe_url(deal.get("url"))
    if official:
        url_dd = url_copy_button(official)
    else:
        url_dd = e(display_url(deal.get("url", "")))

    period = period_block(deal)

    _cf_text = (en.get("content") or deal["content"]) if CUR_LANG == "en" else deal["content"]
    cf_ex = cf_excerpt(_cf_text, CUR_LANG == "en")

    # 2026-12-07 Jun：全站预估金额删除，全文弹层不再显示金额胶囊
    cf_badge = ""
    # 2026-12-07 Jun：首页卡片「官网」下方的金额胶囊删除（badge_html 不再输出）。
    # 2026-12-07 Jun：首页卡片第 2 行只留「费用胶囊 + 亮点」。大陆可用 / caution_badge
    # 不再挂在首页卡片上（详情页、分类页照旧显示；推广链接在官网按钮旁挂「aff」小标，见下）。

    # 展开后才看得到的详情面板不进首屏 DOM：一张卡 60+ 个节点，178 张就是 1.1 万个，
    # 首页 18k 的节点数大半出自这里。放进 <template class="d-tpl">：template 的 content
    # 是惰性的，不在文档树里，不参与样式计算与布局，document.querySelectorAll('*') 也数不到；
    # 展开时由 app.js 的 mountDetail() 把整棵子树搬进 .detail-in，之后的 DOM 与搬迁前
    # 完全一致（0fr→1fr 展开动画、点按复制、赞踩、优惠内容浮层都走原来的选择器）。
    return f"""<article class="{classes}" id="deal-{deal_id}" data-cat="{e(deal.get('category'))}" data-cost="{e(COST_SLUG.get(cost, 'invite'))}"
    data-verified="{1 if deal.get('verified') else 0}" data-end="{e(deal.get('end', ''))}"
    data-added="{e(added_day(deal, today))}" data-added-at="{e(deal.get('added_at') or added_day(deal, today))}"
    data-val-exp="{value_expected(deal):g}" data-key="{deal_id}">
    <div class="card-head">
      <div class="ico-col">{fav_html(deal, 24, en)}</div>
      <div class="card-body">
        <div class="row1">
          <h3>{title_html}</h3>
          <div class="vcol">{go_html}</div>
        </div>
        <p class="row2"><span class="tag {cost_cls}">{bi(e(cost), e(COST_EN.get(cost, cost)))}</span>{bi(hl_zh, hl_en)}</p>
        {row3_html}
      </div>
    </div>
    <div class="detail" id="detail-{deal_id}"><div class="detail-in"><template class="d-tpl"><div class="detail-body">
      {detail_tags(deal, en)}
      <dl class="detail-fields">
      <div class="field wide cf-field" data-cf-title="{e(title_text)}"
           data-cf-value="{e(cf_badge)}" data-cf-foot="{ui('cf_foot')}">
        <button class="cf-btn" type="button" aria-expanded="false"
                {al('查看完整优惠内容', 'View full description')}>
          <span class="cf-row"><span class="cf-kind">{ui("f_what")}</span><span class="cf-more">{ui("cf_full")} ›</span></span>
          <span class="cf-ex">{e(cf_ex)}</span>
        </button>
        <div class="cf-body" hidden>{bi(e(deal['content']), e(en.get('content') or deal['content']))}</div>
      </div>
      <div class="field wide how-field"><dt>{ui("dp_how")}</dt><dd>{how_html}</dd></div>
      <div class="field wide"><dt>{ui("f_regions")}</dt><dd class="rg-dd">{region_value_html(region_code_of(deal), region_text_en if CUR_LANG == "en" else region_text_zh)}</dd></div>
      <div class="field"><dt>{ui("f_period")}</dt><dd>{period}</dd></div>
      <div class="field"><dt>{ui("f_link")}</dt>
        <dd>{url_dd}</dd></div>
      </dl>
      <div class="risk">
        {icon('warn')}
        <span>{bi(e(deal['risk']), e(en.get('risk') or deal['risk']))}</span>
      </div>
      <div class="detail-foot">
        <div class="df-top">
          <a class="dlink" href="/{deal_path(deal_id, CUR_LANG)}"
             {al(*upair('dp_permalink_aria', t=title_text))}>{ui("dp_permalink")} \u2197</a>
          <div class="vote-row">{vote_bar(deal_id)}</div>
        </div>
        <span>{bi(e(f"{U['f_source'][0]} · {card_source_label(deal['source'], '官方来源')}"), e(f"{U['f_source'][1]} · {card_source_label(en.get('source') or deal['source'], 'Official source')}"))}</span>
        <span>{bi(e(f"{U['f_last_verified'][0]} · {deal['last_verified']}"), e(f"{U['f_last_verified'][1]} · {deal['last_verified']}"))}</span>
        <span>{bi(e(f"{U['f_added'][0]} · {added_day(deal, today)}"), e(f"{U['f_added'][1]} · {added_day(deal, today)}"))}</span>
      </div>
    </div></template></div></div>
  </article>"""


# 跳转卡（最新收录 / 高价值榜 / 即将截止 / 抽奖）金额后面那枚极淡的分类徽标
CAT_TAG = {
    "ai": ("AI", "AI"),
    "crypto": ("币", "Crypto"),
    "bank": ("卡", "Cards"),
    "cloud": ("VPS", "VPS"),
    "esim": ("eSIM", "eSIM"),
    "software": ("软件", "Apps"),
}


# 括号补充尾巴：只删括号组本身，**不截后文**（2026-12-12 Hark 复审 blocker 1）。
# 全角「（）」与半角「()」在同一条正则里一起认，不分先后（原来先找全角再找半角，
# 「Kamatera 云主机 (US)（$100）」会漏掉半角那对；嵌套时也会切出「AI（送 $5」这种不配对的半截）。
# `[^（）()]*` 不许跨括号，所以嵌套时先啃内层那对，外层留着，结果仍是配对的整段文字。
_BRACKET_GROUP_RE = re.compile(r"\s*[（(][^（）()]*[）)]")


def card_title(t: str) -> str:
    """首页热榜小卡（`.jump-title`）专用：删掉标题里的括号补充尾巴，后文一个字不动。

    括号里装的是「（含中国内地）」「（1/7 止）」「（原$25…）」这类补充说明，卡片只有两行、
    装不下，删掉能给主标题腾地方；但括号**后面**的正文（「+首单7折」「新客$100额度」）
    必须留着。删完剩不到 6 个字就整条不删（只剩两三个字更看不懂）。
    **只作用于热榜小卡的标题**：content/**/*.md 源、详情卡 H1、页面 <title>、搜索索引、SEO
    一律不动（2026-12-12 站长 A 版效果图拍板）。
    """
    t = (t or "").strip()
    cut = _BRACKET_GROUP_RE.sub("", t)
    cut = re.sub(r"\s{2,}", " ", cut).strip()
    cut = cut.strip(" ：:，,、·-")
    return cut if len(cut) >= 6 else t


def jump_card(deal: dict, en: dict, today, rank: int | None = None) -> str:
    """精简跳转卡：点一下滚到 #deal-<id> 并展开，详情只存一份。

    标题最多两行（超出省略，括号补充尾巴先砍掉，见 card_title）；分类小标（eSIM / VPS / 卡 …）
    留两份：桌面那份 `.jump-cat` 仍在标题下方自己那一行（`.jump-sub` 行首，与地区/截止同一行、
    在最左），手机端换成挂在缩略图左上角的 `.jump-tag`（2026-12-12 站长 A 版）。
    """
    rtag_zh, title_zh = title_parts(deal.get("title", ""))
    rtag_en, title_en = title_parts(en.get("title") or deal.get("title", ""))
    cost = deal.get("cost", "")
    deal_id = e(deal["id"])
    if rank is None:
        rank_html = ""
    else:
        rank_cls = "jump-rank" + (f" r{rank}" if rank <= 3 else "")
        rank_html = f'<span class="{rank_cls}"><i>#</i>{rank}</span>'
    # 截止提示放前面：窄条里被截断时先舍地区，不舍截止
    sd_zh, sd_en = short_deadline(deal, today)
    meta_zh = sd_zh + (f" · {region_code(rtag_zh)}" if rtag_zh else "")
    meta_en = sd_en + (f" · {region_code(rtag_zh or rtag_en)}" if (rtag_zh or rtag_en) else "")
    v_zh, v_en = value_pair(deal, en)
    tag_zh, tag_en = CAT_TAG.get(deal.get("category") or "", ("", ""))
    cat_label = bi(e(tag_zh), e(tag_en)) if tag_zh else ""
    # 分类小标两份：桌面沿用 .jump-cat（原样式、原位置，多挂一个 .jump-cat-d 只为手机端能藏掉它）；
    # 手机那份 .jump-tag 贴在卡片左上角外侧（= 缩略图那块位置，见 style.css 的 .jump-tag），
    # 不再是原来的卡片右下角。缩略图统一包一层 .jump-thumb，手机上换成无边框的大 logo。
    # app.js 按 .jump-cat 量宽度给标题预留，手机上它 display:none、量出来是 0，预留自动失效，
    # 所以截断逻辑不用改；另把未删括号的完整标题写进 .jump-title 的 data-full-title，
    # app.js 拿它拼 aria-label（读屏不再丢括号里的信息）。
    cat_tag_html = f'<span class="jump-cat jump-cat-d">{cat_label}</span>' if tag_zh else ""
    tag_html = f'<span class="jump-tag">{cat_label}</span>' if cat_label else ""
    thumb_html = f'<span class="jump-thumb">{fav_html(deal, 22, en)}{tag_html}</span>'

    return f"""<a class="jump" href="#deal-{deal_id}" data-jump="deal-{deal_id}"
    data-cat="{e(deal.get('category'))}" data-cost="{e(COST_SLUG.get(cost, 'invite'))}"
    data-verified="{1 if deal.get('verified') else 0}" data-end="{e(deal.get('end', ''))}"
    data-added="{e(added_day(deal, today))}" data-added-at="{e(deal.get('added_at') or added_day(deal, today))}"
    data-val-exp="{value_expected(deal):g}" data-key="{deal_id}">
      {rank_html}
      {thumb_html}
      <span class="jump-main">
        <span class="jump-title" data-full-title="{e(bi(title_zh, title_en))}">{bi(e(card_title(title_zh)), e(card_title(title_en)))}</span>
        <span class="jump-sub">{cat_tag_html}<span class="jump-meta">{bi(e(meta_zh), e(meta_en))}</span></span>
      </span>
      {icon('external', 'jump-arrow')}
    </a>"""


# ── 首页分区广告卡（2026-12-08，Pages CMS「首页广告卡」→ content/settings/home-ads.yml）──────────────
# 六个分类分区各一组；每张填标题、说明、链接、可选图标、位置（第几张，默认 3）。卡上标「广告 / Ad」，
# 链接 rel="sponsored noopener"，不展开（无手风琴）、不进搜索、不计条数；筛选 / 换排序后按可见第 N 张插（不够放末尾），只有搜索关键词时 app.js 收起。可填 banner 广告图，填了整张卡只显示图。
# 英文页只在填了英文标题时出；关掉 enabled 或标题 / 链接留空 = 不显示。
HOME_AD_CATS = ("ai", "bank", "cloud", "esim", "software")
# 首页分区第一页的条数：手机 5 条（app.js PAGE_SIZE）、桌面 8 条（PAGE_SIZE_LG）。
# 广告 position 超过 5 就会掉到看不见的翻页页里，构建时报警（2026-12-09）。
HOME_AD_PAGE_MAX = 5

# Google AdSense 广告位（2026-12-08 站长批准）：任一 CMS 广告条目（首页 / 分类页 / 详情页 / 指南合集 / 文章页）
# 选「类型 = Google 广告」（type: google）就不渲染自制卡，改成同一格子里一个卡片大小的 AdSense 单元：
# 标题 / 链接 / 图都不用填，ad_slot 不填用默认广告位；中英页都出。
# 容器 .ga-slot 高度固定（手机 108px / 桌面 258px，= 素材 + 边框 + 上下 3px 内边距），广告落地不挤页面（无 CLS）；
# 「广告 / Advertisement」是挂在框外顶边的小舌头（.ga-tag 是 .ga-box 的兄弟节点、absolute 定到 bottom:100%），
# 不进广告框，所以不可能遮挡素材。AdSense 报未填充（ins[data-ad-status="unfilled"]）时整格由 CSS :has 收起。
# loader 由 adsense_head() 在每个内容页 <head> 注入，这里不再加载；带 noga 调试标记（window.__dhNoGA）时
# 整格直接移除、不 push。push 等格子真正可见（有宽度）时才做：首页非当前分区 / 筛选模板里的格子宽度为 0，
# 提前 push 会让 AdSense 报 availableWidth=0。
GA_CLIENT = "ca-pub-6092071115962598"
GA_DEFAULT_SLOT = "4414926028"
# 2026-12-09 Hark 诊断：原来的写法是「这一格可见就 adsbygoogle.push({})」，而 push({}) 不带目标时
# AdSense 会去处理文档里第一个还没处理过的 ins —— 可见顺序和 DOM 顺序一旦不一致（重排、先滚到底
# 再往回看、分区按需排版），就会「这一格动了、那一格被填」，②③ 两格就是这么空的。
# 改成 injectAd：可见时才把 ins 建出来、紧接着 push 一次（ins 是刚建的那一个，永远对号）。
# 全站 7 处广告都用 window.__dhGa 这一个函数；模板克隆出来的格子（指南合集筛选视图）插入后再调一次。
# 2026-12-13 站长点单「1234」：同一页只注入一次 _GA_PUSH_JS（首页曾发 4 遍，白背约 21KB）。
# 第一处保持完整定义，同页后面的广告格只留这一行自调用（与原来每格一份的尾巴逐字相同）。
# 门控不变：__dhGa 本体第一步就是 if(window.__dhNoGA){摘掉本格;return;}
# （window.__dhNoGA 由 <head> 的 _NOGA_INLINE 先写好，早于任何 body 脚本），
# 所以 ?noga=1 时每一格照样被摘掉，不会向 AdSense / GA 发任何请求。
_GA_PUSH_CALL_JS = (
    "(function(){var s=document.currentScript&&document.currentScript.closest(\".ga-slot\");"
    "if(s&&window.__dhGa)window.__dhGa(s);})();"
)
_GA_PUSH_JS = (
    "window.__dhGa=window.__dhGa||function(s){if(!s)return;"
    "if(window.__dhNoGA){s.parentNode&&s.parentNode.removeChild(s);return;}"
    "/* 2026-12-20 域名闸门：非生产域名（127.0.0.1 / localhost / *.pages.dev / *.local / 任何 preview）整格摘掉，不 push */"
    "if(!window.__dhAdHost||!window.__dhAdHost()){s.parentNode&&s.parentNode.removeChild(s);return;}"
    "/* ?addebug=1（2026-12-09）：关键事件与报错打 console，前缀 [addebug]；开关关着时是空函数 */"
    "var g=window.__dhAdDebug?function(){try{console.log.apply(console,[\"[addebug]\"].concat([].slice.call(arguments)));}catch(e){}}:function(){};"
    "var b=s.querySelector(\".ga-box\")||s,o=0;"
    "/* 2026-12-09 ?gah 尺寸实验：只作用在当前页第一个 .ga-slot（详情页/指南正文页只有一格）。"
    "   Hark 上线前评审：首页的格子进 [data-track] 重建范围且 .track 有 overflow-x:clip，auto 档全屏宽展开"
    "   会被裁掉左右各约 8/34px（裁素材＝政策风险），所以实验把首页排除，只在详情页 / 指南页 / 分类页跑。 */"
    "var exp=(window.__dhGah&&(!window.matchMedia||window.matchMedia(\"(max-width: 768px)\").matches)"
    "&&!s.closest(\"[data-track]\")&&document.querySelector(\".ga-slot\")===s)?window.__dhGah:null;"
    "if(exp){s.setAttribute(\"data-gah\",exp);"
    "if(exp===\"auto\"){s.style.setProperty(\"height\",\"auto\",\"important\");"
    "s.style.setProperty(\"overflow\",\"visible\",\"important\");"
    "if(b!==s){b.style.setProperty(\"height\",\"auto\",\"important\");"
    "b.style.setProperty(\"min-height\",\"100px\",\"important\");"
    "b.style.setProperty(\"overflow\",\"visible\",\"important\");}}"
    "else{var gh=parseInt(exp,10)||108;s.style.setProperty(\"height\",gh+\"px\",\"important\");"
    "if(b!==s)b.style.setProperty(\"height\",gh+\"px\",\"important\");}"
    "g(\"gah=\"+exp+\" 已应用（格子 \"+s.offsetWidth+\"x\"+s.offsetHeight+\"）\");}"
    "var f=function(){if(o||!s.isConnected)return;o=1;"
    "if(b.querySelector(\"ins.adsbygoogle\"))return;"
    "var sl=b.getAttribute(\"data-ga-slot\")||\"-\";"
    "var i=document.createElement(\"ins\");i.className=\"adsbygoogle\";i.style.display=\"block\";"
    "if(b.getAttribute(\"data-ga-client\"))i.setAttribute(\"data-ad-client\",b.getAttribute(\"data-ga-client\"));"
    "if(b.getAttribute(\"data-ga-slot\"))i.setAttribute(\"data-ad-slot\",b.getAttribute(\"data-ga-slot\"));"
    "/* gah=auto：真正响应式请求（auto + 全宽），让 Google 自己挑尺寸；108/288 不给 format，按格子像素尺寸要。 */"
    "if(exp===\"auto\"){i.setAttribute(\"data-ad-format\",\"auto\");"
    "i.setAttribute(\"data-full-width-responsive\",\"true\");}"
    "try{b.appendChild(i);}catch(e){g(\"injectAd 失败：ins 挂不上\",e&&e.message||e);return;}"
    "g(\"injectAd：建 ins slot=\"+sl);"
    "var t=0,cap=0,w8=0,n=0;"
    "var dead=function(why){if(!i.isConnected||i.getAttribute(\"data-ad-status\")||s.classList.contains(\"is-ga-dead\"))return;"
    "if(window.__dhAdDebug){g(\"不收起（addebug 常显）：\"+why);return;}"
    "s.classList.add(\"is-ga-dead\");g(\"收起 is-ga-dead：\"+why);};"
    "/* 2026-12-15 批「修」②：filled 但素材比格子矮（例：320×100 落进手机正文 288 格、桌面 258 格），"
    "   ins 被 flex 拉满到格子高，素材下面留一块深色空地。这里收掉的是「空出来的那一块」，不是广告："
    "   收紧后格子高 = 素材高 + 上下内边距 + 上下边框 + 2px 余量，素材原样全露、一像素不裁。"
    "   filled 是有收益的，藏起来就是丢钱，所以这一路绝不用 display:none；只收「明显矮」的（收紧后比原格子矮 40px 以上），"
    "   250 进 258 这种正常矩形一分不动。素材后来变高（AdSense 重排 / 断点变化）就撤掉行内高度交回 CSS，"
    "   任何情况下都不裁素材。 */"
    "var unhug=function(why){if(!s.getAttribute(\"data-ga-hug\"))return;"
    "s.removeAttribute(\"data-ga-hug\");b.style.removeProperty(\"height\");"
    "g(\"撤掉矮素材收边距：\"+why);};"
    "var hug=function(h){if(s.getAttribute(\"data-ga-hug\"))return;"
    "/* 只对正文格（详情页 / 指南文章页）：首页 / 分类页的 .card.ga-slot 是网格里的一张卡，"
    "收短会跟同排的卡不齐。 */"
    "if(s.classList.contains(\"card\"))return;"
    "var pad=b.clientHeight-i.clientHeight,bor=b.offsetHeight-b.clientHeight;"
    "if(b.clientHeight-h-pad<60)return;"
    "var H=Math.ceil(h)+pad+bor+2;"
    "if(H>s.offsetHeight-40)return;"
    "/* 正文格的 .ga-slot 本来就是 height:auto，高度由 .ga-box 撑，只改 .ga-box 就够（2026-12-15 Hark 复核）。 */"
    "b.style.setProperty(\"height\",H+\"px\",\"important\");"
    "s.setAttribute(\"data-ga-hug\",String(H));"
    "g(\"矮素材：素材 \"+Math.round(h)+\"px / 格子 \"+Math.round(s.offsetHeight)+\"px → 收边距到 \"+H+\"px（广告照常展示）\");"
    "/* 素材变高就撤掉行内高度交回 CSS，保证任何情况下不裁素材。观察 iframe 本身（收边距后 ins 高度是"
    "flex 定的、不会跟着 iframe 变，只盯 ins 会漏掉），窗口 resize 再兜一次（断点变化会换素材尺寸）。 */"
    "var guard=function(){try{var f=i.querySelector(\"iframe\");if(!f)return;"
    "if(f.getBoundingClientRect().height>i.clientHeight+1)unhug(\"素材变高\");}catch(e){}};"
    "if(window.ResizeObserver){try{var ro=new ResizeObserver(guard);ro.observe(i);"
    "var gf=i.querySelector(\"iframe\");if(gf)ro.observe(gf);}catch(e){}}"
    "if(window.addEventListener)window.addEventListener(\"resize\",function(){setTimeout(guard,300);});"
    "};"
    "/* 2026-12-15 批「修」①：拿不到 data-ad-status 的等待 12 秒 → 5 秒，60 秒硬顶 → 15 秒。"
    "   依据：loader 已经 onload（请求发得出去）之后 5 秒一个字节都没回来，绝大多数是被拦截插件 / consent 拒绝 /"
    "   无库存挡住，不是慢；那 12 秒里访客看到的就是一块深色空盒（站点最常被投诉的「最长约一分钟空盒」那段）。"
    "   代价写清楚：真在 5–8 秒才回来的慢填充会被提前收起，收起后 ins 尺寸为 0、AdSense 基本不会再填 = 丢一次展示；"
    "   这一刀按「空盒观感 > 少数慢填充」取舍。迟到的 filled 仍由下面的 MutationObserver 撤掉 is-ga-dead，"
    "   所以「收早了」最坏是多一次闪动，不会把已经填进来的广告藏住。 */"
    "/* 2026-12-09 Hark 评审建议②保留：到点时 loader 还没 onload（既未 onload 也未 onerror）就先不收，"
    "   onload 之后重新给 4 秒；这样慢加载的 loader 处理队列时格子还看得见，不会「收起了就永不再填充」。"
    "   15 秒硬顶只兜「loader 挂死不回调」的极端情况（原来是 60 秒）。 */"
    "var go=function(why){if(!i.isConnected||i.getAttribute(\"data-ad-status\")||s.classList.contains(\"is-ga-dead\"))return;"
    "if(window.__dhGaFailed){dead(\"loader onerror\");return;}"
    "/* 素材迹象：ins 里已经有够高的 iframe 就当在渲染（状态属性可能还差一拍），第一次宽限 4 秒；"
    "   之后 iframe 一直在就不再收——宁可留一块，也不把正在渲染的广告藏掉。"
    "   0 高的界面框（跟踪用）不算迹象，直接往下判。 */"
    "var ff=i.querySelectorAll(\"iframe\"),fh=0;"
    "for(var k=0;k<ff.length;k++){var kh=ff[k].getBoundingClientRect().height;if(kh>fh)fh=kh;}"
    "if(fh>=40){if(!n){n=1;t=setTimeout(function(){go(\"素材已出现但无状态 \"+why);},4000);}return;}"
    "if(!window.__dhGaLoaded){if(w8)return;w8=1;"
    "var re=function(){if(!w8)return;w8=0;clearTimeout(t);clearTimeout(cap);"
    "t=setTimeout(function(){go(\"onload 后 4s 无 data-ad-status\");},4000);};"
    "if(document.addEventListener){document.addEventListener(\"dh:ga-loaded\",re);"
    "document.addEventListener(\"dh:ga-failed\",function(){if(!w8)return;w8=0;clearTimeout(t);clearTimeout(cap);dead(\"loader onerror\");});}"
    "return;}"
    "var sn=Date.now()-(window.__dhGaLoadedAt||0);"
    "if(sn<4000){clearTimeout(t);t=setTimeout(function(){go(\"onload 后 4s 无 data-ad-status\");},4000-sn);return;}"
    "dead(why);};"
    "t=setTimeout(function(){go(\"5s 无 data-ad-status\");},5000);"
    "cap=setTimeout(function(){if(window.__dhGaLoaded)return;dead(\"15s loader 未完成\");},15000);"
    "if(window.__dhGaFailed){clearTimeout(t);dead(\"loader onerror\");}"
    "else if(document.addEventListener){document.addEventListener(\"dh:ga-failed\",function(){clearTimeout(t);dead(\"loader onerror\");});}"
    "try{(window.adsbygoogle=window.adsbygoogle||[]).push({element:i});g(\"push slot=\"+sl);}"
    "catch(e){g(\"push 报错\",e&&e.message||e);}"
    "/* filled / unfilled 由 AdSense 写在 ins 的 data-ad-status 上，只能监听属性变化；"
    "   迟到的填充撤掉 is-ga-dead，不让「有展示、不可见」发生。 */"
    "if(window.MutationObserver){var mo=new MutationObserver(function(){var st=i.getAttribute(\"data-ad-status\");if(!st)return;"
    "clearTimeout(t);if(st===\"filled\")s.classList.remove(\"is-ga-dead\");"
    "/* unfilled 直接给格子打 .is-ga-dead：不单靠 CSS :has(ins[data-ad-status=unfilled])——"
    "   auto/fwr 这个大尺寸请求下，AdSense 报 unfilled 之后可能把 ins 换掉/抽走，:has 就不再命中，"
    "   格子会重新露出来（真机 22:52 实测：390×390 大空盒加舌头不收）。打类不依赖 ins 还在不在。 */"
    "/* 2026-12-10 夜审 P1：AdSense 还会报 unfill-optimized（未填充、被折叠优化），"
    "   与 unfilled 同义，两种都要收（线上实测 ins 高 100、格子 108 不收）。 */"
    "var uf=st.indexOf(\"unfill\")===0;"
    "if(uf){s.classList.add(\"is-ga-dead\");g(st+\" → is-ga-dead（整格收起）\");}"
    "var r=i.getBoundingClientRect();g(st+\" \"+Math.round(r.width)+\"x\"+Math.round(r.height));"
    "/* 2026-12-09 真机反馈：有格子报 filled 但里面什么都没有（只剩「Advertisements」舌头 + 一块空地）。"
    "   filled 之后 3 秒看素材：没有 iframe 或 iframe 高 < 40，就当空填充把整格收起（舌头跟着格子一起走）；"
    "   素材够 40 但明显矮于格子 → hug（收边距、不藏广告，2026-12-15 修②）。8 秒再量一次兜「素材晚一拍才定尺寸」。 */"
    "if(st===\"filled\"){var chk=function(){try{if(!i.isConnected||!s.getClientRects().length)return;/* 被隐藏（搜索/筛选/模板）时 rect 为 0，不判空填充 */"
    "var fr=i.querySelector(\"iframe\"),hh=fr?fr.getBoundingClientRect().height:0;"
    "if(!fr||hh<40){s.classList.add(\"is-ga-dead\");g(\"空填充：filled 但素材高 \"+(fr?Math.round(hh)+\"px\":\"无 iframe\")+\"，整格收起\");return;}"
    "hug(hh);}catch(e){}};"
    "setTimeout(chk,3000);setTimeout(chk,8000);}"
    "if(st===\"filled\")mo.disconnect();});"
    "mo.observe(i,{attributes:true,attributeFilter:[\"data-ad-status\"]});}"
    "};"
    "if(!(\"IntersectionObserver\"in window)){f();return;}"
    "var w=new IntersectionObserver(function(es){es.forEach(function(x){"
    "if(!x.isIntersecting||x.boundingClientRect.width<=0)return;"
    "/* 首页广告格在排进 .page 之前不 push（首排会搬一次，搬完由 buildTrack 再调） */"
    "if(s.closest(\"[data-track]\")&&!s.closest(\".page\"))return;"
    "w.disconnect();f();});},{rootMargin:\"200px\"});"
    "w.observe(s);};"
    + _GA_PUSH_CALL_JS
)
# 整块在生成物里的原样写法（ga_unit 拼的就是这一串），去重就按它认。
_GA_PUSH_BLOCK = f"<script>{_GA_PUSH_JS}</script>"


def dedupe_ga_push(page: str) -> str:
    """同一页的 _GA_PUSH_JS 只留一处完整定义，其余广告格换成只自调用的一行（2026-12-13）。

    优先留 <template> 之外的第一处：<template> 里的 <script> 在克隆插入 DOM 前不执行，
    拿它当唯一一份定义，前面可见的格子就会找不到 window.__dhGa。
    只带一个广告格的页面（详情页 / 指南文章页 / 合规页）进这里时原样返回，逐字节不变。
    """
    hits = [m.start() for m in re.finditer(re.escape(_GA_PUSH_BLOCK), page)]
    if not hits:
        return page
    keep = next(
        (i for i in hits if page.rfind("<template", 0, i) <= page.rfind("</template>", 0, i)),
        hits[0],
    )
    parts: list[str] = []
    prev = 0
    for i in hits:
        parts.append(page[prev:i])
        parts.append(_GA_PUSH_BLOCK if i == keep else f"<script>{_GA_PUSH_CALL_JS}</script>")
        prev = i + len(_GA_PUSH_BLOCK)
    parts.append(page[prev:])
    return "".join(parts)


def _ga_slot_of(ad: dict, where: str, i: int) -> str | None:
    """type: google 的条目返回广告位 ID（不填 / 不合法 → 默认），其余返回 None。"""
    if str(ad.get("type") or "card").strip().lower() != "google":
        return None
    slot = str(ad.get("ad_slot") or "").strip()
    if not slot:
        return GA_DEFAULT_SLOT
    if not re.fullmatch(r"\d{6,20}", slot):
        print(f"::warning::{where} 第 {i} 张 Google 广告位 ID 不是纯数字（{slot}），改用默认 {GA_DEFAULT_SLOT}", file=sys.stderr)
        return GA_DEFAULT_SLOT
    return slot


def _ga_pos(ad: dict) -> int:
    try:
        return max(1, int(ad.get("position") or 3))
    except (TypeError, ValueError):
        return 3


def ga_unit(ad: dict, is_en: bool) -> str:
    """Google 广告格的内部（不写 data-ad-format=auto：让 AdSense 按格子固定尺寸出图，避免选更高的尺寸被裁掉）。
    2026-12-09 起 ins 不再写进静态 HTML（injectAd）：格子只带 client / slot 两个 data 属性，可见时才由
    window.__dhGa 建 ins 并 push，避免「push 不带目标 → 填错格子」。外层 class 需带 ga-slot。"""
    # AdSense 展示位置政策：广告只能用「Advertisements」或「Sponsored Links」标注（中文「广告」对应前者）。
    # 2026-12-09 Hark 按政策原文挑刺：单数「Advertisement」也不在原文允许的两种写法里，改回复数 Advertisements。
    if not ADSENSE_ENABLED:  # 2026-12-20 关闭时不出广告格、push 脚本与「广告」标注
        return ""
    label = "Advertisements" if is_en else "广告"
    # 舌头放在 .ga-box 外面（兄弟节点）：.ga-box 有 overflow: hidden，放在里面会被裁掉。
    # 位置由 CSS 定到框外顶边，JS 只认 .ga-box，不受影响。
    return (
        f'<span class="ga-tag">{label}</span>'
        f'<div class="ga-box" data-ga-client="{GA_CLIENT}" data-ga-slot="{e(ad["google"])}"></div>'
        f'<script>{_GA_PUSH_JS}</script>'
    )


def _load_home_ads() -> dict[str, list[dict]]:
    # 2026-12-20 站长「先注释广告相关代码」：广告位代码原样保留在下面，只是不再加载/渲染。
    # 恢复广告：把 ADSENSE_ENABLED 改回 True 即可，模板与样式一行都不用动。
    if not ADSENSE_ENABLED:
        return {c: [] for c in HOME_AD_CATS}
    path = ROOT / "content" / "settings" / "home-ads.yml"
    out: dict[str, list[dict]] = {c: [] for c in HOME_AD_CATS}
    if not path.exists():
        return out
    try:
        import yaml  # type: ignore
        raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except Exception as exc:
        print(f"::warning file=content/settings/home-ads.yml::首页广告卡设置读不了（{exc}），本次不放广告", file=sys.stderr)
        return out
    if not isinstance(raw, dict):
        return out
    for cat in HOME_AD_CATS:
        lst = raw.get(cat) or []
        if not isinstance(lst, list):
            lst = [lst]
        for i, ad in enumerate(lst, 1):
            if not isinstance(ad, dict) or ad.get("enabled") is False:
                continue
            slot = _ga_slot_of(ad, f"首页广告 {cat}", i)
            if slot:
                pos = _ga_pos(ad)
                # 2026-12-09 Hark 诊断：首页广告格进的是分区第一页（手机 5 条 / 桌面 8 条）。
                # position 超过 5 就会落到非当前页（opacity:0 仍占位），广告会在看不见的地方请求。
                # 2026-12-12 审计 P1：原来这里 raise SystemExit(1)，而 _load_home_ads() 在 import 期
                # 就跑——CMS 数字框手输超 max、或手改 yml 写成 6，整次重建（含定时班）直接中止。
                # 改成告警 + 钳到第一页末位：广告仍然看得见（同位置多条会按配置顺序接在后面），
                # 构建不再因为一个数字停站。
                if pos > HOME_AD_PAGE_MAX:
                    print(f"::warning file=content/settings/home-ads.yml::首页广告 {cat} 的 position={pos} "
                          f"超过第一页条数 {HOME_AD_PAGE_MAX}（那样广告格会落在翻页后看不见的页里，也不会 push），"
                          f"已按 {HOME_AD_PAGE_MAX} 处理。要把广告放到别的位置，把这一条的 position 改到 "
                          f"1–{HOME_AD_PAGE_MAX} 即可。", file=sys.stderr)
                    pos = HOME_AD_PAGE_MAX
                out[cat].append({"pos": pos, "google": slot})
                continue
            url = str(ad.get("url") or "").strip()
            title = str(ad.get("title") or "").strip()
            if not url or not title:
                continue
            if not re.match(r"^https?://", url):
                print(f"::warning file=content/settings/home-ads.yml::{cat} 第 {i} 张广告链接不是 http(s)，已跳过", file=sys.stderr)
                continue
            try:
                pos = int(ad.get("position") or 3)
            except (TypeError, ValueError):
                pos = 3
            out[cat].append({
                "pos": max(1, pos), "url": url,
                "title": (title, str(ad.get("title_en") or "").strip()),
                "desc": (str(ad.get("desc") or "").strip(), str(ad.get("desc_en") or "").strip()),
                "image": str(ad.get("image") or "").strip(),
                "banner": str(ad.get("banner") or "").strip(),
            })
        out[cat].sort(key=lambda a: a["pos"])
    return out


HOME_ADS = _load_home_ads()


def _ad_src(path: str) -> str:
    if path and not re.match(r"^(https?://|/)", path):
        return "/" + path.lstrip("/")
    return path


def _ad_img_dims(src: str) -> tuple[int, int] | None:
    """广告图的像素尺寸（写进 <img width/height>，懒加载落地时不再把卡片挤跳：CLS，2026-12-08 #3）。

    只读站内文件；远程图 / 读不到尺寸时返回 None，宁可不写属性，也不写一个假的尺寸。
    """
    if not src or not src.startswith("/"):
        return None
    path = (ROOT / src.lstrip("/")).resolve()
    try:
        path.relative_to(ROOT.resolve())
    except ValueError:
        return None
    if not path.is_file():
        return None
    try:
        from PIL import Image  # type: ignore

        with Image.open(path) as im:
            w, h = im.size
        return (int(w), int(h)) if w > 0 and h > 0 else None
    except Exception:  # noqa: BLE001 - 读不到就不写宽高，不停站
        return None


def ad_banner_link(ad: dict, is_en: bool, extra_cls: str = "") -> str:
    """图片广告（2026-12-08 用户：广告卡直接放广告图）：整张图就是外链，左上角标「广告 / Ad」。
    标题只作 alt / aria-label，不另外显示文字。"""
    title = ad["title"][1] if is_en else ad["title"][0]
    label = "Ad" if is_en else "广告"
    cls = ("sp-ban " + extra_cls).strip()
    src = _ad_src(ad["banner"])
    dims = _ad_img_dims(src)
    size = f' width="{dims[0]}" height="{dims[1]}"' if dims else ""
    return (
        f'<a class="{cls}" href="{e(ad["url"])}" target="_blank" rel="sponsored noopener" '
        f'aria-label="{e(label)}{': ' if is_en else '：'}{e(title)}"><img src="{e(src)}" alt="{e(title)}"{size} '
        f'loading="lazy" decoding="async"><span class="sp-tag">{label}</span></a>'
    )


def home_ad_card(ad: dict) -> str:
    if not ADSENSE_ENABLED:  # 2026-12-20 关闭时不出广告卡（含「广告」标注与空位）
        return ""
    is_en = CUR_LANG == "en"
    if ad.get("google"):
        return f'<article class="card is-sp ga-slot" data-sp-pos="{ad["pos"]}">{ga_unit(ad, is_en)}</article>'
    title = ad["title"][1] if is_en else ad["title"][0]
    if not title:
        return ""
    if ad.get("banner"):
        return (f'<article class="card is-sp is-ban" data-sp-pos="{ad["pos"]}">'
                f'{ad_banner_link(ad, is_en, "go")}</article>')
    desc = ad["desc"][1] if is_en else ad["desc"][0]
    label = "Ad" if is_en else "广告"
    img = ad["image"]
    if img and not re.match(r"^(https?://|/)", img):
        img = "/" + img.lstrip("/")
    letter = e(title[:1].upper())
    ico = (f'<img class="fav" src="{e(img)}" width="24" height="24" alt="" loading="lazy" decoding="async">'
           if img else f'<span class="fav-fallback" aria-hidden="true">{letter}</span>')
    go = "Visit" if is_en else "查看"
    row2 = f'<p class="row2">{e(desc)}</p>' if desc else ""
    return (
        f'<article class="card is-sp" data-sp-pos="{ad["pos"]}">\n'
        f'<div class="card-head">\n<div class="ico-col">{ico}</div>\n<div class="card-body">\n<div class="row1">\n'
        f'<h3><span class="rtag">{label}</span>{e(title)}</h3>\n'
        f'<div class="vcol"><a class="go" href="{e(ad["url"])}" target="_blank" rel="sponsored noopener" '
        f'aria-label="{e(label)}{': ' if is_en else '：'}{e(title)}"><span class="go-full">{go}</span><span class="go-short">{go}</span>'
        f'<svg class="i" aria-hidden="true"><use href="#i-external"/></svg></a></div>\n</div>\n{row2}\n</div>\n</div>\n</article>'
    )


def insert_home_ads(cards: list[str], cat_slug: str) -> list[str]:
    out = list(cards)
    prev_pos, prev_idx = None, -1
    for ad in HOME_ADS.get(cat_slug, []):
        html = home_ad_card(ad)
        if html:
            # 同一位置多条：接在上一条后面，保持配置顺序
            idx = prev_idx + 1 if ad["pos"] == prev_pos else min(ad["pos"] - 1, len(out))
            out.insert(idx, html)
            prev_pos, prev_idx = ad["pos"], idx
    return out


def module_html(
    anchor: str,
    icon_key: str,
    title: tuple[str, str],
    desc: tuple[str, str],
    deals: list[dict],
    en_map: dict,
    today,
    ranked: bool = False,
    jump: bool = False,
    strip: bool = False,
    hidden: bool = False,
    cat_slug: str | None = None,
    total: int | None = None,
    per: int | None = None,
    per_lg: int | None = None,
) -> str:
    """一个分区。cat_slug 给出时，底部渲染「查看全部 N 条 · 分类名 →」指向分类目录页。

    N 是该分类在效条目的实数（total），与本页内联的条数（deals）不是一回事：
    首页只内联前 HOME_CAT_CARDS 条，剩下的都在分类页上。
    归档区（anchor="archive"）的 total 是全部已结束条目数，底部渲染「查看全部 N 条归档 →」
    指向 /archive/；归档页本身用分类页同款 cat-list 排版，不再调用这里。
    """
    if jump:
        cards = [
            jump_card(deal, en_map.get(deal["id"], {}), today, rank=i if ranked else None)
            for i, deal in enumerate(deals, start=1)
        ]
    else:
        cards = [card(deal, en_map.get(deal["id"], {}), today) for deal in deals]
        if cat_slug:
            cards = insert_home_ads(cards, cat_slug)
    count = len(deals)
    # 分类内左右横滑翻页：手机一页 5 张（一屏装得下）、桌面双列一页 8 张；热榜跳转卡不翻页
    # per / per_lg 可单独指定：首页归档区手机一页 3 张（3·3·2）；桌面（≥769）一页 4 张＝与分类区同款双列 2×2，
    # 8 张分 2 页，翻页条 +「查看全部 M 条 →」与分类区同一行同一套（2026-12-04 Jun，撤回 4×2 一次铺完）
    per_page = per or (6 if jump else 5)
    per_page_lg = per_lg or (6 if jump else 8)
    pages = max(1, -(-count // per_page))
    # 说明文字统一留在标题行里（热榜条没有标题行，跟着一起隐藏），
    # 手机端「即将截止」的口径改由 tab 上的 ⓘ 吐司说明，不再占一行高度。
    desc_html = f'<p class="module-desc">{bi(*desc)}</p>'
    # 分类模块底部的「查看全部 N 条 · 分类名 →」。锚文本带分类名（头部关键词），
    # 英文页用 CAT_EN 里的新分类名，零中文。
    tail = ""
    if cat_slug:
        cat_name = (CAT_EN.get(cat_slug, (CAT_META[cat_slug]["label"], ""))[0]
                    if CUR_LANG == "en" else CAT_META[cat_slug]["label"])
        n = len(deals) if total is None else total
        more = max(0, n - len(deals))
        if more:
            # 板块全库条数超过首页内联上限（HOME_CAT_CARDS）：只给去分类页的「查看全部 N 条 →」
            # （2026-12-04 Jun：去掉「还有 N 条没展开」，一行一句、不催促）。
            tail = (
                f'<a class="see-all has-more" href="/{e(cat_path(cat_slug, CUR_LANG))}" '
                f'{al(*upair("see_all_aria", name=cat_name))}>'
                f'<span class="sa-go">{ui("see_all_n", n=n)}</span></a>'
            )
        else:
            # 全部已内联（如 Crypto 15 条）也用同一句「查看全部 N 条 →」（2026-12-04 Jun：文字统一）。
            tail = (
                f'<a class="see-all" href="/{e(cat_path(cat_slug, CUR_LANG))}" '
                f'{al(*upair("see_all_aria", name=cat_name))}>'
                f'<span class="sa-go">{ui("see_all_n", n=n)}</span></a>'
            )
    elif anchor == "archive" and total is not None:
        # 归档区已有独立列表页 /archive/：和分类区一致，只给「查看全部 M 条 →」；
        # 全部都已内联时给「查看全部 N 条归档 →」。
        ap = "/" + archive_path(CUR_LANG)
        see_aria = al(*upair("archive_see_all_aria", n=total))
        if total > len(deals):
            tail = (
                f'<a class="see-all has-more" href="{e(ap)}" {see_aria}>'
                f'<span class="sa-go">{ui("see_all_n", n=total)}</span></a>'
            )
        else:
            tail = f'<a class="see-all" href="{e(ap)}" {see_aria}>{ui("archive_see_all", n=total)}</a>'
    # 2026-12-05 审计 M6：分区徽标显示全库总数，与底部「查看全部 N 条」同一个数（不是首页内联了几张）；
    # 搜索 / 筛选时 app.js 改成命中数，回到默认状态再恢复 data-total。
    badge_n = total if total is not None and (cat_slug or anchor == "archive") else count
    head_html = f"""
    <header class="module-head">
      <span class="module-badge" aria-hidden="true">{icon(icon_key)}</span>
      <h2><span class="mh-t">{bi(*title)}</span> <span class="count" data-count data-total="{badge_n}">{badge_n}</span></h2>
      {desc_html}
    </header>"""
    # 首帧就按「翻页条 + 查看全部同行」摆好：有 tail 且会出翻页条时先带 has-pager，
    # 避免 app.js 接管前两颗元素挤在中间再跳开（CLS）。
    peek_cls = "module-peek has-pager" if (tail and pages > 1) else "module-peek"
    # 热榜的四块板子是 tab 的面板：role=tabpanel + aria-labelledby 指回对应 tab（
    # 2026-12-08 #12：以前只有 role=tab/aria-controls，面板那头没有任何语义，读屏报不出「哪个 tab 的内容」）
    panel_attrs = (
        f' role="tabpanel" aria-labelledby="hot-tab-{anchor}"' if strip else ""
    )
    return f"""
  <section class="module{(' hot-strip' if strip else '')}" id="{anchor}" data-mod="{anchor}" data-per="{per_page}" data-per-lg="{per_page_lg}"{' data-kind="jump"' if jump else ''}{' hidden' if hidden else ''}{panel_attrs}>
    {head_html}
    <div class="track" data-track>
      {''.join(cards)}
    </div>
    <div class="{peek_cls}">
      <div class="pager-bar" data-bar>
        <button class="pg" type="button" data-prev {al('上一页', 'Previous page')}><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M15 4.5 7.5 12 15 19.5"/></svg></button>
        <span class="pager-label" data-label><b class="pager-cur" data-cur>1</b><span class="pager-total" data-tot> / {pages}</span></span>
        <button class="pg" type="button" data-next {al('下一页', 'Next page')}><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M9 4.5 16.5 12 9 19.5"/></svg></button>
      </div>
      {tail}
    </div>
    <p class="module-empty" style="display:none">{ui("mod_empty")}</p>
    <button class="more" type="button" data-more hidden></button>
  </section>"""


# ── 首页卡片「详情」按需加载（2026-12-05 审计 M4）────────────────────────────────────────
# 首页 157 张卡的详情 <template> 占 HTML 的 58%（约 51 万字符），首屏只显示每区 5–8 张。
# 构建时把每张卡的 template 内容按分类切成 /data/details/<lang>-<cat>.json（{id: 详情 HTML}），
# 首页只在 <body data-details> 上挂各分类文件的地址（带内容哈希）；app.js 第一次展开某张卡时
# 再 fetch 它所在分类那一份，插入后与原来的 DOM 完全一样（赞踩、复制、优惠内容浮层照旧）。
# 无 JS 时卡片本来就展不开，改给一条 <noscript> 链接去独立详情页。
DETAILS_DIR = ROOT / "data" / "details"
_DETAIL_TPL_RE = re.compile(
    r'<article class="[^"]*" id="deal-([^"]+)" data-cat="([^"]*)"(.*?)<div class="detail" id="detail-\1">'
    r'<div class="detail-in"><template class="d-tpl">(.*?)</template>',
    re.S,
)


def split_home_details(model: dict, lang: str) -> dict:
    """首页卡片的详情 <template> 切到 data/details/<lang>-<cat>.json（模型版：逐个 HTML 片段切），
    body 的 data-details 写进模型 body_details。"""
    chunks: dict[str, dict[str, str]] = {}
    pre = "/en/d/" if lang == "en" else "/d/"
    label = "Full details →" if lang == "en" else "查看详情页 →"

    def cut(m: re.Match) -> str:
        deal_id, cat, mid, inner = m.group(1), m.group(2), m.group(3), m.group(4)
        chunks.setdefault(cat or "misc", {})[deal_id] = inner
        return (
            f'<article class="{m.group(0).split(chr(34))[1]}" id="deal-{deal_id}" data-cat="{cat}"{mid}'
            f'<noscript><p class="ns-detail"><a href="{pre}{deal_id}/">{label}</a></p></noscript>'
            f'<div class="detail" id="detail-{deal_id}"><div class="detail-in">'
        )

    for key in _html_keys(model):
        model["m"][key] = _DETAIL_TPL_RE.sub(cut, model["m"][key])
        if "template class=\"d-tpl\"" in model["m"][key]:
            raise SystemExit("✗ 首页还有没切出去的详情 <template>（卡片结构变了，更新 _DETAIL_TPL_RE）")
    DETAILS_DIR.mkdir(parents=True, exist_ok=True)
    urls: dict[str, str] = {}
    for cat, items in sorted(chunks.items()):
        data = json.dumps(items, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        name = f"{lang}-{cat}.json"
        (DETAILS_DIR / name).write_bytes(data)
        urls[cat] = f"/data/details/{name}?v={hashlib.sha1(data).hexdigest()[:8]}"
    # 分类变少时删掉上一轮留下的旧文件
    for old in DETAILS_DIR.glob(f"{lang}-*.json"):
        if old.stem.split("-", 1)[1] not in chunks:
            old.unlink()
    model["m"]["body_details"] = _AttrStr(json.dumps(urls, separators=(",", ":")))
    return model


def compact_html(page: str) -> str:
    """去掉每行缩进和空行：生成物小一大截，源码可读性交给生成器。"""
    page = ensure_sprite(page)
    page = dedupe_ga_push(page)
    page = re.sub(r"\n[ \t]+", "\n", page)
    return re.sub(r"\n{2,}", "\n", page)



# ------------------------------------------------------- Astro 页面模型（2026-12-23 迁移）
# 首页 / 分类页 / 详情页 / 指南合集页 / 指南文章页这五类页面的版式在 src/templates/*.astro；
# 这里只算「页面模型」：模板里每个 {…} 位置的值（文字位置是已转义的 HTML 片段，属性位置是
# 解码后的属性值，标签里的整串属性拆成 {名: 值}）。模型写到 build/astro/models/，
# 全部页面写完后 render_astro_pages() 跑一次 astro build，再把产物按原路径落回站点目录，
# 之后的 check_en_pages / check_page_descriptions / check_jsonld 等校验照旧读这些文件。
ASTRO_DIR = ROOT / "build" / "astro"
ASTRO_MODELS = ASTRO_DIR / "models"
ASTRO_OUT = ASTRO_DIR / "dist"
_ASTRO_PAGES: list[dict] = []
_ENTITY_RE = re.compile(r"&(#[0-9]+|#[xX][0-9a-fA-F]+|[A-Za-z][A-Za-z0-9]*);")
_ATTR_RE = re.compile(r"""([^\s=/>"']+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'))?""")


class _AttrStr(str):
    """属性位置的值（已解码；Astro 输出时再按属性规则转义）。"""


def _av(*parts: str) -> str:
    return _AttrStr(_ENTITY_RE.sub(lambda m: html.unescape(m.group(0)), "".join(parts)))


def _attrs(raw: str) -> dict[str, str]:
    """标签里整串属性（如 al() 的 aria-label="…" lang="…"）→ 有序 {名: 值}，给 Astro {...spread}。"""
    out: dict[str, str] = {}
    for m in _ATTR_RE.finditer(raw):
        val = m.group(2) if m.group(2) is not None else (m.group(3) or "")
        out[m.group(1)] = _av(val)
    return out


def _html(*parts: str) -> str:
    return "".join(parts)


def _page_model(kind: str, m: dict) -> dict:
    return {"kind": kind, "m": m}


def _html_keys(model: dict) -> list[str]:
    return [k for k, v in model["m"].items() if isinstance(v, str) and not isinstance(v, _AttrStr)]


def finalize_model(model: dict) -> dict:
    """模型版 compact_html：补 sprite、去重广告 push、去缩进 / 空行（逐片段做，片段之间按原文顺序）。"""
    keys = _html_keys(model)
    joined = "\x00".join(model["m"][k] for k in keys)
    joined = dedupe_ga_push(ensure_sprite(joined))
    for k, v in zip(keys, joined.split("\x00")):
        v = re.sub(r"\n[ \t]+", "\n", v)
        model["m"][k] = re.sub(r"\n{2,}", "\n", v)
    return model


def emit_page(out: Path, model: dict) -> None:
    """登记一页：模型写 JSON，等 render_astro_pages() 统一交给 Astro 出 HTML。"""
    rel = out.relative_to(ROOT).as_posix()
    assert rel == "index.html" or rel.endswith("/index.html"), rel
    route = rel[: -len("index.html")].rstrip("/")
    ASTRO_MODELS.mkdir(parents=True, exist_ok=True)
    name = f"{len(_ASTRO_PAGES):05d}.json"
    (ASTRO_MODELS / name).write_text(
        json.dumps({"kind": model["kind"], "m": model["m"]}, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )
    _ASTRO_PAGES.append({"route": route, "kind": model["kind"], "file": name})
    if out.exists():
        out.unlink()  # 旧产物先删：Astro 渲染失败时不会留下上一轮的页面冒充新页


def render_astro_pages() -> int:
    """跑 astro build（src/templates/*.astro + 上面登记的模型），产物按原路径写回 ROOT。"""
    if not _ASTRO_PAGES:
        return 0
    (ASTRO_MODELS / "manifest.json").write_text(
        json.dumps(_ASTRO_PAGES, ensure_ascii=False, indent=0), encoding="utf-8"
    )
    if ASTRO_OUT.exists():
        shutil.rmtree(ASTRO_OUT)
    node_modules = ROOT / "node_modules"
    src_root = Path(os.environ.get("CLMOW_SRC_ROOT") or ROOT)
    if not node_modules.exists() and (src_root / "node_modules").exists():
        node_modules.symlink_to(src_root / "node_modules")
    astro_bin = node_modules / "astro" / "bin" / "astro.mjs"
    if not astro_bin.exists():
        raise SystemExit("✗ 找不到 node_modules/astro：先在仓库根目录跑 npm ci")
    env = dict(os.environ, CLMOW_ASTRO_MODELS=str(ASTRO_MODELS), CLMOW_ASTRO_OUT=str(ASTRO_OUT),
               ASTRO_TELEMETRY_DISABLED="1")
    proc = subprocess.run(["node", str(astro_bin), "build", "--silent"], cwd=ROOT, env=env)
    if proc.returncode != 0:
        raise SystemExit("✗ astro build 失败，本次不发布")
    for page in _ASTRO_PAGES:
        rel = (page["route"] + "/index.html") if page["route"] else "index.html"
        src = ASTRO_OUT / rel
        if not src.exists():
            raise SystemExit(f"✗ astro build 没有产出 {rel}")
        text = src.read_text(encoding="utf-8")
        text = re.sub(r"\n[ \t]+", "\n", text)
        text = re.sub(r"\n{2,}", "\n", text)
        dst = ROOT / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(text, encoding="utf-8")
    return len(_ASTRO_PAGES)


# ------------------------------------------------------- 单条独立详情页 /d/<id>/
# 每条优惠一份真实静态页（中文 /d/<id>/、英文 /en/d/<id>/），给外链、搜索结果
# 与站内「详情页」入口一个不会 404 的落脚点；已过期条目也照样生成，并在页顶
# 挂一条归档提示，这样当年发出去的链接永远能打开。
CAT_ICON = {"ai": "ai", "crypto": "crypto", "bank": "bank", "cloud": "cloud", "esim": "esim", "software": "software"}

DP_FAV_JS = (
    "<script>window.__favFallback=function(i){i.style.display='none';"
    "var f=i.nextElementSibling;if(f&&f.classList.contains('fav-fallback'))f.style.display='grid';};</script>"
)

_PD_RE = re.compile(r"^(\d{4})-(\d{2})-(\d{2})(?:[T ](\d{2}):(\d{2}))?$")


def _pd_parts(value: str) -> dict | None:
    """把 '2026-09-21' / '2026-09-21 14:00' 拆成 年 / MM/DD / 时间；解析不了返回 None。"""
    m = _PD_RE.match((value or "").strip())
    if not m:
        return None
    y, mo, d, hh, mm = m.groups()
    return {"y": y, "md": f"{mo}/{d}", "t": f"{hh}:{mm}" if hh else ""}


def period_block(deal: dict) -> str:
    """开始 → 截止的三列对称块（展开卡与详情页共用）。

    左列开始、中列「至 / to」（带细下划线）、右列截止：
      第一行年份（小号浅灰），第二行 MM/DD（主字号），
      第三行只有该侧带具体 HH:MM 时才渲染。右列没有截止日期时写「长期 / 未公布」。
    """
    zh = CUR_LANG != "en"
    tbd = "未公布" if zh else "TBD"
    ongoing = "长期" if zh else "Ongoing"
    to_txt = "至" if zh else "to"
    s, t = _pd_parts(deal.get("start") or ""), _pd_parts(deal.get("end") or "")
    ly, lm, lt = (s["y"], s["md"], s["t"]) if s else ("", tbd, "")
    # 没有截止日：开始有日期时写「长期」；开始也没有时右侧同样写「未公布」
    # （2026-12-12 Yet：「未公布 至 长期」读着不对，两头都没写就两头都写未公布）。
    # 左侧「未公布」仍在日期那一行（与 MM/DD 同排），不再浮在年份行上（2026-12-04 详情页体检 #2）。
    if t:
        ry, rm, rt = (t["y"], t["md"], t["t"])
    elif s:
        ry, rm, rt = ("", ongoing, "")
    else:
        ry, rm, rt = ("", tbd, "")
    def cell(cls: str, value: str) -> str:
        """一个格子；空值直接不渲染（否则纯文本里会多出空格）。"""
        return f'<span class="{cls}">{e(value)}</span>' if value else ""

    # DOM 顺序按自然语序排：左年 → 左日 → 左时间 → 至 → 右年 → 右日 → 右时间，
    # 纯文本抓包 / 搜索引擎 / 读屏器读到的是「2026 11/04 10:00 至 2026 12/04 18:00」。
    # 视觉位置与 DOM 顺序无关：每个格子的 grid-row / grid-column 都在 style.css 里显式定位。
    cells = [
        cell("pd-y pd-l", ly),
        cell("pd-md pd-l", lm),
        cell("pd-t pd-l", lt),
        f'<span class="pd-to">{e(to_txt)}</span>',
        cell("pd-y pd-r", ry),
        cell("pd-md pd-r", rm),
        cell("pd-t pd-r", rt),
    ]
    # 格子之间留一个空格文本节点：Grid 容器里纯空白文本不会被渲染成 grid item，视觉零变化，
    # 但纯文本抓包读到的是「2026 11/04 至 2026 12/04」而不是粘连的「202611/04至202612/04」。
    return '<span class="pd">' + " ".join(c for c in cells if c) + "</span>"


def dp_deadline(deal: dict, today) -> str:
    """详情页顶部的截止说明：「12月31日 截止 · 剩 41 天」这种一句话。"""
    end = parse_date(deal.get("end", ""))
    if not end:
        return ui("ongoing")
    day = bi(*end_day(deal, today))
    left = (end - today).days
    if left < 0:
        return ui("dp_deadline_ended", d=day)
    if left == 0:
        return ui("ends_today")
    if left == 1:
        return ui("ends_tomorrow")
    if left <= 60:
        return ui("dp_deadline_left", d=day, n=left)
    return ui("dp_deadline_only", d=day)


def dp_days_html(deal: dict, today) -> str:
    """详情页会标正下方的剩余天数：「9天 / 9d」「今天 / Today」「明天 / Tomorrow」。

    ≤30 天用 hot 强调色，其余灰色；无截止 / 长期有效 / 已结束不显示（2026-12-05 Jun）。
    """
    if deal.get("status") == "expired":
        return ""
    end = parse_date(deal.get("end", ""))
    if not end:
        return ""
    left = (end - today).days
    if left < 0:
        return ""
    if left == 0:
        txt = bi("今天", "Today")
    elif left == 1:
        txt = bi("明天", "Tomorrow")
    else:
        txt = bi(f"{left}天", f"{left}d")
    cls = "dp-days hot" if left <= 30 else "dp-days"
    tip = bi(f"剩余{left}天", f"{left} days left")
    return f'<span class="{cls}" title="{e(tip)}">{e(txt)}</span>'


def dp_period(deal: dict) -> str:
    """开始 → 截止：与展开卡同一套三列对称块。"""
    return period_block(deal)


def dp_when(deal: dict, today) -> str:
    """详情页「活动时间」一格（2026-12-04 体检 #2：活动时间与截止时间合并）。

    无起无止 →「长期有效」；只有截止 → 原截止说明（「12月31日 截止 · 剩 27 天」）；
    只有开始 →「11月9日 起 · 长期有效」；起止都有 → 三列对称块 + 下方一行截止说明。
    """
    start = parse_date(deal.get("start", ""))
    end = parse_date(deal.get("end", ""))
    hg = icon3d("hourglass", "hg-i")
    if not start and not end:
        return f'<b class="dp-dl">{hg}{e(ui("ongoing"))}</b>'
    if not start:
        # 剩余天数已挪到页顶会标下（dp_days_html），这里不再写「X截止 · 剩N天」；
        # 只有截止日时用起止块展示日期，已结束仍写「已于X结束」（2026-12-05 Jun）。
        if end < today:
            return f'<b class="dp-dl">{hg}{e(dp_deadline(deal, today))}</b>'
        return f'<b>{dp_period(deal)}</b>'
    if not end:
        zh, en = short_date(deal["start"]), short_date_en(start)
        if start.year != today.year:
            zh, en = f"{start.year}年{zh}", f"{en}, {start.year}"
        d = en if CUR_LANG == "en" else zh
        return f'<b class="dp-dl">{hg}{e(ui("dp_from", d=d))} · {e(ui("ongoing"))}</b>'
    # 起止块里已经写了截止日，下面一行只留剩余天数，不再重复「12月14日 截止」（2026-12-05 用户）。
    # 剩余天数挪到页顶会标下（2026-12-05 Jun），这里只保留「已结束」。
    left = (end - today).days
    sub = bi(*U["ended_word"]) if left < 0 else ""
    sub_html = f'<em class="dp-dl-sub">{e(sub)}</em>' if sub else ""
    return f'<b>{dp_period(deal)}</b>{sub_html}'


def _bigrams(text: str) -> set[str]:
    t = re.sub(r"[\s\W_]+", "", (text or "").lower())
    return {t[i:i + 2] for i in range(len(t) - 1)}


def highlight_redundant(highlight: str, content: str, cutoff: float = 0.6) -> bool:
    """亮点的字符二元组有 ≥60% 已出现在优惠内容里 → 视为重复，不单列亮点卡（体检 #5）。"""
    hb = _bigrams(highlight)
    if not hb or not content:
        return False
    return len(hb & _bigrams(content)) / len(hb) >= cutoff


_DP_TAIL_NOTE_RE = re.compile(r"^(.+?)(\s*[（(][^（）()]{5,}[）)])$")


def _dp_note_html(text: str) -> str:
    """详情页字段值：句末 5 字以上的括号说明包成 <small class="dp-fnote">（2026-12-05 Jun）。

    桌面端 .dp-fnote 行内继承字体，看上去与原来一字不差；≤768px 的 eSIM 详情页
    把它挪到值下方作灰色小字。句中括号（如「实体卡（官方暂无eSIM）；…」）不动。
    """
    t = text or ""
    m = _DP_TAIL_NOTE_RE.match(t)
    if not m:
        return e(t)
    note = m.group(2)
    lead = note[: len(note) - len(note.lstrip())]
    body = note.strip()
    # 括号本身包进 .dp-np：桌面照常显示，手机端说明另起一行时收掉括号（文字不删）
    return (f'{e(m.group(1))}<small class="dp-fnote">{e(lead)}<span class="dp-np">{e(body[0])}</span>'
            f'{e(body[1:-1])}<span class="dp-np">{e(body[-1])}</span></small>')


def _is_unknown(value: str) -> bool:
    v = (value or "").strip()
    return v in ("未确认", "未标定", "Unconfirmed", "Not labelled", "VoWiFi 未确认", "VoWiFi unconfirmed")


def dp_status(deal: dict) -> tuple[str, str]:
    """状态胶囊文案与配色：[进行中 / 即将截止 / 已结束·归档]。"""
    state = deal.get("status")
    if state == "expired":
        return ui("dp_status_expired"), "is-old"
    if state == "expiring_soon":
        return ui("dp_status_soon"), "is-soon"
    return ui("dp_status_active"), "is-live"


def _dp_inline(text: str) -> str:
    """英文详情页结构化正文的行内格式：**粗体** 与 [文字](/站内链接)。
    站内链接复用现有的 .gd-ch-link 样式（detail.min.css 已有），不新增 CSS。"""
    out: list[str] = []
    pos = 0
    for m in _GD_LINK_RE.finditer(text):
        out.append(_gd_bold(text[pos:m.start()]))
        label = _gd_bold(m.group(1))
        href = m.group(2)
        if _GD_HREF_SITE.match(href):
            out.append(f'<a class="gd-ch-link" href="{e(href)}">{label}</a>')
        elif _GD_HREF_WEB.match(href):
            out.append(f'<a class="gd-ch-link" href="{e(href)}" target="_blank" rel="noopener noreferrer">{label}</a>')
        else:
            out.append(label)
        pos = m.end()
    out.append(_gd_bold(text[pos:]))
    return "".join(out)


def _dp_body_sections(text: str) -> list[str] | None:
    """英文详情页的结构化正文（2026-12-16 Visible 重写）：body_en 里用 '## 小节' 分段，
    每节渲染成一张现有的 .dp-sec 卡；'- ' 开头是 .dp-list 要点，其余行是段落。
    没有 '## ' 的正文返回 None —— 旧条目照旧走 prose_html，输出逐字节不变。"""
    lines = [ln.rstrip() for ln in text.splitlines()]
    if not any(ln.startswith("## ") for ln in lines):
        return None
    sections: list[str] = []
    head: str | None = None
    buf: list[str] = []

    def flush() -> None:
        if head is None:
            return
        parts: list[str] = []
        ul: list[str] = []
        ol: list[str] = []

        def flush_ul() -> None:
            if ul:
                parts.append('<ul class="dp-list">' + "".join(f"<li>{_dp_inline(b)}</li>" for b in ul) + "</ul>")
                ul.clear()

        def flush_ol() -> None:
            if ol:
                parts.append('<ol class="dp-steps">' + "".join(f"<li>{_dp_inline(b)}</li>" for b in ol) + "</ol>")
                ol.clear()

        for line in buf:
            s = line.strip()
            if not s:
                flush_ul()
                flush_ol()
            elif s.startswith("- "):
                flush_ol()
                ul.append(s[2:].strip())
            elif re.match(r"^\d+\.\s+", s):
                flush_ul()
                ol.append(re.sub(r"^\d+\.\s+", "", s))
            else:
                flush_ul()
                flush_ol()
                parts.append(f"<p>{_dp_inline(s)}</p>")
        flush_ul()
        flush_ol()
        sections.append(f'<section class="dp-sec"><h2>{e(head)}</h2>{"".join(parts)}</section>')

    for line in lines:
        if line.startswith("## "):
            flush()
            head = line[3:].strip()
            buf = []
        else:
            buf.append(line)
    flush()
    return sections


def render_deal_page(deal: dict, en: dict, lang: str, today, en_map: dict, related: list[dict],
                     alternatives: list[dict] | None = None) -> str:
    """一条优惠的完整独立页：头部要点 + 全部字段 + 官方/原帖入口 + 同类内链。"""
    set_lang(lang)
    is_en = lang == "en"
    deal_id = deal["id"]
    cat = deal.get("category", "")
    cat_zh = CAT_META.get(cat, {"label": cat})["label"]
    cat_plain = CAT_EN.get(cat, (cat, ""))[0] if is_en else cat_zh
    cat_label = e(cat_plain)
    cat_icon = CAT_ICON.get(cat, "software")

    def pick(key: str, default: str = "") -> str:
        if is_en:
            return en.get(key) or deal.get(key) or default
        return deal.get(key) or default

    raw_title = pick("title")
    rtag, title_text = title_parts(raw_title)
    highlight = pick("highlight")
    content = pick("content")
    conditions = pick("conditions")
    risk = pick("risk")
    regions = pick("regions")
    source = pick("source")
    steps = (en.get("steps") or deal.get("steps") or []) if is_en else (deal.get("steps") or [])
    # 2026-12-16 英文详情页专属（只出英文页；中文页里没有这两个字段，输出不变）：
    # answer_en 首屏快答、faq_en 问答（可见折叠块与 FAQPage 结构化同源）。
    answer = (en.get("answer_en") or "").strip() if is_en else ""
    faq = (en.get("faq_en") or []) if is_en else []

    cost = deal.get("cost", "")
    cost_cls = COST_CLASS.get(cost, "cost-invite")
    cost_label = COST_EN.get(cost, cost) if is_en else cost
    v_zh, v_en = value_pair(deal, en)
    st_label, st_cls = dp_status(deal)
    expired = deal.get("status") == "expired"

    official = official_link(deal)
    src = safe_url(deal.get("source_url"))
    if not src:
        hit = _SRC_URL_RE.search(deal.get("source") or "")
        src = safe_url(hit.group(0).rstrip("。.,；;") if hit else "")
    if src and official and src.rstrip("/") == official.rstrip("/"):
        src = ""

    # 推广条目：主按钮走 aff_url（没有就退回官方 url），rel 换成 sponsored 并附一行小字披露；
    # 普通条目仍是官方活动页，rel 保持 noopener noreferrer。
    aff, aff_link = deal_affiliate(deal)
    main_href = aff_link if (aff and aff_link) else official
    acts = []
    if main_href:
        acts.append(
            f'<a class="dp-btn mint" href="{e(copy_url(main_href))}" target="_blank" rel="{link_rel(aff)}">'
            f'{ui("dp_official")}{icon("external", "dp-ico")}</a>'
        )
    if src:
        acts.append(
            f'<a class="dp-btn ghost" href="{e(copy_url(src))}" target="_blank" rel="noopener noreferrer">'
            f'{ui("dp_source_post")}{icon("external", "dp-ico")}</a>'
        )
    if not acts:
        acts.append(f'<span class="dp-btn ghost">{ui("see_official")}</span>')
    # 2026-12-05 用户：详情页「复制链接」按钮删掉（中英），只留跳转按钮。
    url_copy_html = ""

    def block(title: str, body: str, cls: str = "") -> str:
        return (
            f'<section class="dp-sec{(" " + cls) if cls else ""}"><h2>{title}</h2>{body}</section>'
        )

    steps_html = "".join(f"<li>{e(s)}</li>" for s in steps) or f"<li>{e(ui('see_official'))}</li>"

    secs = []
    # 2026-12-16 英文详情页首屏快答（front matter 的 answer_en）：纯文字，复用现有的
    # .dp-sec / .dp-lead 样式，零新 CSS；中文页没有这一段。
    if answer:
        secs.append(block("Short answer", f'<p class="dp-lead">{e(answer)}</p>'))
    # 少数老条目数据里没有 highlight：这一栏就不出现（不拿正文首句顶替，避免同段文字出现两遍）
    # 亮点与优惠内容大段重合时只留优惠内容（体检 #5）
    # 有首屏快答的英文页不再单列 Highlight（同一件事说两遍）。
    if highlight and not highlight_redundant(highlight, content) and not answer:
        secs.append(block(ui("dp_highlight"), f'<p class="dp-lead">{e(highlight)}</p>'))
    if content or deal.get("shots"):
        body_sections = _dp_body_sections(content) if is_en else None
        if body_sections:
            secs.extend(body_sections)
            if deal.get("shots"):
                secs.append(block(ui("dp_content"), shots_html(deal, is_en)))
        else:
            secs.append(block(ui("dp_content"), prose_html(content) + shots_html(deal, is_en)))
    # 2026-12-05 Jun：「参与条件」「参与步骤」两张卡合成一张「怎么参与」，避免元素轰炸——
    # 先一行资格小标签（原 <dl> 表格），再步骤，条件压成小字「前提」要点放最后。
    # 参与资格：Bank / eSIM 的行内资格字段，只出非默认值；
    # 标签与取值都走 scripts/eligibility.py 的枚举表，英文页天然零 CJK。
    elig_entries = eligibility_entries(deal, is_en)
    # 平台徽标只在该页真的用到时才塞进 sprite，其余详情页一张不增
    dp_icon_keys = ("external", "archive", "chevron", "verified-shield", "hourglass", "copy", cat_icon)
    used_plats = tuple(dict.fromkeys(
        "plat-" + key for _, _, badges in elig_entries if badges for key, _ in badges
    ))
    dp_icon_keys += used_plats
    how_html = ""
    if elig_entries:
        chips = []
        for label, value, badges in elig_entries:
            cell = f'<span class="dp-plats">{plat_badges(badges)}</span>' if badges else f"<b>{e(value)}</b>"
            chips.append(f'<li class="dp-chip"><span>{e(label)}</span>{cell}</li>')
        how_html += f'<ul class="dp-chips" {al(*U["dp_elig_aria"])}>{"".join(chips)}</ul>'
    how_html += f'<ol class="dp-steps">{steps_html}</ol>'
    if conditions:
        reqs = _split_prose_bullets(conditions) or [conditions]
        if len(reqs) == 1 and len(conditions) > 60:
            # 只用句号串起来的长段：按句切
            reqs = [r for r in re.split(r"(?<=[。！？])|(?<=[a-z0-9)%]\.)\s+(?=[A-Z])", conditions) if r and r.strip()]
        lis = "".join(f"<li>{_bold_amounts(e(r.strip()))}</li>" for r in reqs)
        how_html += f'<div class="dp-req"><h3>{ui("dp_req")}</h3><ul class="dp-list dp-req-list">{lis}</ul></div>'
    secs.append(block(ui("dp_how"), how_html, "is-how"))
    # 2026-12-08 站长：eSIM 详情页在「怎么参与」（步骤 + 前提）之后嵌一张紧凑版工具，
    # 只有激活码没二维码时当场生成；页面上半部分（头部要点 / 字段 / 按钮）一个字不动。
    if cat == "esim" and esimqr_guide(lang):
        secs.append(esim_qr_section(lang))
    if risk:
        # 风险提示按「；」拆成要点，正文用常规色（体检 #7）
        risk_parts = [r.strip(" 。.") for r in re.split(r"[；;]", risk) if r.strip(" 。.")]
        if is_en and len(risk_parts) == 1 and len(risk) > 160:
            # 英文风险段多半用句号串起来：按句切（「U.S. Bank」这类缩写前是大写字母，不会被切开）
            risk_parts = [r.strip(" .") for r in re.split(r"(?<=[a-z0-9)%]\.)\s+(?=[A-Z])", risk) if r.strip(" .")]
        if is_en:
            risk_parts = [r[:1].upper() + r[1:] for r in risk_parts]
        if len(risk_parts) > 1:
            risk_body = '<ul class="dp-list dp-risk-list">' + "".join(
                f"<li>{e(r)}</li>" for r in risk_parts) + "</ul>"
        else:
            risk_body = f'<p>{e(risk)}</p>'
        secs.append(block(ui("dp_risk"), risk_body, "is-risk"))

    # 2026-12-16 英文详情页 FAQ（front matter 的 faq_en）：可见问答与 FAQPage 结构化同源，
    # 只出英文页；复用分类页现成的 .cat-faq 样式（detail.min.css 已有），不新增 CSS。
    if faq:
        qa_html = "".join(
            f'<dt>{e(item.get("q", ""))}</dt><dd>{e(item.get("a", ""))}</dd>' for item in faq
        )
        secs.append(f'<section class="cat-faq"><h2>{ui("cat_faq_h2")}</h2><dl>{qa_html}</dl></section>')

    # 来源 / 核验 / 收录：SEO 与“这条到底谁说的”都要的细节
    # 2026-12-08 #14（站长截图：指南元信息行一行三个相同日期）：核验日与收录日同一天时只写一次，
    # 不再把同一个日期换两个标签重复一遍。
    en_verified = (en.get("last_verified") or "") if is_en else ""
    verified_txt = en_verified or deal.get("last_verified") or ui("unverified")
    lm_deal = {**deal, "last_verified": verified_txt} if en_verified else deal
    added_txt = added_day(deal, today)
    meta_bits = [
        f'<span><i>{ui("f_source")}</i>{e(clean_source_label(source, max_len=10_000))}</span>',
        f'<span><i>{ui("f_last_verified")}</i>{e(verified_txt)}</span>',
    ]
    if str(verified_txt)[:10] != str(added_txt)[:10]:
        meta_bits.append(f'<span><i>{ui("f_added")}</i>{e(added_txt)}</span>')
    meta_html = "".join(meta_bits)

    # 字段分主次（体检 #1/#4）：头一排只放 4 个要点；状态已在徽章里，不再重复；
    # 截止时间并进活动时间；KYC / 核验 / eSIM 通信参数进第二组浅色小格；
    # 取值未知的项不各占一格，收成一行灰字「未确认：VoWiFi、长期保号」。
    facts = [
        # 详情页的「实际价值」跟卡片用同一套收窄，符号两侧的松散空格一致
        f'<li><span>{ui("dp_facts_period")}</span>{dp_when(deal, today)}</li>',
        f'<li class="dp-rg"><span>{ui("f_regions")}</span><b>{region_value_html(region_code_of(deal), strip_region_bracket(regions))}</b></li>',
        f'<li><span>{ui("dp_facts_cost")}</span><b><span class="dtag {cost_cls}">{e(cost_label)}</span></b></li>',
    ]
    minor: list[tuple[str, str]] = []
    unknown: list[str] = []
    minor.append(("KYC 门槛" if not is_en else "KYC", kyc_fact(deal, is_en)))
    if deal.get("category") == "esim" and vowifi_fact(deal, is_en):
        minor.append(("VoWiFi", vowifi_fact(deal, is_en)))
        minor.extend(esim_comm_facts(deal, is_en))
    minor_html = []
    # 2026-12-05 Jun：eSIM 详情页手机端单列（CSS 只作用于 ≤768px 的 data-cat="esim"）：
    # 全是「可」的几项手机端并成一行 .dp-yes-all（桌面仍逐项）；带说明的「VoWiFi 未确认」
    # 手机端不再单列、并进「未确认」行；句末长括号说明拆到值下方灰色小字（.dp-fnote）。
    yes_word = "Yes" if is_en else "可"
    yes_labels = [lb for lb, v in minor if v == yes_word]
    merged_done = False
    unknown_m: list[str] = []
    for label, value in minor:
        if _is_unknown(value):
            unknown.append(label)
        elif value == yes_word and len(yes_labels) >= 2:
            if not merged_done:
                first = yes_labels[0]
                short = [first] + [
                    (lb[2:] if (not is_en and first.startswith("大陆") and lb.startswith("大陆")) else lb)
                    for lb in yes_labels[1:]
                ]
                minor_html.append(
                    f'<li class="dp-yes-all"><span>{e(" · ".join(short))}</span><b>{e(yes_word)}</b></li>')
                merged_done = True
            minor_html.append(f'<li class="dp-yes"><span>{e(label)}</span><b>{e(value)}</b></li>')
        elif label == "VoWiFi" and value.startswith(("VoWiFi 未确认", "VoWiFi unconfirmed")):
            unknown_m.append(value[len("VoWiFi 未确认" if not is_en else "VoWiFi unconfirmed"):].strip().strip("（）()"))
            minor_html.append(f'<li class="dp-mdup"><span>{e(label)}</span><b>{_dp_note_html(value)}</b></li>')
        else:
            minor_html.append(f'<li><span>{e(label)}</span><b>{_dp_note_html(value)}</b></li>')
    # 2026-12-05 Jun：核验状态不再占字段格，挪到标题下胶囊行（状态胶囊后），图标与配色照旧。
    verify_badge_html = (
        f'<span class="dp-vf dp-ok">{icon3d("verified-shield", "vs-i")}{ui("verified")}</span>'
        if deal.get("verified") else f'<span class="dp-vf dp-wait">{ui("unverified")}</span>'
    )
    # 2026-12-13 站长定稿（方案 1、「1别增加颜色」）：亲手实测过的条目（md 里写 hand_tested），
    # 在「已核验」旁挂一枚同款胶囊——复用 dp-vf/dp-ok，不引入任何新配色 / 字号 / 圆角；
    # 纯文字不带盾形图标（与站长点头的定型预览一致），日期仍只在下方的「最后验证」行。
    # 同时要求 verified：否则会出现「待核实」+「本站实测」同排自相矛盾（Hark 12-13 评审）。
    hand_tested_html = (
        f'<span class="dp-vf dp-ok">{ui("hand_tested")}</span>'
        if deal.get("hand_tested") and deal.get("verified") else ""
    )
    facts2_html = f'<ul class="dp-facts dp-facts-2">{"".join(minor_html)}</ul>' if minor_html else ""
    sep = ", " if is_en else "、"
    colon = ": " if is_en else "："
    if unknown:
        extra = ""
        if unknown_m:
            extra = (f'<span class="dp-unk-mx">{e(sep)}VoWiFi</span>'
                     + "".join(f'<small class="dp-fnote dp-unk-mx">{e(n)}</small>' for n in unknown_m if n))
        facts2_html += f'<p class="dp-unk">{e(ui("dp_unconfirmed"))}{colon}{e(sep.join(unknown))}{extra}</p>'
    elif unknown_m:
        notes = "".join(f'<small class="dp-fnote">{e(n)}</small>' for n in unknown_m if n)
        facts2_html += f'<p class="dp-unk dp-unk-m">{e(ui("dp_unconfirmed"))}{colon}VoWiFi{notes}</p>'

    # 内链：给搜索引擎更多可爬路径，也给读者一个继续逛的入口
    rel_items = []
    for rel_deal in related:
        rel_en = en_map.get(rel_deal["id"], {})
        rel_raw = (rel_en.get("title") or rel_deal.get("title", "")) if is_en else rel_deal.get("title", "")
        rel_rtag, rel_title = title_parts(rel_raw)
        # 2026-12-05 用户：详情页底部卡片与指南文章页「站内相关」卡片同款
        # （.gd-link-card：小标签 + 标题 + 箭头）；小标签 = 地区 · 价值。
        # 2026-12-13：当前语言标题没方括号时（英文前缀被剥）回退到 title_region_code，别丢地区小标。
        rel_kick = region_label_text(rel_rtag) or title_region_code(rel_deal)  # 2026-12-07 Jun：去掉预估金额
        rel_kick_html = f'<span class="gd-link-k">{e(rel_kick)}</span>' if rel_kick else ""
        rel_items.append(
            f'<li><a class="gd-link-card is-mini" href="/{e(deal_path(rel_deal["id"], lang))}">'
            f'<span class="gd-link-b">{rel_kick_html}<span class="gd-link-t">{e(rel_title)}</span></span>'
            f'{icon("chevron", "gd-link-i")}</a></li>'
        )
    # 2026-12-03：被常青指南收录的条目，在详情页底部挂回对应指南（沿用分类页 .cat-guide 入口卡），
    # 让指南从「只链出」变成主题中心页；收录关系从指南数据里自动推出，不另维护名单。
    guide_back_html = deal_guide_cards(deal_id, lang, deal, today)
    rel_html = ""
    if rel_items:
        rel_html = (
            f'<section class="dp-more" aria-label="{e(ui("dp_related_aria"))}">'
            f'<h2>{ui("dp_more")}</h2><ul class="gd-links gd-cards">{"".join(rel_items)}</ul></section>'
        )

    aff_badge_html = (
        f'<span class="dtag aff">{e(ui("aff_badge"))}</span>' if aff else ""
    )
    aff_note_html = (
        f'<p class="dp-aff-note">{icon("external", "dp-aff-i")}{e(ui("aff_note"))}</p>'
        if aff else ""
    )

    home = "/en/" if is_en else "/"
    # 面包屑 / JSON-LD / 页脚导航里的分类名都指向静态分类目录页，
    # 不再回首页锚点：目录页能接住「AI 工具有哪些免费额度」这类分类级搜索。
    # 2026-12-13：crypto 分类页已删（站长「删」），这类条目没有列表页可指——
    # 可见面包屑的第二项降为纯文字（.dp-cur 类已有），JSON-LD 不写分类那一项，
    # 绝不链到 /category/crypto/ 这种 404。
    cat_page = cat in CAT_PAGE_SLUGS
    cat_href = "/" + cat_path(cat, lang) if cat_page else home + "#" + cat
    cat_crumb_html = (
        f'<a href="{cat_href}">{cat_label}</a>' if cat_page
        else f'<span class="dp-cur">{cat_label}</span>'
    )
    other = "/d/" if is_en else "/en/d/"
    switch_href = other + deal_id + "/"
    # 英文侧暂停的条目（hold_back_broken）：中文页不写 en hreflang，语言钮去英文分类页
    # （/en/d/<id>/ 只是指回本页的跳转占位，点过去会绕回来）
    en_held = not is_en and deal_id in _EN_HELD
    if en_held:
        switch_href = "/" + cat_path(cat, "en") if cat_page else "/en/"
    switch_lang = "zh-CN" if is_en else "en"
    # 只中文 / 英文侧暂停（en_held）：按钮的实际去处是英文分类页，不是这一条的英文版（2026-12-08 #8）
    switch_aria = ui("dp_switch_aria_held") if en_held else (
        ui("dp_switch_aria_zh") if is_en else ui("dp_switch_aria")
    )
    canon = deal_url(deal_id, lang)
    site_name = "CLMOW" if is_en else "CLMOW"
    page_title = _SHORT_TITLES.get((lang, deal_id)) or titled(title_text, is_en)
    seo_title = page_title

    # 已结束条目的 meta description 以「已结束。」/「Ended.」开头（与 <title> 的前缀一致），
    # 前缀算在 60–85 / 120–156 的预算里，不另外超长。
    ended_prefix = ("Ended. " if is_en else "已结束。") if expired else ""
    # 同一个开关也管描述前缀：md 里 title_no_ended: true 的英文页标题已经不带 Ended，
    # 描述再顶「Ended. 」会跟标题不一致，还白占 7 个字符的 120–156 预算（2026-12-11）
    if is_en and deal.get("title_no_ended"):
        ended_prefix = ""
    # 英文前缀 7 个字符先不挤占正文 120–156 的预算（否则「Ended.」会把原本刚好 156 的完整句挤掉，
    # 描述被迫从正文中段起头）；拼好后再按整句 / 分句 / 词边界收回预算之内。
    # 2026-12-06 第三轮复检 4.2：原来到这里就输出，32–73 页英文 desc 到 157–166，SERP 截掉的正好是
    # 金额 / 门槛。体检 check_descriptions 仍按不带前缀的正文校验（不会因为前缀让整站停更）。
    desc = deal_meta_desc(deal, en, is_en, ended_prefix)
    if not desc:
        desc = re.sub(r"\s+", " ", title_text).strip()
    if ended_prefix:
        desc = desc_fit_budget(desc, _DESC_LIMITS["en" if is_en else "zh"][1], is_en)

    og_image = OG_IMAGE_EN if is_en else OG_IMAGE
    og_locale = "en_US" if is_en else "zh_CN"
    og_locale_alt = "zh_CN" if is_en else "en_US"

    # 面包屑 JSON-LD（2026-12-13）：分类页已删的分类（crypto）不写分类那一项，末项位置顺延——
    # 免得结构化数据里留下指向 404 的分类地址。有分类页的分类跟以前逐字一致。
    crumb_items = [
        {"@type": "ListItem", "position": 1, "name": ui("dp_crumb_home"),
         "item": SITE_URL + ("en/" if is_en else "")},
    ]
    if cat_page:
        crumb_items.append({"@type": "ListItem", "position": 2, "name": cat_plain,
                            "item": cat_url(cat, lang)})
    # 2026-12-05 审计：末项也带 item（当前页规范网址），GSC 面包屑不再报缺 item
    crumb_items.append({"@type": "ListItem", "position": len(crumb_items) + 1,
                        "name": title_text, "item": canon})

    ld = [
        {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "@id": canon + "#webpage",
            "url": canon,
            "name": seo_title,
            "description": desc,
            "inLanguage": "en" if is_en else "zh-CN",
            "isPartOf": {"@type": "WebSite", "@id": SITE_WEB_ID},
            "breadcrumb": {"@id": canon + "#breadcrumb"},
            "datePublished": added_day(deal, today),
            "dateModified": lastmod_of(lm_deal, added_day(deal, today)),
            "primaryImageOfPage": {"@type": "ImageObject", "url": og_image},
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "@id": canon + "#breadcrumb",
            "itemListElement": crumb_items,
        },
    ]

    # 2026-12-05 GSC「商家信息」报错：优惠详情页不是在售商品，不再输出 Product / Offer
    # （以前是 price 0、没有运费 / 退货政策，Merchant listings 一律判错）。
    # 2026-12-06 站长确认：全站不卖东西，彻底不出现 Product；详情页由 HowTo 改为
    # Article（Google 2023-09 已下线 HowTo 富结果），让每条优惠以「编辑文章」的语义
    # 参与索引，author / publisher 沿用指南页的 Organization 写法。已归档条目也输出，
    # 因为页面本身仍然是一篇可读的优惠记录。
    ld.append(
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "@id": canon + "#article",
            "headline": title_text,
            "description": desc,
            "inLanguage": "en" if is_en else "zh-CN",
            "datePublished": added_day(deal, today),
            "dateModified": lastmod_of(lm_deal, added_day(deal, today)),
            "author": {"@type": "Organization", "name": site_name, "url": SITE_URL},
            "publisher": {
                "@type": "Organization",
                "name": site_name,
                "url": SITE_URL,
                "logo": {"@type": "ImageObject", "url": SITE_URL + "assets/icon-512.png", "width": 512, "height": 512},
            },
            "image": [og_image],
            "mainEntityOfPage": {"@type": "WebPage", "@id": canon},
            "isPartOf": {"@type": "WebSite", "@id": SITE_WEB_ID},
            "articleSection": cat_plain,
        }
    )
    # 2026-12-16 英文详情页 FAQPage 结构化：站长 12-16 批英文页可加；问答逐条等于页面上的
    # FAQ 可见文字（同一份 faq_en），中文页不带。
    if faq:
        ld.append({
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "@id": canon + "#faq",
            "url": canon,
            "inLanguage": "en",
            "isPartOf": {"@id": canon + "#article"},
            "mainEntity": [
                {"@type": "Question", "name": item.get("q", ""),
                 "acceptedAnswer": {"@type": "Answer", "text": item.get("a", "")}}
                for item in faq
            ],
        })
    jsonld = ld_json(ld, indent=2)

    archive_html = ""
    if expired:
        end_zh, end_en = dp_end_pair(deal, today)
        archive_html = (
            f'<p class="dp-note is-archive">{icon("archive", "dp-ico")}'
            f'<span>{ui("dp_archived", d=bi(end_zh, end_en))}</span></p>'
        )

    alt_html = ""
    if expired and alternatives:
        alt_items = []
        for alt in alternatives:
            alt_en = en_map.get(alt["id"], {})
            a_raw = (alt_en.get("title") or alt.get("title", "")) if is_en else alt.get("title", "")
            a_rtag, a_title = title_parts(a_raw)
            a_dl = short_deadline(alt, today)[1 if is_en else 0]
            a_tag = f'<i>{e(a_rtag)}</i>' if a_rtag else ""
            alt_items.append(
                f'<li><a class="dp-alt-card" href="/{e(deal_path(alt["id"], lang))}">'
                f'<span class="dp-alt-t">{a_tag}{e(a_title)}</span>'
                f'<span class="dp-alt-m">'
                f'<span class="dp-alt-d">{e(a_dl)}</span></span></a></li>'
            )
        alt_html = (
            f'<section class="dp-alt" aria-label="{e(ui("alt_aria"))}">'
            f'<p class="dp-alt-head">{icon("archive", "dp-alt-i")}<span>{ui("alt_head")}</span></p>'
            f'<ul class="dp-alt-list">{"".join(alt_items)}</ul>'
            f'<a class="dp-alt-more" href="{cat_href}">{ui("cat_open")}{icon("chevron", "dp-alt-arr")}</a>'
            f"</section>"
        )

    # 2026-12-06 站长定：归档页「先看档案，再看推荐」——替代卡区块从正文前挪到正文后
    # （渲染点见模板：导流块之后、相关推荐之前）。alt_slot 恒为空串，只占住正文前原来
    # 那一行的位置，让在架页（本来就不渲染这个区块）的 HTML 逐字节不变。
    alt_slot = ""

    # 2026-12-13：详情页 H1 徽标同 card()/cat_row()——按 title_region_code 出，英文标题没前缀也不再丢。
    h1_region_tag = title_region_code(deal) or rtag
    title_tag = f'<span class="rtag">{e(h1_region_tag)}</span>' if h1_region_tag else ""

    # 归档条目不在投票白名单（data/deal-ids.json）里，GAS 回 unknown_id、按钮点了又弹回：
    # 已结束的详情页不出赞/踩（2026-12-06 体检 #2）
    # 英文侧暂停的条目（_EN_HELD）同样不在投票清单里，中文页也不出赞/踩
    vote_html = (
        "" if deal.get("status") == "expired" or deal_id in _EN_HELD
        else f'<div class="dp-vote">{vote_bar(deal_id)}</div>'
    )
    return _page_model('DealPage', {
        'html_lang': _av(format('en' if is_en else 'zh-CN')),
        'data_lang': _av(format('en' if is_en else 'zh')),
        'today': _av(format(today.isoformat())),
        'consent_required': _av(format(CONSENT_REQUIRED)),
        'security_meta': format(security_meta()),
        'seo_title': format(e(seo_title)),
        'description': _av(format(e(desc))),
        'author': _av(format(site_name)),
        'canonical': _av(format(canon)),
        'hreflang_zh': _av(format(HREFLANG_ZH)),
        'zh_href': _av(format(deal_url(deal_id, 'zh'))),
        'en_alt_href': _av('' if en_held else deal_url(deal_id, "en")),
        'x_default_href': _av(format(deal_url(deal_id, 'zh') if en_held else deal_url(deal_id, 'en'))),
        'og_site_name': _av(format(SITE_WEB_NAME)),
        'og_locale': _av(format(og_locale)),
        'og_locale_alt': _av(format(og_locale_alt)),
        'seo_title_attr': _av(format(e(seo_title))),
        'og_image': _av(format(og_image), '?v=', format(OG_IMAGE_VER)),
        'style_css': _av('/assets/css/style.min.css?v=', format(asset_ver('assets/css/style.min.css'))),
        'detail_css': _av('/assets/css/detail.min.css?v=', format(asset_ver('assets/css/detail.min.css'))),
        'consent_css_link': format(consent_css_link()),
        'esimqr_head': format(esimqr_head() if cat == "esim" and esimqr_guide(lang) else ""),
        'votes_base': _av(format(SUBMIT_ENDPOINT)),
        'jsonld': _html('\n', format(jsonld), '\n'),
        'adsense_head': format(adsense_head()),
        'sprite_svg': format(sprite_svg(dp_icon_keys)),
        'vector_defs': format(vector_defs()),
        'href_home': _av(format(home)),
        'brand_attrs': _attrs(format(al(*U['brand_aria']))),
        'top_tg_html': format(top_tg_html()),
        'dp_guides_pill': format(dp_guides_pill()),
        'float_html': format(dp_float_html(switch_href, switch_lang, switch_aria)),
        'crumb_attrs': _attrs(format(al(*U['dp_crumb_aria']))),
        'ui_dp_crumb_home': format(ui('dp_crumb_home')),
        'cat_crumb_html': format(cat_crumb_html),
        'archive_html': format(archive_html),
        'alt_slot': format(alt_slot),
        'data_key_e_deal_id': _av(format(e(deal_id))),
        'data_cat_e_cat': _av(format(e(cat))),
        'fav_html': format(fav_html(deal, 44, en)),
        'days_html': format(dp_days_html(deal, today)),
        'title_tag': format(title_tag),
        'title_text': format(e(title_text)),
        'cat_icon': format(icon(cat_icon, 'dp-cat-i')),
        'cat_label': format(cat_label),
        'class_st_cls': _av('dp-st ', format(st_cls)),
        'st_label': format(st_label),
        'verify_badge_html': format(verify_badge_html),
        'hand_tested_html': format(hand_tested_html),
        'aff_badge_html': format(aff_badge_html),
        'caution_html': format(caut_html(deal, "dtag caution")),
        'join_facts': format(''.join(facts)),
        'facts2_html': format(facts2_html),
        'join_acts': format(''.join(acts)),
        'vote_html': format(vote_html),
        'aff_note_html': format(aff_note_html),
        'url_copy_html': format(url_copy_html),
        'join_secs': format(''.join(secs)),
        'detail_ads_html': format(detail_ads_html(cat, lang)),
        'ui_dp_source_block': format(ui('dp_source_block')),
        'meta_html': format(meta_html),
        'guide_back_html': format(guide_back_html),
        'alt_html': format(alt_html),
        'rel_html': format(rel_html),
        'ui_foot_brand': format(ui('foot_brand', y=today.year)),
        'ui_f_last_verified': format(ui('f_last_verified')),
        'last_verified': format(e(deal.get('last_verified') or added_day(deal, today))),
        'legal_footer': format(legal_footer(lang)),
        'icp_footer': format(icp_footer()),
        'DP_FAV_JS': format(DP_FAV_JS),
        'consent_js': format(consent_js()),
        'votes_js': _av('/assets/js/votes.min.js?v=', format(asset_ver('assets/js/votes.min.js'))),
        'esimqr_scripts': format(esimqr_scripts() if cat == "esim" and esimqr_guide(lang) else ""),
    })


# SEO 描述：整句收尾，120–156 字。切句只认句末标点，整句放不下才退到逗号 / 分号边界，
# 绝不出现早先 `desc[:152] + "…"` 那种切在词中间的半句（Hark 复查数出 303 条）。
# 2026-12-06：中文按显示宽度另用 60–85 字预算——Google 中文结果描述约 78 个全角字截断，
# 原来的 120–156 让 765 条中文描述被 SERP 截掉；英文的 120–156 不变（仍按英文字符计）。
_DESC_MIN, _DESC_MAX = 120, 156
_DESC_LIMITS = {"zh": (60, 85), "en": (_DESC_MIN, _DESC_MAX)}
_DESC_ENDERS = "。！？…」』.!?"
_DESC_CLAUSE_MARKS = "，,；;、：:"
# 补句时最小增量：太短的分句残头（「ahamo。」）不加，凑不出 120 字宁可短一点也不写废话
_DESC_ADD_CLAUSE = 15
_DESC_ADD_WORD = 8


def _desc_chunks(parts: tuple[str, ...], is_en: bool) -> list[str]:
    """把全部素材切成一整句一句的候选块（句末标点留在句尾）。

    中文按「。！？；」断句（；在中文里本来就能结句）；英文只按「. ! ?」断，
    分号在英文里只是分句，切开再拼回去会变成「days. the bonus」这种小写开头。
    """
    split_re = re.compile(r"(?<=[.!?])\s+") if is_en else re.compile(r"(?<=[。！？；])\s*")
    out: list[str] = []
    for raw in parts:
        text = re.sub(r"\s+", " ", raw or "").strip()
        if not text:
            continue
        for sent in split_re.split(text):
            sent = sent.strip()
            if sent:
                out.append(sent)
    return out


def _desc_finish(text: str, end: str) -> str:
    """段末收口：去掉末尾的逗号顿号，「；」「：」这类不收句的标点换成句号。"""
    text = (text or "").strip()
    while text and text[-1] in " ，,、·":
        text = text[:-1]
    if text and text[-1] in "；;：:":
        text = text[:-1].rstrip(" ，,、·") + end
    return text


def _desc_join(prev: str, chunk: str, end: str, is_en: bool) -> str:
    """两句相接：中文句末标点直接接，英文句末标点补一个空格。"""
    if not prev:
        return chunk
    if prev[-1] in "。！？…":
        return prev + chunk
    if prev[-1] in "」』":
        return prev + end + (" " if is_en else "") + chunk
    if prev[-1] in ".!?":
        return prev + " " + chunk
    if prev[-1] in ";:":
        return prev + (" " if is_en else "") + chunk
    return prev + end + (" " if is_en else "") + chunk


def _desc_close(text: str, end: str) -> str:
    """补句末标点：按分句收尾时，最后一句末尾本来是没有标点的。"""
    return text if text and text[-1] in _DESC_ENDERS else text + end


_DESC_PAIRS = (("（", "）"), ("(", ")"), ("「", "」"), ("『", "』"), ("“", "”"))


def _desc_clause_cuts(text: str):
    """分句切点：逗号 / 分号 / 冒号 / 顿号，但跳过数字里的千分位逗号（$1,000 不能切成 $1）。"""
    for m in re.finditer(f"[{_DESC_CLAUSE_MARKS}]", text):
        i = m.start()
        # 千分位逗号（$1,000）与时刻冒号（23:59）都不是分句边界，切开数值就毁了
        if 0 < i < len(text) - 1 and text[i - 1].isdigit() and text[i + 1].isdigit():
            continue
        yield m


def _desc_balanced(text: str) -> bool:
    """括号 / 引号是否成对：切点不能落在「（……」中间，否则会出现「（历史最高。」这种残句。"""
    return all(text.count(a) == text.count(b) for a, b in _DESC_PAIRS)


# 收边时要去掉的尾巴：英文的连词 / 介词 / 冠词，中文的连词
_EN_TAIL_WORD_RE = re.compile(
    r"\s+(?:and|or|of|the|a|an|to|with|for|from|in|on|at|by|as|that|which|plus|but|so|if|when|than"
    r"|is|are|was|were|be|been|has|have|had|will|can|may|not)\s*$",
    re.I,
)
_ZH_TAIL_WORD_RE = re.compile(r"(?:以及|或者|并且|而且|还有|和|与|及|或|并)\s*$")


def _desc_soft_cut(text: str, room: int, end: str, clause_only: bool = False) -> str:
    """把一句话按词收短到 room 字以内：括号引号成对，末尾不留连词 / 介词 / 半截词。"""
    limit = min(room, len(text))
    head = text[:limit]

    def tidy(piece: str) -> str:
        piece = piece.rstrip(" ，,、·")
        for _ in range(3):           # 尾巴上可能叠着两三个虚词：「and the」「of a」
            trimmed = _EN_TAIL_WORD_RE.sub("", piece)
            trimmed = _ZH_TAIL_WORD_RE.sub("", trimmed)
            if trimmed == piece:
                break
            piece = trimmed.rstrip(" ，,、·")
        return piece

    # 英文先找「连词前」的完整分句（USIM is free / and the fee is refunded）：
    # 按词硬切容易留下「…eSIM fee.」这种没有谓语的半句。
    if end == ".":
        for m in reversed(list(re.finditer(
            r"\s+(?=(?:and|but|while|once|which|that|because|so|although|though|unless|until|if|when)\b)",
            head,
        ))):
            cut = tidy(head[: m.start()])
            if cut and _desc_balanced(cut) and re.search(r"[A-Za-z0-9)\]]$", cut):
                return _desc_finish(cut, end)
    if clause_only:
        # 只收在分句标点上，宁可短一点也不留「…eSIM fee.」这种没有谓语的半句
        best = ""
        for m in re.finditer(f"[{_DESC_CLAUSE_MARKS}]", head):
            cut = tidy(head[: m.end()])
            if _desc_balanced(cut) and _val_width(cut) > _val_width(best):
                best = cut
        if best:
            return _desc_finish(best, end)
        if _desc_balanced(tidy(head)) and _val_width(tidy(head)) >= _val_width(text.rstrip(" ，,、·")):
            return _desc_finish(tidy(head), end)
        return ""
    # 从长到短找空格收口：落在括号引号成对的位置，绝不在英文词中间切开
    for m in reversed(list(re.finditer(r"\s", head))):
        cut = tidy(head[: m.start()])
        if _desc_balanced(cut):
            return _desc_finish(cut, end)
    # 连一个成对的空格都没有：去掉末尾没闭合的括号 / 引号（连同里面的内容）
    while head and not _desc_balanced(head):
        opens = [head.rfind(c) for c, _ in _DESC_PAIRS]
        if max(opens) < 0:
            break
        head = head[: max(opens)].rstrip(" ，,、·")
    return _desc_finish(tidy(head), end)


def _desc_fill(base: str, chunk: str, end: str, is_en: bool, dmax: int, strict_zh: bool = False) -> tuple[str, bool]:
    """把 chunk 接到 base 后面：整句装得下就整句，装不下就用它最长的完整分句。

    返回 (接完的文本, 是否用了分句)；一点都接不上就原样返回 base。
    """
    cand = _desc_close(_desc_join(base, chunk, end, is_en), end)
    if len(cand) <= dmax:
        return cand, False
    best = base
    for m in _desc_clause_cuts(chunk):
        head = chunk[: m.end()]
        if not _desc_balanced(head):
            continue
        # 中文列举行不能当句尾（「把 A、B、」读不通）；开头第一个分句太短也跳过，
        # 否则描述会以「新加坡 … 的 Agnes AI，」这种半句开头，后面接不上。
        if not is_en and strict_zh:
            if head.rstrip().endswith("、"):
                continue
            if not base and len(_desc_finish(head, end)) < 45:
                continue
        cand = _desc_close(_desc_join(base, _desc_finish(head, end), end, is_en), end)
        if len(cand) > dmax:
            break
        # 只加「有内容」的分句：像「ahamo。」这种两三个字的残头宁可不要
        if len(cand) - len(base) >= _DESC_ADD_CLAUSE and len(cand) > len(best):
            best = cand
    return best, best != base


# 描述收口方式计数：构建结束时打印——整句收口 / 用后续整句或完整分句补足 / 只能按词收边
_DESC_STATS = {"sentence": 0, "clause": 0, "word": 0}


def _desc_repair(text: str, end: str) -> str:
    """收口后兜底：去掉多余的右括号、截掉没闭合的左括号，保证句子不残。"""
    for left, right in _DESC_PAIRS:
        while text.count(right) > text.count(left):
            i = text.rfind(right)
            text = text[:i] + text[i + 1:]
    while text and not _desc_balanced(text):
        pos = max(text.rfind(c) for c, _ in _DESC_PAIRS)
        if pos < 0:
            break
        text = text[:pos].rstrip(" ，,、·")
    return _desc_close(_desc_finish(text, end), end)


# 2026-12-05 审计：中文详情页描述里的 ISO 日期（2026-11-12 / 11-30）改写成站内惯用的 M/D
# （「11/12–11/30」「12/18 前」）；当年的日期省掉年份，跨年的写成 2027/2/1。只改描述素材，
# 页面正文、起止时间块、JSON-LD 的 datePublished / dateModified 照旧用 ISO。
_DESC_ISO_RE = re.compile(r"(?<![\d/])(20\d\d)-(\d\d)-(\d\d)(?![\d])")
# 区间后半截只写了「MM-DD」（「11/12 12:00至11-30 23:59」）
_DESC_RANGE_MD_RE = re.compile(
    r"((?<![\d/])\d{1,2}/\d{1,2}(?: \d{1,2}:\d\d)?\s*(?:至|到|–|—|~)\s*)(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])(?![\d-])"
)
# 单写的「11-18 起」「12-03 宣布」：只认后面紧跟起止词 / 时刻的，避开「10-12 周」这类区间
_DESC_BARE_MD_RE = re.compile(
    r"(?<![\d\-/.:])(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])(?=\s*(?:起|前|至|到|截止|宣布|发布|上线|\d{1,2}:\d\d))"
)


def zh_desc_dates(text: str) -> str:
    """中文描述素材里的 ISO 日期改成 M/D（同年省年份）。"""
    if not text:
        return text
    year = today_local().year

    def iso(m: re.Match) -> str:
        y, mo, d = m.groups()
        md = f"{int(mo)}/{int(d)}"
        return md if int(y) == year else f"{y}/{md}"

    text = _DESC_ISO_RE.sub(iso, text)
    text = _DESC_RANGE_MD_RE.sub(lambda m: f"{m.group(1)}{int(m.group(2))}/{int(m.group(3))}", text)
    return _DESC_BARE_MD_RE.sub(lambda m: f"{int(m.group(1))}/{int(m.group(2))}", text)


def _desc_dup(chunk: str, used: list[str]) -> bool:
    """新句子是不是已用句子的重复：字符二元组包含度 ≥ 0.8 视为同一句。

    描述素材来自 highlight / content / conditions，同一件事常被两处各写一遍
    （「Join the AMD AI Developer Program free.」紧跟在带金额的同一句后面），
    以前直接拼接，SERP 描述里就出现重复句。只跟已经收进描述的句子比：
    短句完全被长句包含、或两句话几乎一字不差时才丢，正常的补充条件不受影响。
    """
    cur = _bigrams(chunk)
    if len(cur) < 8:
        return False
    for prev in used:
        prev_bg = _bigrams(prev)
        # 太短的句子（「Ended.」）跟任何长句都容易「包含」，不足以判重
        if len(prev_bg) < 8:
            continue
        if len(cur & prev_bg) / min(len(cur), len(prev_bg)) >= 0.8:
            return True
    return False


def _desc_render(chunks: list[str], is_en: bool, dmin: int, dmax: int, count: bool = True,
                 allow_fragments: bool = False) -> str:
    """把已切好的句子拼成描述（整句 → 完整分句 → 完整词），不负责去重。"""
    end = "." if is_en else "。"
    if not chunks:
        return ""
    desc = ""
    used = 0
    for chunk in chunks:
        cand = _desc_close(_desc_join(desc, chunk, end, is_en), end)
        if len(cand) > dmax:
            break
        desc, used = cand, used + 1
    if used >= len(chunks) or len(desc) >= dmax:
        if count:
            _DESC_STATS["sentence"] += 1
        return _desc_repair(desc or chunks[0][: dmax - 1], end)

    # 整句补到下限：能整句装下就整句，装不下用这一句最长的完整分句（括号引号内不切）
    idx = used
    clause_at = None
    while idx < len(chunks) and len(desc) < dmin:
        desc, used_clause = _desc_fill(desc, chunks[idx], end, is_en, dmax, strict_zh=True)
        if used_clause and clause_at is None:
            clause_at = idx
        idx += 1
        if len(desc) >= dmin:
            if count:
                _DESC_STATS["clause" if used_clause else "sentence"] += 1
            return _desc_repair(desc, end)
    # 词边界补用哪一句：用过分句的话，从它的下一句起（避免把同一句的开头再写一遍）；
    # 一句都没用上就从第一句装不下的那句起
    idx = (clause_at + 1) if clause_at is not None else used

    # 还不到下限：按词收边补足。从第一句没能整句塞进去的那句起往后找，
    # 先要求「有内容」的增量，仍不到下限再放宽到任意增量（都落在完整词上，末尾虚词已去掉）
    word_used = False
    for min_add in (_DESC_ADD_WORD, 1):
        for j in range(max(idx, 0), len(chunks)):
            if len(desc) >= dmin:
                break
            room = dmax - (len(desc) + len(end) + (1 if is_en else 0))
            if room < 8:
                break
            piece = _desc_soft_cut(chunks[j], room, end, clause_only=not allow_fragments)
            core = piece.strip(" 。.，,")
            if not core or core in desc:
                continue
            cand = _desc_close(_desc_join(desc, piece, end, is_en), end)
            if len(cand) - len(desc) >= min_add and len(cand) > len(desc):
                desc = cand
                word_used = True
        if len(desc) >= dmin:
            break
    if count:
        _DESC_STATS["word" if word_used else "sentence"] += 1
    return _desc_repair(desc, end)


def seo_description(*parts: str, budget_extra: int = 0) -> str:
    """详情页 meta description：导语打头，补到该语言的预算并以句末标点收尾。

    中文预算 60–85 字（Google 中文 SERP 约 78 个全角字就截断），英文 120–156 字符；
    句子里重复的内容先按 _desc_dup() 去掉，再按整句 / 完整分句 / 完整词收口。

    1. 素材按句末标点切句，整句往描述里加，最后一整句使总长超过上限就停在那里；
    2. 不足下限就往后再补：整句装得下用整句，装不下用那一句最长的完整分句
       （括号、引号内部不切）；
    3. 仍然不到下限才按词收边（英文落在完整词上，末尾虚词去掉），绝不出省略号；
    4. 结尾一律是句末标点，中文的「；」「：」换成「。」。

    素材本来就是「亮点 + 正文」，同一件事常被两处各写一遍；先去掉近似重复句。
    去掉之后如果凑不够下限（有的归档条目全文只有两句），再退回未去重的素材，
    宁可重复一句也不能把描述写成半句。
    """
    is_en = CUR_LANG == "en"
    end = "." if is_en else "。"
    dmin, dmax = _DESC_LIMITS["en" if is_en else "zh"]
    dmax += budget_extra
    if not is_en:
        parts = tuple(zh_desc_dates(x) for x in parts)
    chunks = [c for c in (_desc_finish(x, end) for x in _desc_chunks(parts, is_en)) if c]
    if not chunks:
        return ""
    # 第一句是导语（highlight），永远保留：它决定了描述的开头，也是搜索摘要里最该出现的一句。
    # 只去掉后面与它重复的正文句；反过来把导语当重复删掉，描述会从正文中段起头。
    kept: list[str] = [chunks[0]]
    for chunk in chunks[1:]:
        if not _desc_dup(chunk, kept):
            kept.append(chunk)
    desc = _desc_render(kept, is_en, dmin, dmax)
    if len(desc) < dmin and len(kept) < len(chunks):
        alt = _desc_render(chunks, is_en, dmin, dmax, count=False)
        if len(alt) > len(desc):
            desc = alt
    if len(desc) < dmin:
        # 连完整分句都凑不齐时才退到按词收边（可能留下半句，但总比空描述好）
        desc = _desc_render(chunks if len(kept) < len(chunks) else kept, is_en, dmin, dmax,
                            count=False, allow_fragments=True)
    return desc


def desc_fit_budget(desc: str, dmax: int, is_en: bool) -> str:
    """兜底：描述超过上限时收进预算，开头不变，只去掉尾部（不出省略号、不切半词）。

    依次试：最后一个整句 → 最后一个完整分句（跳过千分位 / 时刻）→ 完整词；
    取第一个不短于下限的结果，都不够下限就取其中最长的。英文句点只认后面是空格的
    （$0.5、btc.com 里的点不是句末）。"""
    if len(desc) <= dmax:
        return desc
    end = "." if is_en else "。"
    dmin = _DESC_LIMITS["en" if is_en else "zh"][0]
    cands: list[str] = []
    ends = [
        i for i in range(min(len(desc), dmax))
        if desc[i] in _DESC_ENDERS and (not is_en or desc[i] not in ".!?" or desc[i + 1: i + 2] in (" ", ""))
    ]
    if ends:
        cands.append(_desc_repair(desc[: ends[-1] + 1], end))
    marks = [m.start() for m in _desc_clause_cuts(desc[: dmax - len(end)])]
    if marks:
        cands.append(_desc_repair(desc[: marks[-1]].rstrip(), end))
    cands.append(_desc_repair(_desc_soft_cut(desc, dmax - len(end), end), end))
    cands = [c for c in cands if c and len(c) <= dmax]
    if not cands:
        return desc[: dmax]
    for c in cands:
        if len(c) >= dmin:
            return c
    return max(cands, key=len)


def fit_description(text: str) -> str:
    """分类 / 指南 / 汇总 / 归档页的 meta description：超过 156 字才收短，不足的原样保留。

    收短走 seo_description() 同一套整句 / 完整分句收口（不出省略号、不切半词），
    只用原文里已有的句子，不另写文案；描述收口计数器不受影响（那是详情页的统计）。
    """
    raw = str(text or "")
    text = re.sub(r"\s+", " ", raw).strip()
    if len(text) <= _DESC_MAX:
        return raw
    is_en = CUR_LANG == "en"
    end = "." if is_en else "。"
    desc = ""
    kept = [c for c in (_desc_finish(x, end) for x in _desc_chunks((text,), is_en)) if c]
    idx = 0
    for idx, chunk in enumerate(kept):
        cand = _desc_close(_desc_join(desc, chunk, end, is_en), end)
        if len(cand) > _DESC_MAX:
            break
        desc = cand
    else:
        idx = len(kept)
    # 不足 120 字时只用下一句里「完整的分句」补（括号引号内不切），不按词硬切：
    # 「这一页把。」这种半截宁可不要，短一点只在构建里提示
    if len(desc) < _DESC_MIN and idx < len(kept):
        desc, _ = _desc_fill(desc, kept[idx], end, is_en, _DESC_MAX)
    if not desc:
        desc = _desc_soft_cut(kept[0], _DESC_MAX - 1, end) if kept else ""
    return _desc_repair(desc, end)


def deal_meta_desc(deal: dict, en: dict, is_en: bool, ended_prefix: str = "") -> str:
    """详情页 meta description：数据里手写的 meta_desc（英文侧 meta_desc_en）优先，没写才由导语拼。

    2026-12-09：搜索摘要与卡片导语解耦——highlight 同时是详情页第一段和卡片摘要，想把搜索
    摘要换个说法（问句 / 答案前置、补上「谁能开」）又不动页面文案，就在 md 里写 meta_desc。
    手写值也守同一套预算：超过 120–156 字符才按整句收口，结尾缺句末标点补一个。
    """
    custom = re.sub(r"\s+", " ", str((en.get("meta_desc") if is_en else deal.get("meta_desc")) or "")).strip()
    if custom:
        end = "." if is_en else "。"
        dmax = _DESC_LIMITS["en" if is_en else "zh"][1] + len(ended_prefix)
        if ended_prefix:
            custom = ended_prefix + custom
        if custom[-1] not in _DESC_ENDERS:
            custom = _desc_repair(custom, end)
        return desc_fit_budget(custom, dmax, is_en) if len(custom) > dmax else custom
    pick = (lambda key: en.get(key) or deal.get(key) or "") if is_en else (lambda key: deal.get(key) or "")
    parts: tuple[str, ...] = (
        ended_prefix + pick("highlight"), pick("content"), pick("conditions"),
        strip_region_bracket(pick("regions")),
    )
    return seo_description(*parts, budget_extra=len(ended_prefix) if is_en else 0)


# ------------------------------------------- 合规页面（/about/ /privacy/ /disclosure/）
# AdSense 审核要求的几个静态页：纯静态生成，面包屑 + canonical + hreflang + WebPage
# 结构化数据；页脚只加一行「关于 · 隐私 · 披露」文字链接，不写免责长句。


def legal_path(kind: str, lang: str) -> str:
    """合规页的相对路径：中文 /about/，英文 /en/about/。"""
    return ("en/" if lang == "en" else "") + kind + "/"


def legal_footer(lang: str) -> str:
    """页脚那一行极简文字链接（首页 / 分类页 / 详情页 / 合规页 / 指南页共用）。

    2026-12-04：原先最前面的「实操指南 / Guides」入口已按 Jun 要求下线（顶栏胶囊保留）。
    末尾的「Cookie 设置」沿用同一行小字，不额外占高度；它打开同意面板，
    面板本身是 position: fixed 的抽屉，打开前后都不推动页面（零 CLS）。
    """
    is_en = lang == "en"
    sep = '<span class="foot-legal-sep" aria-hidden="true">·</span>'
    links = sep.join(
        f'<a href="/{e(legal_path(kind, lang))}">{e(U[key][1] if is_en else U[key][0])}</a>'
        for kind, key in LEGAL_LINKS
    )
    # 只发 consent.min.js 是不够的：开关为 "0" 时页脚入口也得一起收掉，
    # 否则点了没有任何反应（没有可设的类别，面板本身也不必存在）。
    cookie = (
        f'<button class="foot-cookie" type="button" data-consent-open '
        f'{al(*U["cookie_settings_aria"])}>{e(ui("cookie_settings"))}</button>'
        if CONSENT_REQUIRED == "1" else ""
    )
    # 2026-12-10 站长：「页脚加友链两个字就行了 放备案号前面」——只在法务行尾多这一条链接，
    # 文案、顺序、样式一个都不动（Cookie 设置仍在它前面，备案号仍由 icp_footer 接在后面）。
    links_entry = (
        f'<a href="/{e(legal_path("links", lang))}">'
        f'{e(U["links_nav"][1] if is_en else U["links_nav"][0])}</a>'
    )
    tail = (sep + cookie if cookie else "") + sep + links_entry
    # 2026-12-04 Jun：页脚的「实操指南 / Guides」入口下线（顶栏胶囊保留）
    return (
        f'<span class="foot-legal" {al(*U["legal_nav_aria"])}>'
        f'{links}{tail}</span>'
    )


# 萌国 ICP 备案：链接地址与文案由萌备审核通知给出，全站（中英、四类页脚）共用一处。
ICP_BEIAN_HREF = "https://icp.gov.moe/?keyword=20260970"
ICP_BEIAN_TEXT = "萌ICP备20260970号"


def icp_footer() -> str:
    """页脚紧接合规链接的备案小字（电脑端与手机端都显示，不隐藏）。

    单独一颗 .foot-icp，电脑端/平板/手机都并进页脚同一行末位：手机端（≤768px）
    由 .foot-icp{flex-basis:auto} 跟着版权与合规链接同排，不占第二行，也不挡
    右下角语言切换圆钮（只看更窄的屏才靠 flex-wrap 回落成两行）。
    """
    return (
        f'<span class="foot-icp">'
        f'<a href="{e(ICP_BEIAN_HREF)}" target="_blank" rel="noopener noreferrer">'
        f'{e(ICP_BEIAN_TEXT)}</a></span>'
    )


def render_legal_page(kind: str, lang: str, today) -> str:
    """一条合规页（单语）：顶栏 + 面包屑 + 标题导语 + 分节正文 + 页脚。"""
    set_lang(lang)
    is_en = lang == "en"
    page = LEGAL_PAGES[kind][lang]
    site_name = "CLMOW" if is_en else "CLMOW"
    home = "/en/" if is_en else "/"
    canon = SITE_URL + legal_path(kind, lang)
    other_lang = "zh" if is_en else "en"
    switch_href = "/" + legal_path(kind, other_lang)
    switch_lang = "zh-CN" if is_en else "en"
    switch_aria = ui("page_switch_aria_zh") if is_en else ui("page_switch_aria")
    og_image = OG_IMAGE_EN if is_en else OG_IMAGE

    # 分节可以带第三个元素当锚点 id（目前只有日语外部送信告知用：#ja-external-transmission）；
    # 没有 id 的分节照旧，元素结构与样式一个字不动。
    def _sec_html(sec) -> str:
        sid = f' id="{e(sec[2])}"' if len(sec) > 2 else ""
        return (
            f'<section class="dp-sec"{sid}><h2>{e(sec[0])}</h2>'
            + "".join(f"<p>{e(para)}</p>" for para in sec[1])
            + "</section>"
        )

    sections = "".join(_sec_html(sec) for sec in page["sections"])

    ld = ld_json(
        [
            {
                "@context": "https://schema.org",
                "@type": "WebPage",
                "@id": canon + "#webpage",
                "url": canon,
                "name": page["title"],
                "description": page["desc"],
                "inLanguage": "en" if is_en else "zh-CN",
                "isPartOf": {"@type": "WebSite", "@id": SITE_WEB_ID},
                "breadcrumb": {"@id": canon + "#breadcrumb"},
                "dateModified": page.get("updated") or LEGAL_UPDATED,
            },
            {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "@id": canon + "#breadcrumb",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": ui("dp_crumb_home"),
                        "item": SITE_URL + ("en/" if is_en else ""),
                    },
                    {"@type": "ListItem", "position": 2, "name": page["h1"], "item": canon},
                ],
            },
        ],
        indent=2,
    )

    return f"""<!DOCTYPE html>
<html lang="{"en" if is_en else "zh-CN"}" data-lang="{"en" if is_en else "zh"}" data-today="{today.isoformat()}" data-consent-required="{CONSENT_REQUIRED}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content">
{security_meta()}
<title>{e(page["title"])}</title>
<meta name="description" content="{e(page["desc"])}">
<meta name="author" content="{site_name}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#FAF4EC">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="{HREFLANG_ZH}" href="{SITE_URL + legal_path(kind, "zh")}">
<link rel="alternate" hreflang="en" href="{SITE_URL + legal_path(kind, "en")}">
<link rel="alternate" hreflang="x-default" href="{SITE_URL + legal_path(kind, "en")}">

<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_WEB_NAME}">
<meta property="og:locale" content="{"en_US" if is_en else "zh_CN"}">
<meta property="og:locale:alternate" content="{"zh_CN" if is_en else "en_US"}">
<meta property="og:title" content="{e(page["title"])}">
<meta property="og:description" content="{e(page["desc"])}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og_image}?v={OG_IMAGE_VER}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/jpeg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(page["title"])}">
<meta name="twitter:description" content="{e(page["desc"])}">
<meta name="twitter:image" content="{og_image}?v={OG_IMAGE_VER}">
<meta name="twitter:image:alt" content="{e(page["title"])}">

<link rel="icon" href="/favicon.ico?v=2" sizes="any">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16x16.png?v=2">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32x32.png?v=2">
<link rel="icon" type="image/png" sizes="48x48" href="/assets/favicon-48x48.png?v=2">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png?v=2">
<link rel="manifest" href="/manifest.webmanifest?v=2">
<link rel="stylesheet" href="/assets/css/style.min.css?v={asset_ver('assets/css/style.min.css')}">
<link rel="stylesheet" href="/assets/css/detail.min.css?v={asset_ver('assets/css/detail.min.css')}">
{consent_css_link()}

<script type="application/ld+json">
{ld}
</script>
{adsense_head()}
</head>
<body class="dp">

{sprite_svg(("chevron",))}
{vector_defs()}

<header class="topbar">
  <div class="shell topbar-in">
    <a class="brand" href="{home}" {al(*U['brand_aria'])}>
      <picture class="brand-pic">
        <source srcset="/assets/brand/wordmark-8544e783.webp" type="image/webp">
        <img class="brand-logo" src="/assets/brand/wordmark-2fb5d7b5.png" alt="CLMOW"
             width="333" height="156" decoding="async">
      </picture>
    </a>
    <div class="dp-top">
      {dp_guides_pill()}
    </div>
  </div>
</header>
{dp_float_html(switch_href, switch_lang, switch_aria)}

<main id="top">
  <div class="shell dp-wrap">
    <nav class="dp-crumbs" {al(*U['dp_crumb_aria'])}>
      <a href="{home}">{ui('dp_crumb_home')}</a>
      <span class="dp-sep" aria-hidden="true">/</span>
      <span class="dp-cur">{e(page["h1"])}</span>
    </nav>

    <article class="dp-card">
      <h1 class="dp-title">{e(page["h1"])}</h1>
      <p class="legal-lead">{e(page["lead"])}</p>
      <p class="legal-stamp">{ui('legal_updated', d=page.get('updated') or LEGAL_UPDATED)}</p>
    </article>

    {sections}

    <nav class="dp-nav" aria-label="{e(ui('legal_nav_aria'))}">
      <a class="dp-nav-home" href="{home}">{ui('dp_back')}</a>
      {"".join(f'<a href="/{e(legal_path(kind2, lang))}">{e(U[key][1] if is_en else U[key][0])}</a>' for kind2, key in LEGAL_LINKS if kind2 != kind)}
    </nav>
  </div>
</main>

<footer>
  <div class="shell foot-line">
    <span class="foot-brand">{ui('foot_brand', y=today.year)}</span>
    {legal_footer(lang)}
    {icp_footer()}
  </div>
</footer>

{consent_js()}
</body>
</html>
"""


def write_legal_pages(today) -> int:
    """写 6 个合规页：/about/ /privacy/ /disclosure/ 与 /en/ 下的三份。"""
    count = 0
    for kind in LEGAL_PAGES:
        for lang, base in (("zh", ROOT), ("en", ROOT / "en")):
            out = base / kind / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(
                compact_html(render_legal_page(kind, lang, today)), encoding="utf-8"
            )
            count += 1
    return count


# ------------------------------------------- 友情链接页（/links/ 与 /en/links/）
# 2026-12-10 建设：整页版式照 Hark 出的预览（站长看过并认可，只改逻辑）。与预览不同的三处
# 已定口径：示例占位站全删、首条放真站（冷川档案馆）；「写信申请」换成表单直投现有 GAS
# （Deal Hunter Submit，字段照对方友链表的四项）；不写联系邮箱。
# 样式全部 .fl- 前缀、随页面内联，全站 style.min.css / detail.min.css 一个字都不动。
# 2026-12-10 站长点名（手机截图）：≤768px 头图区 H1（友情链接 / Links）在左、CLMOW 标志在右
# 同一行并排，标志缩到与标题行相称（120px 宽 ≈ 29px 高，与 23px 的 H1 行同高）；桌面端仍是
# flex 一行、标志 240px，一个字不动。手机端靠 display:contents 把文案 div 拆成 grid 项：H1 与标志
# 进第 1 行，导语与计数各占整行；老浏览器不认 contents 时退回「左文案块 / 右标志」两列，同样并排。
# 注意：<style> 里的内容会被英文页中文兜底扫描当成可见文字，所以这段 CSS 不能写中文注释。

LINKS_CSS = """<style>
.fl-hero{position:relative;display:flex;align-items:center;gap:20px;margin:6px 0 30px;padding:4px 0}
.fl-hero h1{font-size:26px;line-height:1.25;margin:0 0 6px;color:var(--ink);letter-spacing:-.01em}
.fl-hero p{margin:0;color:var(--ink-2);font-size:14.5px;line-height:1.7}
.fl-hero .fl-cnt{margin-top:8px;font-size:12px;color:var(--ink-4)}
.fl-logo{flex:0 0 auto;width:240px;height:auto;margin-left:auto;transform:rotate(-3deg);filter:drop-shadow(0 6px 14px rgba(154,74,16,.14))}
.fl-h2{font-size:13px;font-weight:700;color:var(--ink-3);margin:0 0 12px;letter-spacing:.02em}
.fl-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-bottom:36px}
.fl-card{display:flex;align-items:center;gap:12px;padding:14px;border-radius:var(--r-md);background:var(--card);box-shadow:var(--shadow-1);color:inherit;text-decoration:none;transition:transform .15s,box-shadow .15s;min-width:0}
.fl-card:hover{transform:translateY(-2px);box-shadow:var(--shadow-2)}
.fl-ic{flex:0 0 40px;width:40px;height:40px;border-radius:12px;overflow:hidden;display:grid;place-items:center;background:var(--accent-soft);font-weight:700;font-size:17px;color:var(--accent-text)}
.fl-ic img{width:40px;height:40px;object-fit:cover;display:block}
.fl-ic .fav-fallback{display:grid;place-items:center;width:100%;height:100%;font-weight:700;font-size:17px;color:var(--accent-text)}
.fl-tx{display:flex;flex-direction:column;min-width:0;flex:1}
.fl-n{font-size:15px;font-weight:700;color:var(--ink);display:flex;align-items:center;gap:6px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.fl-tag{font-style:normal;font-size:11px;font-weight:600;color:var(--ink-4)}
.fl-d{font-size:13px;line-height:1.55;color:var(--ink-2);margin-top:2px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.fl-u{font-size:11.5px;color:var(--ink-4);margin-top:3px;font-family:var(--mono);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.fl-ar{flex:0 0 12px;width:12px;height:12px;color:var(--ink-4);align-self:flex-start;margin-top:4px}
.fl-card.is-empty{background:transparent;box-shadow:none;outline:1.5px dashed var(--line-2);outline-offset:-1.5px}
.fl-card.is-empty:hover{transform:none;outline-color:var(--tan-mid)}
.fl-card.is-empty .fl-n{color:var(--ink-3)}
.fl-sheep-s{flex:0 0 40px;width:40px;height:auto;margin:0;transform:rotate(-6deg)}
.fl-apply{position:relative;overflow:hidden;border-radius:var(--r-lg);background:var(--bg-deep);padding:22px 182px 22px 22px;margin-bottom:28px}
.fl-apply ol{margin:0 0 16px;padding-left:20px;color:var(--ink-2);font-size:14px;line-height:1.8}
.fl-info{display:grid;grid-template-columns:auto 1fr;gap:6px 14px;font-size:13.5px;margin:0 0 14px}
.fl-info dt{color:var(--ink-4)}
.fl-info dd{margin:0;color:var(--ink);font-family:var(--mono);font-size:12.5px;word-break:normal;overflow-wrap:break-word;line-height:1.7}
.fl-info dd.fl-desc{font-family:var(--font);font-size:13.5px;line-height:1.75}
.fl-btns{display:flex;flex-wrap:wrap;gap:10px}
.fl-btn{display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 16px;border-radius:999px;border:0;background:var(--accent-strong);color:#fff;font:600 13.5px var(--font);cursor:pointer}
.fl-btn.ghost{background:transparent;color:var(--accent-strong);box-shadow:inset 0 0 0 1.5px var(--tan-mid)}
.fl-btn:disabled{opacity:.6;cursor:default}
.fl-form{margin:16px 0 0;max-width:520px;display:grid;gap:10px}
.fl-form[hidden]{display:none}
.fl-f{display:grid;gap:4px}
.fl-f label{font-size:12.5px;font-weight:600;color:var(--ink-3)}
.fl-f input,.fl-f textarea{width:100%;box-sizing:border-box;padding:9px 11px;border-radius:10px;border:1.5px solid var(--line-2);background:var(--card);font:400 14px/1.5 var(--font);color:var(--ink)}
.fl-f input:focus,.fl-f textarea:focus{outline:none;border-color:var(--accent-strong)}
.fl-f textarea{resize:vertical;min-height:60px}
.fl-hint{font-size:11.5px;color:var(--ink-4);line-height:1.5}
.fl-msg{margin:0;font-size:13px;color:var(--ink-2);min-height:1.2em;line-height:1.6}
.fl-msg.ok{color:var(--accent-text)}
.fl-msg.err{color:#B42318}
.fl-hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.fl-peek{position:absolute;right:12px;bottom:12px;width:150px;height:auto;transform:rotate(-8deg);pointer-events:none}
.fl-apply.is-form .fl-peek{display:none}
@media (max-width:768px){
 .fl-hero{display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;column-gap:12px;row-gap:5px;margin:6px 0 22px;padding:0}
 .fl-hero>div{display:contents}
 .fl-hero h1{grid-column:1;grid-row:1;font-size:23px;line-height:1.3;margin:0}
 .fl-hero p{grid-column:1/-1}
 .fl-logo{grid-column:2;grid-row:1;width:120px;margin:0;justify-self:end;align-self:center}
 .fl-hero .fl-cnt{margin-top:1px}
 .fl-grid{grid-template-columns:1fr;gap:10px;margin-bottom:28px}
 .fl-apply{padding:18px 18px 22px}
 /* 2026-12-10: keep the bottom-right sheep fully inside the card on phones.
    It used to sit at right:-10/bottom:-26 and got clipped by overflow:hidden.
    The card keeps a bottom band for it so type and buttons are never covered. */
 .fl-apply:not(.is-form){padding-bottom:118px}
 .fl-peek{width:88px;right:18px;bottom:12px}
}
</style>"""

# 「提交申请」表单：纯原生 fetch 直投现有 GAS（和首页投稿弹窗同一个端点、同一套字段与
# 防刷：蜜罐 hp_x7 + 停留时长 elapsed_ms + 5 秒客户端冷却）。CFG 由渲染时按页面语言注入。
# 成功才清空并收起表单；GAS 的服务端去重（同一链接 30 分钟）会让重复提交直接回 ok。
LINKS_FORM_JS = """<script>
(function(){
  var CFG=__CFG__;
  var panel=document.getElementById("fl-apply");
  var openBtn=document.getElementById("fl-open");
  var form=document.getElementById("fl-form");
  if(!panel||!openBtn||!form)return;
  var sendBtn=document.getElementById("fl-send");
  var closeBtn=document.getElementById("fl-close");
  var msg=document.getElementById("fl-msg");
  var hpEl=document.getElementById("fl-hp");
  var openedAt=Date.now();
  /* 5 秒防重复冷却（照首页 app.js）：起点存 sessionStorage，刷新也还在，只有请求失败才清零。 */
  var SENT_KEY="fl_last_sent";
  var COOLDOWN_MS=5000;
  function readSentAt(){try{var v=parseInt(sessionStorage.getItem(SENT_KEY),10);return isNaN(v)?0:v;}catch(e){return 0;}}
  var lastSentAt=readSentAt();
  function writeSentAt(t){lastSentAt=t;try{if(t)sessionStorage.setItem(SENT_KEY,String(t));else sessionStorage.removeItem(SENT_KEY);}catch(e){}}
  function say(text,cls){msg.textContent=text;msg.className="fl-msg"+(cls?" "+cls:"");}
  function openForm(){
    form.hidden=false;panel.classList.add("is-form");openBtn.hidden=true;openBtn.setAttribute("aria-expanded","true");openedAt=Date.now();
    if(window.matchMedia("(min-width:769px)").matches){var first=form.querySelector("input");if(first)first.focus();}
  }
  function closeForm(){form.hidden=true;panel.classList.remove("is-form");openBtn.hidden=false;openBtn.setAttribute("aria-expanded","false");}
  openBtn.addEventListener("click",openForm);
  closeBtn.addEventListener("click",function(){closeForm();say("");});
  function val(id){var el=document.getElementById(id);return el?(el.value||"").trim():"";}
  sendBtn.addEventListener("click",function(){
    if(sendBtn.disabled)return;
    if(Date.now()-lastSentAt<COOLDOWN_MS){say(CFG.wait,"err");return;}
    var name=val("fl-name"),url=val("fl-url"),logo=val("fl-logo"),desc=val("fl-desc");
    if(!name||!url){say(CFG.need,"err");return;}
    var notes=(logo?CFG.logo+logo+"\\n":"")+(desc?CFG.desc+desc:"");
    var body=new URLSearchParams();
    body.set("name",name);body.set("url",url);body.set("region",CFG.region);
    body.set("notes",notes);body.set("lang",CFG.lang);
    body.set("hp_x7",hpEl?hpEl.value:"");
    body.set("elapsed_ms",String(Date.now()-openedAt));
    sendBtn.disabled=true;writeSentAt(Date.now());say(CFG.sending,"");
    fetch(CFG.endpoint,{method:"POST",mode:"cors",headers:{"Content-Type":"text/plain;charset=utf-8"},body:body.toString()})
      .then(function(r){return r.json();})
      .then(function(d){
        sendBtn.disabled=false;
        if(d&&d.ok){form.reset();closeForm();say(CFG.ok,"ok");return;}
        /* 失败允许立即重试；限流 / 忙 / 太快 → 「请等几秒」，其余（网络、额度、发信失败）→「检查网络」 */
        writeSentAt(0);
        var code=d&&d.error;
        say(code==="rate_limited"||code==="busy"||code==="too_fast"?CFG.wait:CFG.fail,"err");
      })
      .catch(function(){sendBtn.disabled=false;writeSentAt(0);say(CFG.fail,"err");});
  });
})();
</script>"""


def links_card(site: dict, lang: str) -> str:
    """一张友链卡：本地图标 + 站名 + 一句简介 + 站点地址，整卡新标签打开的 dofollow 直链。

    rel 只写 noopener（新标签的安全要求），刻意不加 nofollow / sponsored——友链就是要传权重。
    图标本地存一份；加载失败按全站惯例退成首字母块（DP_FAV_JS）。
    """
    pick = 1 if lang == "en" else 0
    name = str(site["name"][pick])
    monogram = e(name[:1])
    return (
        f'<a class="fl-card" href="{e(site["url"])}" target="_blank" rel="noopener">'
        f'<span class="fl-ic"><img src="{e(site["logo"])}" width="40" height="40" alt="" '
        f'loading="lazy" decoding="async" '
        f'onerror="window.__favFallback&&window.__favFallback(this)">'
        f'<span class="fav-fallback" style="display:none" aria-hidden="true">{monogram}</span></span>'
        f'<span class="fl-tx"><span class="fl-n">{e(name)}'
        f'<em class="fl-tag">{e(str(site["tag"][pick]))}</em></span>'
        f'<span class="fl-d">{e(str(site["desc"][pick]))}</span>'
        f'<span class="fl-u">{e(str(site["display"]))}</span></span>'
        '<svg class="fl-ar" viewBox="0 0 12 12" aria-hidden="true"><path d="M3.5 8.5 8.5 3.5M4.5 3.5h4v4" '
        'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" '
        'stroke-linejoin="round"/></svg></a>'
    )


def render_links_page(lang: str, today) -> str:
    """一页友链（单语）：面包屑 + 头图区 + 友链卡片 + 申请友链（表单 + 复制本站信息）+ 页脚。"""
    set_lang(lang)
    is_en = lang == "en"
    page = LINKS_PAGE[lang]
    form = page["form"]
    site_name = "CLMOW" if is_en else "CLMOW"
    home = "/en/" if is_en else "/"
    canon = SITE_URL + legal_path("links", lang)
    other_lang = "zh" if is_en else "en"
    switch_href = "/" + legal_path("links", other_lang)
    switch_lang = "zh-CN" if is_en else "en"
    switch_aria = ui("page_switch_aria_zh") if is_en else ui("page_switch_aria")
    og_image = OG_IMAGE_EN if is_en else OG_IMAGE
    # 本站四项里的「简介」直接取首页 meta description（中英各一版），不另写一份
    meta_desc = EN_DESC if is_en else ZH_DESC
    # 英文一个站时用单数（"1 site" 而不是 "1 sites"）
    count_tpl = page.get("count_one") if (is_en and len(LINKS_SITES) == 1) else None
    count_line = (
        (count_tpl or page["count"]).format(n=len(LINKS_SITES))
        + " · " + page["updated"].format(d=LINKS_UPDATED)
    )
    cards = "".join(links_card(site, lang) for site in LINKS_SITES)
    empty_name, empty_desc = page["empty"]
    own_vals = [meta_desc if value is None else str(value) for _label, value, _cls in page["own"]]
    own = "".join(
        f'<dt>{e(label)}</dt>'
        + (f'<dd class="{cls}">{e(val)}</dd>' if cls else f'<dd>{e(val)}</dd>')
        for (label, _value, cls), val in zip(page["own"], own_vals)
    )
    # 一键复制的四行：名称 / 链接 / Logo / 简介（顺序照对方友链表，粘过去一格一行）
    copy_attr = e("\n".join(own_vals)).replace("\n", "&#10;")

    def field(i: int, fid: str, multiline: bool = False, maxlen: int = 200) -> str:
        labels, hints, phs = form["labels"], form["hints"], form["placeholders"]
        if multiline:
            ctl = (
                f'<textarea id="fl-{fid}" rows="2" maxlength="{maxlen}" '
                f'placeholder="{e(phs[i])}"></textarea>'
            )
        else:
            ctl = (
                f'<input id="fl-{fid}" type="text" maxlength="{maxlen}" autocomplete="off" '
                f'spellcheck="false" placeholder="{e(phs[i])}">'
            )
        return (
            f'<div class="fl-f"><label for="fl-{fid}">{e(labels[i])}</label>{ctl}'
            f'<span class="fl-hint">{e(hints[i])}</span></div>'
        )

    # 站名前端就卡 80：服务端 MAX_NAME=80（docs/apps-script-submit.gs）会静默截断，两头对齐才不丢字
    fields = field(0, "name", maxlen=80) + field(1, "url") + field(2, "logo") + field(3, "desc", True)
    js_cfg = json.dumps(
        {
            "endpoint": SUBMIT_ENDPOINT,
            "lang": lang,
            "region": form["region"],
            "need": form["need"],
            "sending": form["sending"],
            "ok": form["ok"],
            "fail": form["fail"],
            "wait": form["wait"],
            "logo": form["notes_logo"],
            "desc": form["notes_desc"],
        },
        ensure_ascii=False,
    )
    form_js = LINKS_FORM_JS.replace("__CFG__", js_cfg)

    ld = ld_json(
        [
            {
                "@context": "https://schema.org",
                "@type": "WebPage",
                "@id": canon + "#webpage",
                "url": canon,
                "name": page["title"],
                "description": page["desc"],
                "inLanguage": "en" if is_en else "zh-CN",
                "isPartOf": {"@type": "WebSite", "@id": SITE_WEB_ID},
                "breadcrumb": {"@id": canon + "#breadcrumb"},
                "dateModified": LINKS_UPDATED,
            },
            {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "@id": canon + "#breadcrumb",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": ui("dp_crumb_home"),
                        "item": SITE_URL + ("en/" if is_en else ""),
                    },
                    {"@type": "ListItem", "position": 2, "name": page["h1"], "item": canon},
                ],
            },
        ],
        indent=2,
    )

    return f"""<!DOCTYPE html>
<html lang="{"en" if is_en else "zh-CN"}" data-lang="{"en" if is_en else "zh"}" data-today="{today.isoformat()}" data-consent-required="{CONSENT_REQUIRED}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content">
{security_meta()}
<title>{e(page["title"])}</title>
<meta name="description" content="{e(page["desc"])}">
<meta name="author" content="{site_name}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#FAF4EC">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="{HREFLANG_ZH}" href="{SITE_URL + legal_path("links", "zh")}">
<link rel="alternate" hreflang="en" href="{SITE_URL + legal_path("links", "en")}">
<link rel="alternate" hreflang="x-default" href="{SITE_URL + legal_path("links", "en")}">

<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_WEB_NAME}">
<meta property="og:locale" content="{"en_US" if is_en else "zh_CN"}">
<meta property="og:locale:alternate" content="{"zh_CN" if is_en else "en_US"}">
<meta property="og:title" content="{e(page["title"])}">
<meta property="og:description" content="{e(page["desc"])}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og_image}?v={OG_IMAGE_VER}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/jpeg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(page["title"])}">
<meta name="twitter:description" content="{e(page["desc"])}">
<meta name="twitter:image" content="{og_image}?v={OG_IMAGE_VER}">
<meta name="twitter:image:alt" content="{e(page["title"])}">

<link rel="icon" href="/favicon.ico?v=2" sizes="any">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16x16.png?v=2">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32x32.png?v=2">
<link rel="icon" type="image/png" sizes="48x48" href="/assets/favicon-48x48.png?v=2">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png?v=2">
<link rel="manifest" href="/manifest.webmanifest?v=2">
<link rel="stylesheet" href="/assets/css/style.min.css?v={asset_ver('assets/css/style.min.css')}">
<link rel="stylesheet" href="/assets/css/detail.min.css?v={asset_ver('assets/css/detail.min.css')}">
{consent_css_link()}
<meta name="dh-copy" content="{e(page["copy_done"])}|{e(page["copy_manual"])}">
<script src="/assets/js/copy.min.js?v={asset_ver('assets/js/copy.min.js')}" defer></script>
{LINKS_CSS}

<script type="application/ld+json">
{ld}
</script>
{adsense_head()}
</head>
<body class="dp">

{sprite_svg(("chevron",))}
{vector_defs()}

<header class="topbar">
  <div class="shell topbar-in">
    <a class="brand" href="{home}" {al(*U['brand_aria'])}>
      <picture class="brand-pic">
        <source srcset="/assets/brand/wordmark-8544e783.webp" type="image/webp">
        <img class="brand-logo" src="/assets/brand/wordmark-2fb5d7b5.png" alt="CLMOW"
             width="333" height="156" decoding="async">
      </picture>
    </a>
    <div class="dp-top">
      {dp_guides_pill()}
    </div>
  </div>
</header>
{dp_float_html(switch_href, switch_lang, switch_aria)}

<main id="top">
  <div class="shell dp-wrap">
    <nav class="dp-crumbs" {al(*U['dp_crumb_aria'])}>
      <a href="{home}">{ui('dp_crumb_home')}</a>
      <span class="dp-sep" aria-hidden="true">/</span>
      <span class="dp-cur">{e(page["h1"])}</span>
    </nav>

    <header class="fl-hero">
      <div>
        <h1>{e(page["h1"])}</h1>
        <p>{e(page["lead"])}</p>
        <p class="fl-cnt">{e(count_line)}</p>
      </div>
      <img class="fl-logo" src="/assets/links/bricksub-logo.webp?v={asset_ver('assets/links/bricksub-logo.webp')}" alt="{e(site_name)}"
           width="240" height="62" decoding="async">
    </header>

    <h2 class="fl-h2">{e(page["list_h"])}</h2>
    <div class="fl-grid">
{cards}
<a class="fl-card is-empty" href="#apply">
<img class="fl-sheep-s" src="/assets/links/sheep.webp" alt="" width="40" height="33" loading="lazy" decoding="async">
<span class="fl-tx"><span class="fl-n">{e(empty_name)}</span><span class="fl-d">{e(empty_desc)}</span></span></a>
    </div>

    <h2 class="fl-h2" id="apply">{e(page["apply_h"])}</h2>
    <section class="fl-apply" id="fl-apply">
      <ol>
        {"".join(f"<li>{e(step)}</li>" for step in page["steps"])}
      </ol>
      <dl class="fl-info">
        {own}
      </dl>
      <div class="fl-btns">
        <button class="fl-btn" type="button" id="fl-open" aria-expanded="false" aria-controls="fl-form">{e(page["apply_btn"])}</button>
        <button class="fl-btn ghost url-copy" type="button" data-copy="{copy_attr}">{e(page["copy_btn"])}</button>
      </div>
      <form class="fl-form" id="fl-form" hidden novalidate>
        {fields}
        <div class="fl-btns">
          <button class="fl-btn" type="button" id="fl-send">{e(form["send"])}</button>
          <button class="fl-btn ghost" type="button" id="fl-close">{e(form["close"])}</button>
        </div>
        <p class="fl-msg" id="fl-msg" role="status" aria-live="polite"></p>
      </form>
      <!-- 蜜罐：机器人才会填的陷阱字段，视觉上移出屏幕。写法照首页 #sd-hp（build_site.py 的 sd-form）：
           ① textarea 而不是 input type=text（安卓 Chrome 只按控件类型弹填充辅助栏）；
           ② 没有 label（原来那个「公司/组织」会让 Chrome 地址自动填充当成 organization 字段填上）；
           ③ 不在 <form> 里——安卓 Chrome 的 Autofill 启发式看到 <form> 加这样的框就会填，
           ④ 带密码管理器的四个豁免属性。id 仍是 fl-hp，表单 JS 照旧读它。 -->
      <div class="fl-hp" aria-hidden="true"><textarea id="fl-hp" rows="1" tabindex="-1" autocomplete="off" spellcheck="false" data-lpignore="true" data-1p-ignore data-bwignore data-form-type="other"></textarea></div>
      <img class="fl-peek" src="/assets/links/sheep.webp" alt="" width="150" height="122" loading="lazy" decoding="async">
    </section>
  </div>
</main>

<footer>
  <div class="shell foot-line">
    <span class="foot-brand">{ui('foot_brand', y=today.year)}</span>
    {legal_footer(lang)}
    {icp_footer()}
  </div>
</footer>

{DP_FAV_JS}
{form_js}
{consent_js()}
</body>
</html>
"""


def write_links_pages(today) -> int:
    """写 2 个友链页：/links/ 与 /en/links/（与合规页同一套纯静态写法）。"""
    count = 0
    for lang, base in (("zh", ROOT), ("en", ROOT / "en")):
        out = base / "links" / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(compact_html(render_links_page(lang, today)), encoding="utf-8")
        count += 1
    return count


# ------------------------------------------- 链接合集页（/i/ 与 /en/i/）
# 2026-12-12 点单：Linktree 同款 link-in-bio 合集页——顶部站标 + 站名 + 一句简介，下面竖排大按钮。
# 独立极简页：不进导航、不进 sitemap、不进 /links/；页头页脚沿用站内同一套壳（照 /links/ 的写法）。
# 样式全部 .lb- 前缀、随页面内联，全站 style.min.css / detail.min.css 一个字不动。
# 注意：<style> 里的内容会被英文页中文兜底扫描当成可见文字，所以这段 CSS 不能写中文注释。

LB_CSS = """<style>
/* .dp .shell resets padding to 0, so use a higher-specificity selector for the top gap */
.shell.lb-wrap{max-width:432px;margin:0 auto;padding-top:56px;padding-bottom:48px;text-align:center}
.lb-logo{display:block;width:208px;height:auto;margin:0 auto 22px;transform:rotate(-2deg);filter:drop-shadow(0 6px 14px rgba(154,74,16,.14))}
.lb-name{font-size:21px;line-height:1.3;margin:0;color:var(--ink);letter-spacing:-.01em}
.lb-lead{margin:12px 0 34px;font-size:13.5px;line-height:1.7;color:var(--ink-2)}
.lb-links{display:grid;gap:16px}
.lb-btn{display:flex;align-items:center;justify-content:center;gap:9px;min-height:64px;padding:16px 18px;border-radius:var(--r-md);background:var(--accent-strong);color:#fff;text-decoration:none;font:600 15.5px/1.3 var(--font);box-shadow:var(--shadow-1);transition:transform .15s,box-shadow .15s}
a.lb-btn:hover{transform:translateY(-2px);box-shadow:var(--shadow-2)}
.lb-btn>svg{width:20px;height:20px;flex:0 0 20px}
.lb-btn .lb-t{min-width:0}
.lb-btn .lb-note{font-size:11.5px;font-weight:600;opacity:.85;white-space:nowrap}
.lb-btn.is-soon{background:transparent;color:var(--ink-4);box-shadow:none;outline:1.5px dashed var(--line-2);outline-offset:-1.5px}
/* desktop: centre this screen vertically so no large empty block remains below */
@media (min-width:721px){
 .shell.lb-wrap{min-height:calc(100vh - var(--topbar) - 96px);display:flex;flex-direction:column;justify-content:center;padding-top:48px;padding-bottom:64px}
}
@media (max-width:520px){
 .lb-logo{width:176px;margin-bottom:18px}
 .lb-name{font-size:19px}
 .lb-lead{font-size:13px;margin-bottom:30px}
 .lb-btn{min-height:60px;font-size:15px;padding:15px 16px}
}
</style>"""


def lb_button(link: dict, lang: str, idx: int = 0) -> str:
    """一个竖排大按钮：有 url 的是新标签打开的直链，没有 url 的是虚线占位灰钮。

    加新入口（X、TG 频道……）只往 LINKBIO_LINKS 里加一条，这里不用改。
    标记刻意极简：图标 + 文字 +（可选）小注，整块都可点。
    idx 只用来给 Telegram 图标的渐变 id 编号，同页多个群钮不会撞 id。
    """
    pick = 1 if lang == "en" else 0
    label = str(link["label"][pick])
    note = str(link["note"][pick])
    icon_html = tg_logo_svg(f"lb-tg-g{idx}") if link.get("url") else icon("send")
    inner = (
        f"{icon_html}<span class=\"lb-t\">{e(label)}</span>"
        + (f'<span class="lb-note">{e(note)}</span>' if note else "")
    )
    if link.get("url"):
        return (
            f'<a class="lb-btn" href="{e(str(link["url"]))}" target="_blank" rel="noopener noreferrer">'
            f"{inner}</a>"
        )
    return f'<span class="lb-btn is-soon">{inner}</span>'


def render_linkbio_page(lang: str, today) -> str:
    """一页链接合集（单语）：站标 + 站名 + 一句简介 + 竖排按钮 + 页脚。"""
    set_lang(lang)
    is_en = lang == "en"
    page = LINKBIO_PAGE[lang]
    site_name = "CLMOW" if is_en else "CLMOW"
    home = "/en/" if is_en else "/"
    canon = SITE_URL + legal_path("i", lang)
    other_lang = "zh" if is_en else "en"
    switch_href = "/" + legal_path("i", other_lang)
    switch_lang = "zh-CN" if is_en else "en"
    switch_aria = ui("page_switch_aria_zh") if is_en else ui("page_switch_aria")
    og_image = OG_IMAGE_EN if is_en else OG_IMAGE
    buttons = "".join(lb_button(link, lang, i) for i, link in enumerate(LINKBIO_LINKS))

    ld = ld_json(
        [
            {
                "@context": "https://schema.org",
                "@type": "WebPage",
                "@id": canon + "#webpage",
                "url": canon,
                "name": page["title"],
                "description": page["desc"],
                "inLanguage": "en" if is_en else "zh-CN",
                "isPartOf": {"@type": "WebSite", "@id": SITE_WEB_ID},
                "dateModified": LINKBIO_UPDATED,
            }
        ],
        indent=2,
    )

    return f"""<!DOCTYPE html>
<html lang="{"en" if is_en else "zh-CN"}" data-lang="{"en" if is_en else "zh"}" data-today="{today.isoformat()}" data-consent-required="{CONSENT_REQUIRED}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content">
{security_meta()}
<title>{e(page["title"])}</title>
<meta name="description" content="{e(page["desc"])}">
<meta name="author" content="{site_name}">
<meta name="robots" content="index, follow">
<meta name="theme-color" content="#FAF4EC">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="{HREFLANG_ZH}" href="{SITE_URL + legal_path("i", "zh")}">
<link rel="alternate" hreflang="en" href="{SITE_URL + legal_path("i", "en")}">
<link rel="alternate" hreflang="x-default" href="{SITE_URL + legal_path("i", "en")}">

<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_WEB_NAME}">
<meta property="og:locale" content="{"en_US" if is_en else "zh_CN"}">
<meta property="og:locale:alternate" content="{"zh_CN" if is_en else "en_US"}">
<meta property="og:title" content="{e(page["title"])}">
<meta property="og:description" content="{e(page["desc"])}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og_image}?v={OG_IMAGE_VER}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/jpeg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(page["title"])}">
<meta name="twitter:description" content="{e(page["desc"])}">
<meta name="twitter:image" content="{og_image}?v={OG_IMAGE_VER}">
<meta name="twitter:image:alt" content="{e(page["title"])}">

<link rel="icon" href="/favicon.ico?v=2" sizes="any">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16x16.png?v=2">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32x32.png?v=2">
<link rel="icon" type="image/png" sizes="48x48" href="/assets/favicon-48x48.png?v=2">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png?v=2">
<link rel="manifest" href="/manifest.webmanifest?v=2">
<link rel="stylesheet" href="/assets/css/style.min.css?v={asset_ver('assets/css/style.min.css')}">
<link rel="stylesheet" href="/assets/css/detail.min.css?v={asset_ver('assets/css/detail.min.css')}">
{consent_css_link()}
{LB_CSS}

<script type="application/ld+json">
{ld}
</script>
{adsense_head()}
</head>
<body class="dp">

{sprite_svg(("send",))}
{vector_defs()}

<header class="topbar">
  <div class="shell topbar-in">
    <a class="brand" href="{home}" {al(*U['brand_aria'])}>
      <picture class="brand-pic">
        <source srcset="/assets/brand/wordmark-8544e783.webp" type="image/webp">
        <img class="brand-logo" src="/assets/brand/wordmark-2fb5d7b5.png" alt="CLMOW"
             width="333" height="156" decoding="async">
      </picture>
    </a>
    <div class="dp-top">
      {dp_guides_pill()}
    </div>
  </div>
</header>
{dp_float_html(switch_href, switch_lang, switch_aria)}

<main id="top">
  <div class="shell lb-wrap">
    <img class="lb-logo" src="/assets/links/bricksub-logo.webp?v={asset_ver('assets/links/bricksub-logo.webp')}" alt="{e(page["logo_alt"])}"
         width="208" decoding="async">
    <h1 class="lb-name">{e(page["name"])}</h1>
    <p class="lb-lead">{e(page["lead"])}</p>

    <nav class="lb-links" {al(*U['nav_aria'])}>
{buttons}
    </nav>
  </div>
</main>

<footer>
  <div class="shell foot-line">
    <span class="foot-brand">{ui('foot_brand', y=today.year)}</span>
    {legal_footer(lang)}
    {icp_footer()}
  </div>
</footer>

{consent_js()}
</body>
</html>
"""


def write_linkbio_pages(today) -> int:
    """写 2 个链接合集页：/i/ 与 /en/i/（与友链页同一套纯静态写法）。"""
    count = 0
    for lang, base in (("zh", ROOT), ("en", ROOT / "en")):
        out = base / "i" / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(compact_html(render_linkbio_page(lang, today)), encoding="utf-8")
        count += 1
    return count


def dp_end_pair(deal: dict, today=None) -> tuple[str, str]:
    return end_day(deal, today)


def _region_key(deal: dict) -> str:
    """地区标签（[美区] / [英区] / [全球]…）：详情页「同地区」内链的依据。

    标题前的方括号与 regions 字段开头是同一个标签，优先用标题那个（更干净）。
    """
    rtag, _ = title_parts(deal.get("title", ""))
    if rtag:
        return rtag
    m = re.match(r"^\s*\[([^\]]{1,24})\]", str(deal.get("regions") or ""))
    return m.group(1) if m else ""


RELATED_LIMIT = 5


def related_deals(deal: dict, by_cat: dict[str, list[dict]], by_region: dict[str, list[dict]],
                  by_sect: dict[tuple[str, str], list[dict]] | None = None, today=None) -> list[dict]:
    """详情页底部内链：同分类里相邻的 4 条 + 同地区 2 条，按条目 id 轮转。

    老版本按价值取同类前 4，结果 220 个页面里只有 30 个能从其他详情页拿到入链，
    前 5 页各被链 56–66 次。改成「相邻轮转」后每页都是 4 个邻居的前后条，
    再补 2 条同地区，入链分布拉平，也不再让少数页面吃掉全部站内权重。

    候选池先滤掉 `status == "expired"` 的条目：否则 20 个活跃页面的相关推荐里会
    混进已经结束的活动（Hark 复查点名 jio / mistral / gcp 三条被链了 12–14 次）。
    """
    limit = RELATED_LIMIT  # 2026-12-08 用户规定：一个页面的相关推荐最多 5 个（原 6）
    picks: list[dict] = []
    seen = {deal["id"]}

    def take(pool: list[dict], offsets: tuple[int, ...]) -> None:
        n = len(pool)
        if not n:
            return
        start = next((i for i, d in enumerate(pool) if d["id"] == deal["id"]), 0)
        for off in offsets:
            if len(picks) >= limit:
                return
            cand = pool[(start + off) % n]
            if cand["id"] in seen or cand.get("status") == "expired":
                continue
            seen.add(cand["id"])
            picks.append(cand)

    cat_list = by_cat.get(deal.get("category", ""), [])
    reg_list = by_region.get(_region_key(deal), [])
    # 2026-12-04 体检 #10：同类优先（前后由近及远轮转），同类不够才用同地区补，
    # 不再让 eSIM 页推银行开户
    # 2026-12-05：同小节优先（Kimi 科研计划先推同属「学生与科研」「API与Token」的条目，
    # 不再按 id 字母顺序推到 Keenable / Klistra），小节内仍按 id 轮转、入链照样拉平；
    # 同小节不足再用同类、同地区补。
    if by_sect is not None:
        sect = deal_section_key(deal, today or today_local())
        take(by_sect.get((str(deal.get("category") or ""), sect), []), (1, -1, 2, -2, 3, -3, 4, -4))
    take(cat_list, (1, 2, -1, -2, 3, -3, 4, -4, 5, -5, 6, -6))
    take(reg_list, (1, -1, 2, -2, 3, -3))
    return picks


def alternative_deals(deal: dict, by_cat: dict[str, list[dict]], limit: int = 4) -> list[dict]:
    """已归档详情页顶上「替代优惠」的候选：同分类里当前仍在进行的条目。

    先按可预期到手价值取高价值，再用入库时间兜底：两次稳定排序保证同一份数据
    每次构建挑出同一组（静态页不能因为字典顺序不同而每天换一批推荐）。
    已过期 / 已归档的条目不进候选，否则又把人指向另一个已经结束的活动。
    """
    pool = [
        d
        for d in by_cat.get(deal.get("category", ""), [])
        if d["id"] != deal["id"] and d.get("status") != "expired"
    ]
    pool.sort(key=lambda d: str(d.get("added_at") or d.get("added") or ""), reverse=True)
    pool.sort(key=lambda d: value_expected(d), reverse=True)
    return pool[:limit]


# ------------------------------------------------- 详情页 <title> 短标题（2026-12-03 审计 S-M1）
# H1 保持完整标题不动；<title> / og:title / twitter:title 另用一个短版本，
# 免得搜索结果把站名后缀截掉或整句被改写。英文按字符计 ≤ 60；中文按显示宽度计 ≤ 34
# （全角字算 1，半角字母数字算 0.5，约等于 30–35 个汉字的宽度）。只在标点 / 词边界收口，
# 括号引号必须成对，不加省略号。
_TITLE_MAX = {"en": 60, "zh": 34}
_TITLE_OPENERS = "（(【[「『“"
_TITLE_SEPS = "，,；;：:、｜|/／+＋—–-"
_TITLE_TRIM = " ，,；;：:、｜|/／+＋—–-·&"
_TITLE_TAIL_EN = re.compile(
    r"\s+(?:and|or|of|the|a|an|to|with|for|from|in|on|at|by|as|plus|via|per|after|before|within"
    r"|until|into|than|over|under|about|around|up|each|get|gets|code|coupon|&)$", re.I
)
_TITLE_TAIL_ZH = re.compile(r"(?:以及|或者|和|与|及|或|并|再|另|含|送|得|享|赠|加|可|即)$")
_TITLE_CUT_BEFORE = re.compile(
    r"(?:for|with|plus|and|or|in|on|at|by|from|to|after|until|via|through|across|over|when|if"
    r"|but|then|while|including|incl\.?|without|within|per|as)\b",
    re.I,
)
_TITLE_DANGLING_ZH = "每第约近最共各按满至从于在为的了个次天月年元"
# 2026-12-06 审计 M2：金额与单位不能被切开。英文的「up to JPY」「invest GBP」是
# 币种代码被单独留在标题尾部；中文的「最高2万」是量词留在尾部、单位被切掉。
# 这里只做尾部分类，真正的收口救回在 short_title(avoid_risky=True) / titled()。
_TITLE_CUR_SYMBOLS = "$€£¥₩₹฿₫₱₪₺₽"
_TITLE_CUR_CODES = (
    "USD|JPY|KRW|EUR|GBP|HKD|AUD|CAD|SGD|NZD|CHF|CNY|TWD|THB|MYR|INR|AED|SAR|QAR"
    "|SEK|NOK|DKK|PLN|BRL|MXN|ZAR|TRY|IDR|PHP|VND|NTD|HUF|CZK|ILS|EGP|PKR"
)
_TITLE_CUR = "[" + _TITLE_CUR_SYMBOLS + "]"
_TITLE_CUR_AMOUNT = re.compile(r"(?:(?:" + _TITLE_CUR_CODES + r")\s?|" + _TITLE_CUR + r")\s?\d[\d.,]*")
_TITLE_CUR_AMOUNT_END = re.compile(_TITLE_CUR_AMOUNT.pattern + r"$")
_TITLE_WEIGHT_ZH = "万亿億千百萬"
_SHORT_TITLES: dict[tuple[str, str], str] = {}


def _title_width(text: str, is_en: bool) -> float:
    if is_en:
        return float(len(text))
    return sum(1.0 if unicodedata.east_asian_width(ch) in "WF" else 0.5 for ch in text)


def _title_tidy(piece: str, is_en: bool) -> str:
    for _ in range(4):
        before = piece
        piece = piece.rstrip(_TITLE_TRIM)
        piece = _TITLE_TAIL_EN.sub("", piece) if is_en else _TITLE_TAIL_ZH.sub("", piece)
        if piece == before:
            break
    return piece


def _is_cjk(ch: str) -> bool:
    return bool(ch) and unicodedata.east_asian_width(ch) in "WF" and ch not in _TITLE_OPENERS + "）)】]」』”" + _TITLE_SEPS


def _title_tail_risky(piece: str, is_en: bool) -> bool:
    """标题尾部是不是半截金额 / 孤立币种：这种收口宁可再往上找一个完整断点。"""
    p = piece.rstrip(_TITLE_TRIM)
    if not p:
        return False
    # 孤立的币种代码："up to JPY"、"invest GBP"；"0 KRW" 前面有数字，是完整金额
    m = re.search(r"\b(" + _TITLE_CUR_CODES + r")$", p)
    if m:
        return not re.search(r"\d[\d.,]*\s*$", p[: m.start()])
    if p[-1] in _TITLE_CUR_SYMBOLS:
        return True
    if _TITLE_CUR_AMOUNT_END.search(p):
        return False
    money = bool(re.search(_TITLE_CUR + r"|\b(?:" + _TITLE_CUR_CODES + r")\b", p))
    if not is_en and p[-1] in _TITLE_WEIGHT_ZH:
        # "C$10万" 是完整的；"最高2万" 不是
        return not re.search(
            r"(?:[A-Z]{0,3}" + _TITLE_CUR + r"|\b(?:" + _TITLE_CUR_CODES + r")\s?)\d[\d.,]*" + p[-1] + r"$", p
        )
    # 裸数字结尾（前面不是字母数字，排除优惠码 ALBA35 这类）：只有同一句里出现
    # 过币种时才当作金额半截，避免把「RPM 100」「V4.1」这类型号误判。
    if re.search(r"(?<![A-Za-z0-9])\d[\d.,]*$", p):
        return money and not _TITLE_CUR_AMOUNT_END.search(p)
    return False


def short_title(
    text: str, is_en: bool, limit: float | None = None, avoid_risky: bool = False, natural_only: bool = False
) -> str:
    """把详情页标题收短到 limit（默认 _TITLE_MAX）以内（标点 / 词边界收口，括号成对）；本来就短的原样返回。"""
    text = re.sub(r"\s+", " ", str(text or "")).strip()
    if limit is None:
        limit = _TITLE_MAX["en" if is_en else "zh"]
    if _title_width(text, is_en) <= limit:
        return text
    clause_cuts: list[int] = []
    word_cuts: list[int] = []
    loose_cuts: list[int] = []
    char_cuts: list[int] = []
    for i, ch in enumerate(text):
        prev = text[i - 1] if i else ""
        nxt = text[i + 1] if i + 1 < len(text) else ""
        if ch in _TITLE_OPENERS:
            clause_cuts.append(i)
        elif ch in _TITLE_SEPS:
            # 数字里的千分位 / 时刻 / 区间与「2C2G/4TB」这类型号不算分句
            if prev.isalnum() and nxt.isalnum() and ch in ",:–-/":
                continue
            # 「+44」「-5%」里的符号是数值的一部分，不是分隔；「£37.50–£40」「3–7天」这类区间
            # 也不切——连字符 / 破折号只有两边都是空格（「 – 」）时才算分句
            if ch in "+＋-–" and nxt.isdigit():
                continue
            if ch in "-–—" and not (prev == " " and nxt == " "):
                continue
            clause_cuts.append(i)
        elif ch == " ":
            # 英文优先在「介词 / 连词」前面断（for / with / plus / and…）：前半截正好是一个完整短语，
            # 不会剩下「for a limited」「in direct」这种半截修饰语；其余空格只做兜底
            if not is_en or _TITLE_CUT_BEFORE.match(text[i + 1:]):
                word_cuts.append(i)
            else:
                loose_cuts.append(i)
        elif not is_en and _is_cjk(prev) and _is_cjk(ch):
            char_cuts.append(i)

    def ok(cut: int) -> str:
        piece = _title_tidy(text[:cut], is_en)
        if not piece or _title_width(piece, is_en) > limit or not _desc_balanced(piece):
            return ""
        # 不留半截数量：「for 7 days in 52」「…Flash每」这种收口宁可不要；
        # 但「JPY 20,000」「$500」是完整金额，尾部数字前面有币种代码/符号时放行。
        if is_en and re.search(r"\s[\d.,]+$", piece):
            if not re.search(r"(?:" + _TITLE_CUR_CODES + r")\s?\d[\d.,]*$", piece) and not re.search(
                _TITLE_CUR + r"\d[\d.,]*$", piece
            ):
                return ""
        if not is_en and piece[-1] in _TITLE_DANGLING_ZH:
            return ""
        # 救回收口：只接受完整金额/单位的尾部，且不能停在「GLM」后被数字接着的半个型号上
        if avoid_risky and _title_tail_risky(piece, is_en):
            return ""
        if avoid_risky and re.match(r"\s*\d", text[cut:]):
            return ""
        return piece

    def best(cuts: list[int]) -> str:
        found = ""
        for cut in cuts:
            piece = ok(cut)
            if piece and _title_width(piece, is_en) > _title_width(found, is_en):
                found = piece
        return found

    clause = best(clause_cuts)
    word = best(word_cuts + clause_cuts)
    # 短语边界凑不出上限的一半（只剩品牌名）时，英文再放宽到任意空格；
    # 中文在两个汉字之间硬切容易切开词（「2万日|元」），只在连 40% 都凑不出来时才用。
    # natural_only 是「金额救回」专用：只认标点 / 空格断点，不用汉字硬切，
    # 免得从「最高2万」救成「…同济每周1亿、北」这种更碎的半句。
    if not natural_only:
        if is_en and _title_width(word, is_en) < limit * 0.5:
            word = best(word_cuts + clause_cuts + loose_cuts)
        if not is_en and _title_width(word, is_en) < limit * 0.4:
            word = best(word_cuts + clause_cuts + char_cuts)
    # 优先在标点处收口（整段语义完整）；标点收口比按词收口少掉四分之一以上信息时改用按词收口，
    # 免得只剩品牌名（「Bank of China UnionPay credit cards」丢了「3% cashback」）
    if clause and _title_width(clause, is_en) >= 0.75 * _title_width(word, is_en):
        return clause
    return word or clause or text


# 2026-12-05 审计 L5：整条 <title>（含「 · 站名」后缀）也守 _TITLE_MAX（中文显示宽度 34 / 英文 60 字符），
# 否则搜索结果把后缀截掉。做法是改后缀策略而不是手改标题：先给正文留出后缀的宽度再收短；
# 收短后正文剩不到上限的六成（只剩品牌名）时宁可不带后缀，正文按原上限收。
# 2026-12-10 站长拍板：英文 <title> 后缀统一「| CLMOW」——品牌词 bricksub 28 天 230 展只 21 击，
# 标题写旧英文品牌让搜索者以为点错站。当天只动 <title>：og:site_name 与 JSON-LD 的 name/alternateName
# 不动，页面上的可见品牌文字（logo、H1、页脚）也不动。2026-12-12 站长下令站内旧英文品牌全改 CLMOW，
# 可见品牌与 SEO 字段一起改（见 SITE_WEB_ALT 一节），标题后缀仍是「| CLMOW」。中文侧仍是「· CLMOW」。
_SITE_NAMES = {"en": "CLMOW", "zh": "CLMOW"}
_SUFFIX_SEP = {"en": " | ", "zh": " · "}


def _suffix(is_en: bool) -> str:
    return _SUFFIX_SEP["en" if is_en else "zh"] + _SITE_NAMES["en" if is_en else "zh"]


def titled(body_full: str, is_en: bool, cap: float | None = None, yield_suffix: bool = False) -> str:
    """详情页 <title>：在总宽度上限内尽量带站名后缀。

    yield_suffix：详情页（prepare_short_titles）专用——正文自己就超过「整条上限 - 后缀」的
    宽度时，站名后缀让位给正文（见下）；分类页 / 指南页 / 归档页仍然一律带后缀。
    """
    if cap is None:
        cap = _TITLE_MAX["en" if is_en else "zh"]
    budget = cap - _title_width(_suffix(is_en), is_en)
    # 2026-12-09 站长批「改」：英文正文自己就超过「整条上限 - 后缀」的宽度（46 字符 ≈ 550px）时，
    # 站名后缀让位给正文——正文按整条上限（60 字符 ≈ 600px）保留，不再为了塞后缀把后半段剪掉
    # （后缀在搜索结果里本来就常落在 600px 之外）。正文装得下后缀的页面一个字不动，后缀照留。
    # 中文标题按站长口径不参与这条规则。
    _flat = re.sub(r"\s+", " ", str(body_full or "")).strip()
    if is_en and yield_suffix and _title_width(_flat, is_en) > budget:
        body = short_title(_flat, is_en, cap)
        # 只有「省掉后缀」真的换来更多正文时才省：收口跟带后缀时一样长（多出的宽度不够一个
        # 完整断点）就照旧带后缀——省了后缀却没多出一个字，等于白丢品牌（老大标题页）。
        if _title_width(body, is_en) > budget:
            if body and _title_tail_risky(body, is_en):
                alt = short_title(_flat, is_en, cap, avoid_risky=True, natural_only=True)
                if alt and _title_width(alt, is_en) >= 0.75 * _title_width(body, is_en):
                    return alt
            return body
    body = short_title(body_full, is_en, budget)
    # 预算内收口切在金额/单位中间时，放宽到整条上限再找一个完整断点；找得到就
    # 优先保住完整金额（必要时让出品牌后缀），找不到再按原样收。
    if body and _title_tail_risky(body, is_en):
        alt = short_title(body_full, is_en, cap, avoid_risky=True, natural_only=True)
        if alt and _title_width(alt, is_en) >= 0.75 * _title_width(body, is_en):
            if _title_width(alt, is_en) + _title_width(_suffix(is_en), is_en) <= cap:
                return alt + _suffix(is_en)
            return alt
    if _title_width(body, is_en) <= budget and _title_width(body, is_en) >= 0.6 * min(
        budget, _title_width(re.sub(r"\s+", " ", body_full).strip(), is_en)
    ):
        return body + _suffix(is_en)
    return short_title(body_full, is_en, cap)


def list_title(full: str, is_en: bool, prefix: str = "", add_suffix: bool = False) -> str:
    """分类页 / 指南汇总（含分页）/ 归档页的 <title>：与详情页同一套 _TITLE_MAX 收口（2026-12-05 审计）。

    文案里自带「 · 站名」后缀的走 titled()（放不下就去后缀、正文按词收短）；不带后缀的只收短正文。
    分页前缀（「第 2 页 · 」/「Page 2 · 」）先占宽度，保证各页标题互不重复。
    add_suffix：文案本身不带站名后缀时也补上（2026-12-13 站长批「统一」：归档页中英两版
    一直没后缀，是 list_title 只在文案自带后缀时才补的漏；实测补上后 zh 33.0 ≤ 34、en 56 ≤ 60）。
    """
    full = re.sub(r"\s+", " ", str(full or "")).strip()
    cap = _TITLE_MAX["en" if is_en else "zh"] - _title_width(prefix, is_en)
    suffix = _suffix(is_en)
    if full.endswith(suffix):
        return prefix + titled(full[: -len(suffix)].rstrip(), is_en, cap)
    if add_suffix:
        return prefix + titled(full, is_en, cap)
    return prefix + short_title(full, is_en, cap)


def brand_title(body: str, site_name: str, is_en: bool) -> str:
    """手写标题（指南）：自带后缀但整条超宽时去掉后缀，正文不动。"""
    body = re.sub(r"\s+", " ", str(body or "")).strip()
    suffix = _SUFFIX_SEP["en" if is_en else "zh"] + site_name
    if body.endswith(suffix):
        body = body[: -len(suffix)].rstrip()
    full = body + suffix
    if _title_width(full, is_en) <= _TITLE_MAX["en" if is_en else "zh"]:
        return full
    return body


def prepare_short_titles(deals: list[dict], en_map: dict) -> None:
    """全量预算短标题；收短后撞名的几条退回完整标题（全站 <title> 不许重复）。

    2026-12-06：归档条目的 <title> 前面加「截止 · 」/「Ended · 」，让搜索结果
    一眼看出这是归档页；前缀也占标题宽度，所以和正文一起走 titled() 的预算，
    不另外硬拼（否则整条 <title> 会超 _TITLE_MAX）。
    中文用「截止」而不是「已结束」：少一个全角字，中文标题能多留一点正文（站长口径
    2026-12-06：「中文 title 写 截止，英文 Ended」）。meta description 的「已结束。」
    不跟着改，站长只说了 title。
    """
    _SHORT_TITLES.clear()
    for lang in ("zh", "en"):
        is_en = lang == "en"
        picked: dict[str, str] = {}
        full: dict[str, str] = {}
        for deal in deals:
            en = en_map.get(deal["id"], {})
            raw = (en.get("title") or deal.get("title") or "") if is_en else (deal.get("title") or "")
            body = re.sub(r"\s+", " ", title_parts(raw)[1]).strip()
            prefix = ""
            # 条目自己在 md 里写 title_no_ended: true = 英文侧不顶「Ended · 」（只影响英文，
            # 中文页行为不变；2026-12-11 Capital One 页按新文案重写标题时开的）
            if deal.get("status") == "expired" and not (is_en and deal.get("title_no_ended")):
                prefix = "Ended · " if is_en else "截止 · "
            full[deal["id"]] = prefix + body
            picked[deal["id"]] = titled(full[deal["id"]], is_en, yield_suffix=True)
        seen = Counter(picked.values())
        for deal_id, short in picked.items():
            _SHORT_TITLES[(lang, deal_id)] = short if seen[short] == 1 else full[deal_id]


def write_deal_pages(deals: list[dict], en_map: dict, today, zh_only: list[dict] | None = None) -> int:
    """重建 d/ 与 en/d/：先整个删掉旧目录（清掉已不存在条目的残留），再逐条写。

    zh_only：英文侧暂停的条目（hold_back_broken）——只写中文详情页；/en/d/<id>/ 写 noindex
    跳转占位页指回中文详情页（不留 404，也不出带中文的英文页）。它们不进内链池，
    别的详情页的相关推荐不会链到它们。"""
    zh_only = zh_only or []
    for base in (DEALS_DIR, DEALS_DIR_EN):
        if base.exists():
            shutil.rmtree(base)
        base.mkdir(parents=True, exist_ok=True)

    # 内链的两个池子都按 id 排序：轮转相邻才稳定（与价值、入库时间无关）
    def build_pools(rows: list[dict]) -> tuple[dict, dict, dict]:
        by_cat: dict[str, list[dict]] = {}
        by_region: dict[str, list[dict]] = {}
        for d in sorted(rows, key=lambda x: x["id"]):
            by_cat.setdefault(d.get("category", ""), []).append(d)
            key = _region_key(d)
            if key:
                by_region.setdefault(key, []).append(d)
        by_sect: dict[tuple[str, str], list[dict]] = {}
        for d in sorted(rows, key=lambda x: x["id"]):
            by_sect.setdefault((str(d.get("category") or ""), deal_section_key(d, today)), []).append(d)
        return by_cat, by_region, by_sect

    # 中文侧的内链池收「只暂停英文侧」的条目（它们的中文页在架，却 0 个内链，2026-12-07 #12）；
    # 英文侧仍只看 deals，英文页不能链到只有中文页的条目。
    pools_zh = build_pools(deals + zh_only)
    pools_en = build_pools(deals)
    by_cat_en = pools_en[0]

    prepare_short_titles(deals + zh_only, en_map)
    # 相关指南的补挂关系全站算一次（2026-12-07 Gemini 第三刀），逐条渲染时只查表
    plan_guide_matches(deals + zh_only, today)
    count = 0
    for deal in deals + zh_only:
        related_zh = related_deals(deal, *pools_zh, today)
        related_en = related_deals(deal, *pools_en, today)
        alternatives = alternative_deals(deal, by_cat_en)
        en = en_map.get(deal["id"], {})
        for lang, base in (("zh", DEALS_DIR), ("en", DEALS_DIR_EN)):
            out = base / deal["id"] / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            if lang == "en" and deal["id"] in _EN_HELD:
                out.write_text(redirect_stub(deal_url(deal["id"], "zh"), "en"), encoding="utf-8")
            else:
                emit_page(out, finalize_model(render_deal_page(
                    deal, en, lang, today, en_map, related_zh if lang == "zh" else related_en, alternatives
                )))
            count += 1
    write_redirect_stubs({d["id"] for d in deals + zh_only}, today)
    return count


# ------------------------------------------- 改名 / 删除条目的旧地址：跳转占位页
# 构建会把 d/ 整个删掉重建，去重删掉的条目或改了 id 的条目，旧 URL 会直接 404（可能早已被收录）。
# data/redirects.json 记「旧 id → 去处」：去处是现存条目 id 时跳到它的详情页（中英各自对应），
# 是站内路径（以 / 开头，如 "/category/cloud/"）时跳到那里（英文页自动加 /en/ 前缀）。
# 占位页只有 noindex + canonical + meta refresh + 一行文字链接，不进 sitemap。
REDIRECTS = ROOT / "data" / "redirects.json"


def load_redirects() -> dict[str, str]:
    if not REDIRECTS.exists():
        return {}
    raw = json.loads(REDIRECTS.read_text(encoding="utf-8"))
    if not isinstance(raw, dict):
        raise SystemExit("data/redirects.json 必须是 {旧 id: 去处} 对象")
    return {str(k): str(v) for k, v in raw.items() if not str(k).startswith("_")}


def redirect_stub(target: str, lang: str) -> str:
    is_en = lang == "en"
    text = "This page has moved:" if is_en else "本页已迁移至："
    return f"""<!DOCTYPE html>
<html lang="{'en' if is_en else 'zh-CN'}">
<head>
<meta charset="utf-8">
{security_meta()}
<title>{e(target)}</title>
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{e(target)}">
<meta http-equiv="refresh" content="0; url={e(target)}">
</head>
<body>
<p>{text} <a href="{e(target)}">{e(target)}</a></p>
</body>
</html>
"""


def write_redirect_stubs(live_ids: set[str], today) -> int:
    """按 data/redirects.json 给旧 id 写跳转占位页；去处不存在或旧 id 仍在用就停止构建。"""
    count = 0
    errors: list[str] = []
    for old_id, dest in load_redirects().items():
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", old_id):
            errors.append(f"{old_id}：旧 id 不是合法的目录名")
            continue
        if old_id in live_ids:
            errors.append(f"{old_id}：这个 id 仍是现存条目，不能再当跳转来源")
            continue
        for lang, base in (("zh", DEALS_DIR), ("en", DEALS_DIR_EN)):
            if dest in live_ids:
                target = deal_url(dest, lang)
            elif dest.startswith("/") and not dest.startswith("//") and ".." not in dest.split("/"):
                path = dest.lstrip("/")
                if lang == "en" and not path.startswith("en/"):
                    path = "en/" + path
                if not (ROOT / path).exists() and not (ROOT / path / "index.html").exists():
                    # 分类 / 归档等目录页在本函数之后才写，先只校验路径形状
                    if not re.fullmatch(r"(en/)?(category/[a-z]+/|archive/|guides/([a-z0-9-]+/)?)?", path):
                        errors.append(f"{old_id}：去处 {dest} 在站内不存在")
                        break
                target = SITE_URL + path
            else:
                errors.append(f"{old_id}：去处 {dest} 既不是现存条目 id，也不是站内路径")
                break
            out = base / old_id / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(redirect_stub(target, lang), encoding="utf-8")
            count += 1
    if errors:
        print("data/redirects.json 有问题，已停止构建：", file=sys.stderr)
        for line in errors:
            print("  · " + line, file=sys.stderr)
        raise SystemExit(1)
    if count:
        print(f"  跳转占位页：{count} 个（data/redirects.json）")
    return count


# ---------------------------------------------------- 静态分类目录页 /category/<slug>/
# 12 个纯静态目录页（6 大分类 × 中英各一份）：给「AI 工具有哪些免费额度」这类
# 分类级搜索一个独立落地页，也给详情页面包屑一个比首页锚点更准的去处。
# 页面结构与详情页同源（同一个 .dp 窄容器、同一套 token），只是把单条内容换成列表。
CAT_PAGE_ICONS = ("external", "archive", "chevron", "rocket", "search", *CAT_ICON.values())


def cn_badge(deal: dict, is_en: bool, sep: bool = True, bare: bool = False) -> str:
    """eSIM 卡第 3 行地区后的「· 大陆可用 / · CN OK」小字（2026-12-04 Jun 改：
    原先图标列下的 2×2 方印下线，改成单行绿字，无边框，保留 title 提示）。

    只在 data/deals.json 明确写了 cn_usable: true 的 eSIM 条目上出现——
    即官方说明或实测确认中国大陆有数据覆盖；没写的不猜、不显示。
    已归档条目不挂，避免档案里出现「可用」误导。
    sep=True 时前置与地区同款的「·」分隔符（首页卡片 row3）；
    分类页地区行是一整段文字，sep=False，由调用方在文字里带「·」。
    """
    if deal.get("category") != "esim" or deal.get("cn_usable") is not True:
        return ""
    if deal.get("status") == "expired":
        return ""
    tip = "Data works in mainland China" if is_en else "含中国大陆数据覆盖"
    label = U["gd_cn"][1 if is_en else 0]
    if bare:
        # 首页卡片 row3：地区说明已下线，「大陆可用」单独靠右挂在官网/原文胶囊前，不带「·」
        return f'<span class="cn-ok" title="{e(tip)}">{e(label)}</span>'
    if sep:
        return f'<span class="sep">·</span><span class="cn-ok" title="{e(tip)}">{e(label)}</span>'
    return f'<span class="cn-ok" title="{e(tip)}">· {e(label)}</span>'


def cat_row(deal: dict, en: dict, lang: str, today, ended_label: bool = False) -> str:
    """目录页的一条：图标 + 标题 + 价值 / 门槛 / 截止 + 原标题行 + 地区。

    ended_label：归档页用。已结束条目的截止栏写具体日期（「11月28日 结束」/「Ended Nov 28」），
    分类页只有进行中的条目，保持旧的「已结束」兜底口径不受影响。
    """
    is_en = lang == "en"
    raw = (en.get("title") or deal.get("title", "")) if is_en else deal.get("title", "")
    rtag, title = title_parts(raw)
    # 2026-12-13：同 card()——徽标由 title_region_code 生成，英文标题没有前缀也照出，不再看 rtag 是否存在。
    region_tag = title_region_code(deal) or rtag
    tag = f'<i>{e(region_tag)}</i>' if region_tag else ""
    cost = deal.get("cost", "")
    cost_cls = COST_CLASS.get(cost, "cost-invite")
    cost_label = (COST_EN.get(cost, cost) if is_en else cost)
    highlight = (en.get("highlight") or deal.get("highlight") or "") if is_en else (deal.get("highlight") or "")
    regions = (en.get("regions") or deal.get("regions", "")) if is_en else deal.get("regions", "")
    regions = strip_region_bracket(regions)
    dl = short_deadline(deal, today)[1 if is_en else 0]
    end = parse_date(deal.get("end", ""))
    if ended_label and end:
        dl = ("Ended " + iso_day(deal)) if is_en else (iso_day(deal) + " 结束")
    hot = " hot" if end and 0 <= (end - today).days <= EXPIRING_DAYS else ""
    aff, _ = deal_affiliate(deal)
    # 推广标识（2026-12-08 接回渲染）：费用胶囊旁的小标，样式见 .aff-tag（「卡片第二行」那一处）
    aff_tag = f'<span class="aff-tag">{e(U["aff_badge"][1 if is_en else 0])}</span>' if aff else ""
    # 2026-12-07 Jun：底行地区代码与标题前缀重复，改放「大陆可用」；没有就不写
    cn_html = cn_badge(deal, is_en, bare=True)
    if cn_html:
        region_line = (f'<span class="cat-region has-cn">{cn_html}<span class="cr-t">{e(regions)}</span></span>')
    else:
        region_line = f'<span class="cat-region">{e(regions)}</span>'
    return (
        f'<li><a class="cat-card" href="/{e(deal_path(deal["id"], lang))}">'
        f'<span class="cat-crow"><span class="ico-col cat-ico-col">{fav_html(deal, 26, en)}</span><span class="cat-cmain">'
        f'<h3 class="cat-ct">{tag}{e(title)}</h3>'
        f'<span class="cat-csub">'
        f'<span class="tag {cost_cls}">{e(cost_label)}</span>{aff_tag}{caut_html(deal)}'
        f'<span class="cat-cdl{hot}">{e(dl)}</span></span></span></span>'
        f'<span class="cat-snip">{e(highlight)}</span>'
        f'{region_line}'
        f"</a></li>"
    )


def is_backlogged_deal(deal: dict) -> bool:
    """低通过率 / 长期积压的申请类条目：热度不高、几乎没人成功，排到同分类最后。

    CMS「积压难通过」勾选（backlogged）为准；没有这个字段的老数据才按关键词判断。
    """
    if "backlogged" in deal:
        return bool(deal.get("backlogged"))
    text = " ".join(
        str(deal.get(k) or "")
        for k in ("title", "conditions", "risk", "highlight", "regions", "url", "source_url")
    ).lower()
    keys = (
        "eu.org", "nic.eu.org", "长期积压", "严重积压", "积压", "审批积压",
        "极难通过", "极难下号", "极低概率", "几乎不下号", "排队数月", "数月排队",
    )
    return any(key in text for key in keys)


# ------------------------------------------------------------ 打分与赞踩
# 一期静态分（Hark 五轮定稿 + 318 条实测）。分数只用于构建时排序，
# 不在页面上显示；详情页只展示由 kyc_level / vowifi 生成的事实标签。
VOTE_ITEMS: dict[str, list[int]] = {}
VOTE_TOTAL = 0


# 赞踩的双重门槛：全站有效票数 / 单条票数（口径见 docs/scoring.md）
VOTE_SITE_GATE = 100
VOTE_ITEM_GATE = 10


def load_votes_snapshot() -> None:
    """读取 data/votes_snapshot.json（GAS 导出后由定时任务更新）。

    文件缺失或格式不对时按「全站 0 票」构建，构建永不因投票失败。
    """
    global VOTE_ITEMS, VOTE_TOTAL
    path = ROOT / "data" / "votes_snapshot.json"
    VOTE_ITEMS, VOTE_TOTAL = {}, 0
    if not path.exists():
        return
    try:
        snap = json.loads(path.read_text(encoding="utf-8"))
        if int(snap.get("schema", 0)) != 1:
            print("  ! votes_snapshot schema 不是 1，按 0 票构建", file=sys.stderr)
            return
        items = snap.get("items") or {}
        for deal_id, pair in items.items():
            if isinstance(pair, list) and len(pair) >= 2:
                try:  # 单条坏值只丢这一条，不清零全站（2026-12-06 审计 L2）
                    up, down = int(pair[0]), int(pair[1])
                except (TypeError, ValueError):
                    print(f"  ! votes_snapshot：{deal_id} 票数不是数字，跳过", file=sys.stderr)
                    continue
                VOTE_ITEMS[str(deal_id)] = [max(0, up), max(0, down)]
        VOTE_TOTAL = sum(u + d for u, d in VOTE_ITEMS.values())
    except Exception as err:  # noqa: BLE001 - 快照坏了也照常建站
        print(f"  ! votes_snapshot 读取失败（{err}），按 0 票构建", file=sys.stderr)
        VOTE_ITEMS, VOTE_TOTAL = {}, 0


def scope_factor(deal: dict) -> float:
    """A：权益在哪里用。只对 eSIM / 本地消费类生效，其余分类一律 1.0。

    全球 / 大陆漫游 / 中国大陆区 1.0；港台日韩新马 0.9；其他地区 0.8。
    只认 regions 开头的方括号地区标签，避免正文里的「不支持中国大陆漫游」误判。
    """
    if deal.get("category") != "esim":
        return 1.0
    regions = str(deal.get("regions") or "")
    tag = re.match(r"\[([^\]]+)\]", regions)
    tag = tag.group(1) if tag else regions
    if any(k in tag for k in ("全球", "多区", "中国")) or "大陆漫游" in regions:
        return 1.0
    if any(k in tag for k in ("香港", "澳门", "台湾", "台/", "日", "韩", "新加坡", "马来")):
        return 0.9
    return 0.8


def _days_since(value: str | None, today) -> int | None:
    """距今几天：date（YYYY-MM-DD）与带时分的 ISO 时间戳都认。

    added_at 存的是 "2026-11-21T09:12:00+08:00" 这种完整时间戳，parse_date() 只吃日期，
    以前直接拿它算 Fresh，解析失败 → 恒为 None → Fresh 永远是 0（公式里的新鲜度加成从没生效）。
    """
    d = parse_date(value)
    if d is None:
        text = str(value or "").strip()
        if len(text) > 10:
            try:
                d = datetime.fromisoformat(text).date()
            except ValueError:
                d = None
    return (today - d).days if d else None


_COST_TIER = {"真正免费": RANK["cost_free"], "免费试用": RANK["cost_trial"], "需要邀请条件": RANK["cost_invite"],
              "需要充值": RANK["cost_topup"], "需要交易量": RANK["cost_volume"]}
_KYC_TIER = {"none": RANK["kyc_none"], "cn_ok": RANK["kyc_cn_ok"], "cn_ok_extra": RANK["kyc_cn_ok_extra"],
             "foreign_only": RANK["kyc_foreign_only"]}
VALUE_TIERS = ("high", "mid", "low", "unknown")


def value_tier(deal: dict) -> str:
    """价值档：CMS 里显式选的 high / mid / low 优先；没选的按可预期价值推（≥$100 高、$20–100 中、其余低）。"""
    tier = str(deal.get("value_tier") or "")
    if tier in VALUE_TIERS:
        return tier
    v = value_expected(deal) or 0
    return "high" if v >= 100 else ("mid" if v >= 20 else "low")


_KYC_WARNED: set[str] = set()


def score_deal(deal: dict, today, lang: str = "zh") -> dict:
    """分层排序（2026-12-08 用户拍板，替换旧的金额打分公式）。

    排序键：门槛层 → 价值档 → 7 天内到期 → 刚需 → 新收录在前（见 order_category_deals）。
      门槛层 = 成本档（真正免费 0 / 免费试用 1 / 需要邀请条件 2 / 需要充值、交易量 3）
             + 实名档（none、cn_ok 0 / cn_ok_extra 1 / foreign_only 2）
             + eSIM 远地区 1 + 最后核验超 90 天或缺失 1 + 口碑有争议 2；积压难通过、口碑差的直接放最后（99）。
      价值档每档抵 1.5 个门槛档；英文站（lang="en"）实名档不奖不罚。
    S 只是把前四级编码成一个数（越大越靠前），供搜索排序与 --explain 使用，页面不显示。
    投票满双重门槛后只在同档内微调（±5 以内，跨不了价值档）。
    """
    backlog = is_backlogged_deal(deal)
    cost_t = _COST_TIER.get(deal.get("cost"), 2)
    kyc = deal.get("kyc_level")
    if kyc not in _KYC_TIER and deal["id"] not in _KYC_WARNED:
        _KYC_WARNED.add(deal["id"])  # 中英两站各算一次分，同一条只告警一次
        print(f"  ! {deal['id']} 未标 kyc_level，按 1 档计", file=sys.stderr)
    # 英文站读者遍布全球，没有「本地」可照着排：实名档不奖不罚（2026-12-08 站长拍板）
    kyc_t = 0 if lang == "en" and RANK["en_kyc_neutral"] else _KYC_TIER.get(kyc, 1)
    far = RANK["far_tiers"] if scope_factor(deal) < 0.85 else 0
    age_verified = _days_since(deal.get("last_verified"), today)
    stale = 1 if age_verified is None or age_verified > RANK["stale_days"] else 0
    # 口碑（2026-12-08 站长拍板，CMS 手动标，页面不显示）：有争议 +2 档，差与积压一样排到最后
    reputation = deal.get("reputation") or "normal"
    rep_t = RANK["disputed_tiers"] if reputation == "disputed" else 0
    tier = 99 if backlog or reputation == "poor" else cost_t + kyc_t + far + stale + rep_t
    vb = VALUE_TIERS.index(value_tier(deal))
    end_days = _days_since(deal.get("end"), today)
    days_left = -end_days if end_days is not None else None
    soon = 1 if days_left is not None and 1 <= days_left <= RANK["soon_days"] else 0
    util = 1 if deal.get("utility") else 0
    vote = 0.0
    if VOTE_TOTAL >= VOTE_SITE_GATE:
        up, down = VOTE_ITEMS.get(deal["id"], [0, 0])
        n = up + down
        if n >= VOTE_ITEM_GATE:
            vote = max(-5.0, min(3.0, 10.0 * (up - 0.7 * n) / (n + 10)))
    # 价值档每档抵 1.5 个门槛档（2026-12-08 影子回测选定「跨档」版）
    s = 1000.0 - tier * 100 - vb * RANK["value_tier_worth"] * 100 + soon * RANK["soon_bonus"] + util * RANK["utility_bonus"] + vote
    return {"S": s, "tier": tier, "cost_t": cost_t, "kyc_t": kyc_t, "far": far, "stale": stale,
            "backlog": int(backlog), "VB": vb, "soon": soon, "U": util, "vote": vote}


def provider_key(deal: dict) -> str:
    """多样性护栏用的服务商键：手工 provider 优先，否则按域名归一化。"""
    if deal.get("provider"):
        return str(deal["provider"]).strip().lower()
    domain = str(deal.get("domain") or "").strip().lower()
    domain = domain.removeprefix("www.")
    if domain:
        parts = domain.split(".")
        # co.uk / com.cn / com.au 这类二级公共后缀保留三段
        if len(parts) >= 3 and parts[-2] in {"co", "com", "org", "net", "gov", "edu", "ac"}:
            return ".".join(parts[-3:])
        return ".".join(parts[-2:])
    brand = re.sub(r"[^a-z0-9]+", "", str(deal.get("brand") or "").lower())
    return brand or deal["id"]


def diversity_guard(ordered: list[dict]) -> list[dict]:
    """每个分类前 10 条同一服务商最多 2 条，超出的顺延到第 11 位起。"""
    top: list[dict] = []
    deferred: list[dict] = []
    seen: Counter[str] = Counter()
    idx = 0
    while idx < len(ordered) and len(top) < RANK["diversity_top"]:
        deal = ordered[idx]
        idx += 1
        key = provider_key(deal)
        if seen[key] >= RANK["diversity_per_provider"]:
            deferred.append(deal)
            continue
        seen[key] += 1
        top.append(deal)
    return top + deferred + ordered[idx:]


def vote_bar(deal_id: str) -> str:
    """紧凑的赞/踩胶囊：只显示票数，不重排；原因气泡由 votes.js 就地展开。

    理由气泡的容器（.vote-why）不再写进 HTML：首页 144 张卡、678 个详情页都挂一份空
    节点，DOM 数会被这 1 个节点/处顶上去；votes.js 的 whyOf() 在真要用的时候再建。
    """
    zh = CUR_LANG != "en"
    up_aria = "这条优惠有用" if zh else "This deal is useful"
    down_aria = "这条优惠没用" if zh else "This deal is not useful"
    return (
        f'<div class="vote-bar" data-vote="{e(deal_id)}">'
        f'<button class="vb up" type="button" data-v="1" aria-pressed="false" aria-label="{up_aria}">'
        '<span aria-hidden="true">👍</span><span class="vb-n" data-n="up"></span></button>'
        f'<button class="vb down" type="button" data-v="-1" aria-pressed="false" aria-label="{down_aria}">'
        '<span aria-hidden="true">👎</span><span class="vb-n" data-n="down"></span></button>'
        "</div>"
    )


def kyc_fact(deal: dict, is_en: bool) -> str:
    """详情页事实标签：由 kyc_level 生成，带一句具体卡点。"""
    level = deal.get("kyc_level")
    labels = {
        "none": ("免 KYC", "No KYC"),
        "cn_ok": ("大陆证件可 KYC", "Mainland ID accepted"),
        "cn_ok_extra": ("大陆证件 + 海外条件", "Mainland ID + overseas requirement"),
        "foreign_only": ("需当地身份/居留", "Local ID or residence required"),
    }
    zh, en = labels.get(level, ("未标定", "Not labelled"))
    text = en if is_en else zh
    note = deal.get("kyc_note")
    if note and not is_en:
        text += f"（{note}）"
    return text


def _yn3(value: object, is_en: bool) -> str:
    """三态：True / False / unknown（缺省也算 unknown）。"""
    if value is True:
        return "Yes" if is_en else "可"
    if value is False:
        return "No" if is_en else "不可"
    return "Unconfirmed" if is_en else "未确认"


def _kyc3(value: object, is_en: bool) -> str:
    """当地实名三态：需要 / 不需要 / 未确认。"""
    if value is True:
        return "Required" if is_en else "需要"
    if value is False:
        return "Not required" if is_en else "不需要"
    return "Unconfirmed" if is_en else "未确认"


def esim_comm_facts(deal: dict, is_en: bool) -> list[tuple[str, str]]:
    """eSIM 详情页的 8 项通信参数（号码 / 大陆漫游 / 大陆收短信 / 保号 /
    年成本 / 开通方式 / 当地实名，VoWiFi 另由 vowifi_fact 出）。

    字段由 2026-11-21 的官网与实测核对写入 data/deals.json；缺字段的条目
    直接不出行，不猜值。
    """
    if not deal.get("has_number"):
        return []
    rows: list[tuple[str, str]] = []
    prefix = deal.get("phone_number") or ""
    rows.append(("号码" if not is_en else "Number",
                 (f"{prefix} 实体号" if not is_en else f"Real {prefix} number") if prefix
                 else ("有" if not is_en else "Yes")))
    rows.append(("大陆漫游" if not is_en else "Roam in China", _yn3(deal.get("cn_roaming"), is_en)))
    rows.append(("大陆收短信" if not is_en else "Free SMS in China", _yn3(deal.get("free_sms_roam"), is_en)))
    rows.append(("长期保号" if not is_en else "Keep number", _yn3(deal.get("long_term_keep"), is_en)))
    cost = deal.get("annual_keep_cost_en" if is_en else "annual_keep_cost")
    if cost:
        rows.append(("年保号成本" if not is_en else "Yearly cost", cost))
    mode = deal.get("online_activation")
    modes = {
        "cloud": ("云开（线上）", "Online"),
        "partial": ("部分线上", "Partly online"),
        "on_site": ("需到店", "In store"),
        "on_arrival": ("需落地", "On arrival"),
    }
    if mode in modes:
        rows.append(("开通方式" if not is_en else "Activation", modes[mode][1 if is_en else 0]))
    rows.append(("当地实名" if not is_en else "Local KYC", _kyc3(deal.get("local_kyc"), is_en)))
    euicc = deal.get("euicc_compat")
    euicc_labels = {
        "works": ("可写入", "Works"),
        "partial": ("写入不兼容", "Writes but fails"),
        "blocked": ("会被拒", "Blocked"),
        "whitelist": ("需 EID 白名单", "EID whitelist"),
        "unknown": ("未确认", "Unconfirmed"),
    }
    if euicc in euicc_labels:
        rows.append(("实体 eUICC" if not is_en else "3rd-party eUICC", euicc_labels[euicc][1 if is_en else 0]))
    return rows


def vowifi_fact(deal: dict, is_en: bool) -> str:
    level = deal.get("vowifi")
    labels = {
        "true": ("运营商支持 VoWiFi", "Carrier VoWiFi supported"),
        "false": ("不支持 VoWiFi", "No carrier VoWiFi"),
        "unknown": ("VoWiFi 未确认", "VoWiFi unconfirmed"),
    }
    if level not in labels:
        return ""
    text = labels[level][1 if is_en else 0]
    note = deal.get("vowifi_note_en" if is_en else "vowifi_note")
    if note:
        text += f" ({note})" if is_en else f"（{note}）"
    return text


# 分类页小节跳转胶囊的短标签（2026-12-01 Jun 定稿，照 135887/135890）：
# 正文 H2 仍是完整长标题（SEO 用），胶囊里是 2–4 字的单行短标签。
# 值按语言给「词块」的元组：中文直接拼接（("免费", "额度") → 免费额度），
# 英文用空格拼（("Free", "credits") → Free credits）；单一元素就是整串。
CAT_SECT_SHORT: dict[str, dict[str, tuple[tuple[str, ...], tuple[str, ...]]]] = {
    # 2026-12-04 Jun 定稿：胶囊字少、中文不加空格（单串写死，不再拆词块）；英文也尽量短。
    # 完整说法放在小节 H2 里。
    "ai": {
        "student": (("学生与科研",), ("Students",)),
        "gpu": (("免费GPU",), ("Free", "GPU")),
        "coding": (("AI工具",), ("AI", "tools")),
        "api": (("API与Token",), ("APIs",)),
        "apps": (("会员权益",), ("Perks",)),
        "more": (("更多...",), ("More...",)),
    },
    "esim": {
        "free": (("免费流量",), ("Free", "data")),
        "keep": (("长期保号",), ("Keep", "number")),
        "deposit": (("会员与折扣",), ("Perks",)),
        "destinations": (("按目的地",), ("Regions",)),
        "more": (("更多...",), ("More...",)),
    },
    "bank": {
        "signup": (("开户奖励",), ("Sign-up",)),
        "ucard": (("钱包与支付",), ("Wallets",)),
        "remit": (("跨境汇款",), ("Transfers",)),
        "cashback": (("积分返现",), ("Cashback",)),
        "more": (("更多...",), ("More...",)),
    },
    "cloud": {
        "always": (("长期免费",), ("Free", "tiers")),
        "credits": (("体验金与试用",), ("Credits",)),
        "hosting": (("VPS折扣",), ("VPS",)),
        "resale": (("VPS转让",), ("Resale",)),
        "domain": (("免费域名与DNS",), ("Domains",)),
        "more": (("更多...",), ("More...",)),
    },
    "crypto": {
        "exchange": (("交易所奖励",), ("Exchanges",)),
        "trading": (("限时活动",), ("Contests",)),
        "airdrop": (("空投积分",), ("Airdrops",)),
        "cards": (("U卡",), ("Cards",)),
        "more": (("更多...",), ("More...",)),
    },
    "software": {
        "student": (("学生计划",), ("Students",)),
        "developer": (("开发者礼包",), ("Dev", "packs")),
        "subscription": (("订阅折扣",), ("Discounts",)),
        "oss": (("skill与开源",), ("Skills", "& OSS")),
        "free": (("免费与限免",), ("Freebies",)),
        "more": (("更多...",), ("More...",)),
    },
}

SECT_KEYWORDS: dict[str, tuple[str, ...]] = {
    # 关键词一律小写比；命中任一即算该小节。结构化的判定（free / euicc / cashback / brokerage / wallet）在 sect_match 里。
    # 词表只管「哪些词算」，命中在哪些字段算由下面的 SECT_HEAD_ONLY 说了算（2026-12-01 修正错桶）。
    "student": ("学生", "校园", "学籍", "在读", "教师", "老师", "教育", "student", "school", "campus",
                "edu", "university", "scholarship"),
    "coding": ("编程", "代码", "cursor", "copilot", "devin", "claude code", "windsurf", "codeium",
               "coding", "智能体", "replit", "composer"),
    "deposit": ("充值", "入金", "邀请", "返佣", "年付", "邀请码", "referral", "deposit"),
    # 转户 / CASS = 英国 current account switch 奖：本质是开户奖励（红包），不是虚拟卡返现。
    # 不加这两个词的话 Co-op / Club Lloyds / NatWest 这类转户奖会被 ucard 用「借记卡 / Direct Debit」误收走。
    "signup": ("开户", "支票", "储蓄", "checking", "savings", "sign-up", "signup", "新户",
               "转户", "cass"),
    "ucard": ("u 卡", "u卡", "虚拟卡", "借记卡", "virtual card", "debit", "预付卡", "预付"),
    "remit": ("汇款", "转账", "remit", "sendwave", "wise", "taptap", "transfergo", "收款"),
    "always": ("永久免费", "always free", "always-free", "free tier", "免费套餐", "免费实例", "永久额度"),
    "credits": ("体验金", "试用金", "试用额度", "抵扣金", "credits", "trial credit", "赠金", "startup"),
    "hosting": ("vps", "主机", "黑五", "hosting", "服务器", "kvm", "独服", "年付", "bandwagon", "搬瓦工"),
    "domain": ("域名", "domain", "cdn", "对象存储", "object storage", "s3", "dns", "ssl", "证书"),
    "exchange": ("交易所", "exchange", "新人", "注册奖", "返佣", "binance", "okx", "bybit", "bitget",
                 "gate", "coinbase", "kraken", "htx", "mexc"),
    "airdrop": ("空投", "airdrop", "积分", "points", "任务", "quest", "testnet", "测试网", "快照"),
    "trading": ("交易赛", "模拟盘", "合约", "trading", "交易量", "比赛", "竞赛", "做市"),
    "developer": ("开发者", "developer", "github", "开源", "open source", "api", "sdk", "hackathon",
                  "devkit", "gitlab"),
    "subscription": ("订阅", "subscription", "年付", "黑五", "折扣", "优惠码", "coupon", "promo", " off"),
    "destinations": ("美国", "日本", "欧洲", "英国", "韩国", "泰国", "东南亚", "越南", "土耳其", "希腊",
                     "usa", "japan", "europe", "uk", "thailand"),
    "china": ("中国大陆", "大陆", "中国区", "中国内地", "mainland china"),
}

# 只在「门面文字」算命中的词（2026-12-01 Jun 指出四处错桶后的修正）。
# 一条优惠的 title / brand / highlight 说的是这条优惠本身是什么；conditions / content /
# regions / value 里常出现对照句与排除句（「Enterprise、Edu 席位不含」「Direct Debit 不算
# 常设指令」「领过学生试用的通常不算」「含 Cursor 与 X Premium 权益」），拿整条正文做子串
# 匹配就会把否定句、顺带提到的别家产品当成命中。所以这些词只在标题层算：
#   student —— 学生优惠一定在标题上写明学生/教育（正文里的「Edu 席位不含」不算）；
#   coding  —— cursor / copilot / coding / 智能体 常被顺手提到（X Premium 的权益里就有 Cursor）；
#   ucard   —— debit / 借记卡 / 预付 是所有英国开户奖的达标条件，不是卡产品本身。
SECT_HEAD_ONLY: dict[str, tuple[str, ...]] = {
    "student": ("学生", "校园", "学籍", "在读", "教师", "老师", "教育", "student", "school", "campus",
                "edu", "university", "scholarship"),
    "coding": ("cursor", "copilot", "coding", "智能体"),
    "ucard": ("debit", "借记卡", "预付", "预付卡"),
}

# 「门面文字」字段：这条优惠自己怎么介绍自己。
SECT_HEAD_FIELDS: tuple[str, ...] = ("title", "brand", "highlight")

# ------------------- bank「返利平台与信用卡」小节（2026-12-03 Zov 拍板新增）
# 为什么单独一节：bank 原来只有 5 节，Quidco / TopCashback / ShopBack 这类返现网与
# Citi / Amex / Westpac 的信用卡开卡礼没落点，全挤在「更多…」里，而「开户奖励」讲的是
# Checking / Savings 账户，跟「刷卡换积分」是两种货。
#
# 判定只看标题与品牌（正文与亮点里的「开户」「直存」「刷卡」「按账户不同」只是达标条件或
# 对比句，拿来判类型会把 Snoop 这类 App 邀好友、Alliant 这类支票账户奖励错收进来）。
# 反例必须先排除（产品本身不是卡 / 返利网）：
#   支票 / 储蓄 / 定存 / ISA / 投资账户 → 仍归 signup，即使由返利网代发
#     （Rakuten×Alliant、Quilter×TopCashback 都是账户开户奖，返利网只是渠道）；
#   虚拟卡 / 借记卡 / 预付卡 / U 卡 → 归 ucard；
#   汇款产品（Remitly / WorldRemit）的返现 → 归 remit。
CASHBACK_PORTAL_HINTS: tuple[str, ...] = (
    "quidco", "topcashback", "shopback", "rakuten", "swagbucks", "befrugal", "cashrewards",
    "返现网", "返利网",
)
# 信用卡产品词：标题里常常只写产品名不写「信用卡」（Citi Strata Elite、Altitude Qantas Black），
# 所以除了「信用卡 / credit card / mastercard」这类通名，还给一份产品名清单。
CARD_PRODUCT_HINTS: tuple[str, ...] = (
    "信用卡", "credit card", "mastercard", "american express", "amex", "visa signature",
    "daily cash", "apple card", "strata elite", "altitude qantas", "qantas", "thankyou",
)
CARD_EXCLUDE_ACCOUNT: tuple[str, ...] = (
    "支票", "储蓄", "定存", "存款", "高息", "checking", "savings", "isa", "投资", "券商",
    "基金", "退休", "账户",
)
CARD_EXCLUDE_PREPAID: tuple[str, ...] = (
    "虚拟", "virtual", "预付", "prepaid", "借记", "debit", "u卡", "u 卡",
)
CARD_EXCLUDE_REMIT: tuple[str, ...] = (
    "汇款", "转账", "remit", "sendwave", "transfer", "收款",
)

# 少数条目标题与亮点里没有任何类型词，或者主产品与关键词冲突（Trust Bank 的信用卡礼
# 与储蓄账户礼写在同一条里），关键词判不出来，人工点名到小节。
# 只写 id：数据一改标题，普通关键词规则照旧生效（2026-12-03 首次分桶时补）。
SECT_PIN: dict[str, str] = {
    # 券商 / 投资账户：2026-12-04 把原 brokerage 小节并进 signup（开户奖励），
    # 券商开户送股、送现金也算开户奖励。标题里没有「券商 / 碎股 / ISA」这类通词的
    # （Schwab 只写品牌、Webull 写「送 5 股」）照旧点名，免得被 remit / ucard 的词表抢走。
    "clearstreet-3pct-cash-match": "signup",
    "investengine-referral-20-200": "signup",
    "robinhood-uk-free-stock": "signup",
    "quilter-invest-isa-100": "signup",
    "freetrade-free-share-10-100": "signup",
    "fidelity-uk-refer-100-amazon": "signup",
    "schwab-referral-brokerage-1000": "signup",
    "wealthify-referral-50": "signup",
    "ig-uk-refer-free-share-1000": "signup",
    "webull-uk-5-free-shares": "signup",
    "webull-sg-singsaver-260": "signup",
    "trading212-au-bonus-shares": "signup",
    # Revolut 既像数字银行也像钱包：奖励形式是开户、入金、刷卡，和 Monzo / Chase UK 同类，
    # 显式点名到 signup，不再靠「signup 排在 ucard 前面」碰巧决定（2026-12-04）。
    "revolut-uk-signup-20": "signup",
    "revolut-referral": "signup",
    # 数字钱包 / U 卡 / 预付卡 / 旅行卡 / BNPL（2026-12-03 第 3 节扩成「数字钱包与支付」）：
    # 产品名里没有「虚拟卡 / U 卡」这类词，或者原来被正文的「开户」「开户费」「转账」抢到
    # signup / remit，一律点名到 ucard（锚点 #sec-ucard 不变）。
    "infini-card-ai-50-cashback": "ucard",
    "solid-card-referral-10-60": "ucard",
    "youtrip-my-beta-3pct-cashback": "ucard",
    "octopus-mobile-welcome-150": "ucard",
    "kast-5pct-fiat-funding-nov2026": "ucard",
    "quppy-gb-iban-usdt-2026": "ucard",
    "klarna-uk-card-referral-40-10": "ucard",
    "clearpay-invite-10": "ucard",
    "paypal-uk-25-invite": "ucard",
    "satispay-alba35-35-bonus": "ucard",
    # 2026-12-04：Starryblu 是支付机构（不是银行），奖励是消费券；Remitly Global Card 是 Visa 借记卡
    # + Stripe 账户。两条都因正文 / 标题里的「开户」「银行账户」被 signup 收走，点名回 ucard。
    "starryblu-60sgd-signup": "ucard",
    "remitly-us-global-card": "ucard",
    # 信用卡开卡礼，但亮点里同时写了「按账户不同」「只开储蓄账户则…」
    "citi-strata-elite-75k-rakuten-300": "cashback",
    "trust-bank-sg-refer-and-earn": "cashback",
    # 标题只写「UOB EVOL 卡」，「信用卡」二字只在亮点里
    "uob-evol-singsaver-400-sg": "cashback",
    # Snoop 记账 App 邀好友（双方各 £5 Amazon 卡）：is_cashback_deal 故意不按关键词收它，
    # 2026-12-04 人工点名进「积分返现」（推荐奖励），「更多」不再收优惠条目。
    "snoop-uk-invite-5-amazon": "cashback",
    # cloud（2026-12-04 重分节）：标题里的「AI额度$5」只是免费层附带的一项，整条是永久免费云资源
    "extraorbital-free-tier-agents": "always",
    # cloud：新客 Token 量包 30 天有效，标题没写美元额度，按新客体验金算
    "scnet-maas-new-user-tokens": "credits",
    # crypto 撤并（2026-12-09）：交易所开户奖励并入 bank「开户奖励」，Ethena Pay 虚拟 Visa 卡进「钱包与支付」
    "coinbase-new-user-bonus": "signup",
    "binance-lite-vouchers": "signup",
    "bybit-referral-tasks": "signup",
    "okx-new-user-bonus": "signup",
    "gate-us-35-usdt-new-user": "signup",
    "ethena-pay-virtual-visa-4pct": "ucard",
    # crypto（2026-12-04 重分节）：ECOS 两条（攒算力 / 免费试挖）标题里的「赛事」「免绑卡」
    # 容易被误判，点名进「空投积分」（U 卡已单独成节 cards）
    "ecos-rewards-500thd-500btc": "airdrop",
    "ecos-trial-mining-s21xp-30d": "airdrop",
    # ai（2026-12-04 重分节）：关键词判不准的点名
    # AMD 开发者计划主价值是 $100 MI300X 云 GPU（API 是附带），与魔搭×AMD 放一起
    "amd-ai-developer-program-credits": "gpu",
    # 编程 / 建站工具，标题里没有编程词
    "mistral-vibe-pro-mistralvibe-1m": "coding",
    "caffeine-blackfriday-studio-1m": "coding",
    "baidu-miaoda-free-points": "coding",
    # 发 Key 的开发者额度：标题没有 API 词，或被「CLI」「Cursor」带进编程
    "upsolve-free-1000-credits": "api",
    "xai-grok-startups": "api",
    "arena-ai-50-starter-credits": "api",
    "telnyx-pretrial-25-ai": "api",
    "yepapi-5-free-credit": "api",
    "tabstack-free-10k-credits": "api",
    "rankspot-1-credit": "api",
    # 订阅附赠的 Google Cloud 额度，与 Claude Max / ChatGPT Pro 附赠 API 额度同类
    "google-ai-studio-monthly-credits": "api",
    # 面向个人的应用：标题里的 Tokens / 模型 / Claude Code / CLI 只是配额单位或附带说明
    "sesame-voice-ai-free": "apps",
    "meta-muse-referral-1b-tokens": "apps",
    "ebs-aisoop-free-ai-kr": "apps",
    "thai-aipass-free-ai-models": "apps",
    "perch-ai-starter-free-20-monthly": "apps",
    # esim（2026-12-04 重分节）：规则判不准的点名
    # 当地运营商的年付 / 合约促销，标题里的「码 BLACKFRIDAY」「×Ding（充值渠道）」不是会员联名
    "visible-plus-pro-annual-225": "destinations",
    "ctexcel-uk-bf-half-6m": "destinations",
    "vodafone-samoa-ding-tuesday-data": "destinations",
    # 全球通用的折扣码 / 买后赠送 / 平台账户赠送，标题没有会员、首单词
    "holafly-always-on-1gb-monthly": "deposit",
    "yesim-promo-codes-nov2026": "deposit",
    "youtrip-au-esim-launch-10gb": "deposit",
    "klook-data-bank-gift": "deposit",
    # 先注册会员或先订套餐游才送
    "plaza-premium-smart-traveller-free-1gb": "deposit",
    "klook-rewards-free-esim": "deposit",
    "thomas-cook-kolet-free-1gb": "deposit",
    # 「×泰国旅游局」是落地游客卡、「码ESIM_100」是 0 元试用码，都算免费流量
    "true-tat-asean-tourist-sim-8gb": "free",
    "esimcircle-free-100mb": "free",
    # 2026-12-12：站长点名 TAROM 旅客 1GB 放「免费流量」。标题里的「航空／旅客／首单」
    # 会先被联名 eSIM 规则抢到「会员与折扣」，这里显式点名回来。
    # 同一批 dad72766 把内容并回了旧 slug tarom-ubigi-free-1gb（新 slug 只留跳转页），
    # 点名也要跟着旧 slug 走——钉在已删的 slug 上等于没钉（Hark 全审 blocker）。
    "tarom-ubigi-free-1gb": "free",
    # software（2026-12-04 重分节）：会员 / 平台新客额度，cost 写的是真正免费，但属于订阅与会员优惠
    "zalando-plus-spotify-duolingo": "subscription",
    "whatnot-uk-credit-10-200": "subscription",
    # 钱包 / 积分活动，暂留软件区（是否移去银行待定），跟订阅折扣放一起
    "yahoo-japan-agent-i-stamp-rally": "subscription",
    # 标题里的「接任意API」是功能说明，条目是 AGPL 开源客户端
    "chatterui-android-local-llm": "oss",
    # 标题里的「免API Key」是卖点说明，条目是给代理用的 Skill
    "follow-builders-digest-skill": "oss",
    # 汇款产品的返现：返利网只是渠道，产品本身是汇款，归 remit
    "worldremit-quidco-uk-cashback": "remit",
    "remitly-uk-cashback": "remit",
}


# ------------------- bank 券商与投资判定（2026-12-03 新增为独立小节，2026-12-04 并进 signup「开户奖励」）
# 券商 / 投资平台的开户礼与推荐奖励（碎股、ISA / SIPP、按入金分档的现金）：产品是投资账户，
# 不是银行支票 / 储蓄账户，先认出来直接归 signup；判定只看标题与品牌，避免被「开户」「直存」这些达标条件抢走。
# 反例：银行自己发的新客包（ZA Bank 的「美股券」、Trust Bank 的「股票奖励」）里也会出现
# 「股票 / 投资」，所以标题写了银行 / 信用卡 / 借记卡 / 汇款 / 钱包的一律先排除。
BROKERAGE_HINTS: tuple[str, ...] = (
    "券商", "证券", "碎股", "美股", "股票", "投资", "isa", "sipp", "brokerage", "broker",
    "invest", "investing", "investment", "stocks", "shares", "trading 212",
)
BROKERAGE_EXCLUDE: tuple[str, ...] = (
    "银行", "bank", "支票", "储蓄", "定存", "checking", "savings", "信用卡", "credit card",
    "visa", "mastercard", "借记", "debit", "虚拟", "virtual", "预付", "prepaid",
    "汇款", "remit", "转账", "u卡", "u 卡", "钱包", "wallet", "paypal", "klarna", "clearpay",
)


def is_brokerage_deal(deal: dict) -> bool:
    """这条优惠是不是「券商 / 投资账户」的开户礼或推荐奖励。"""
    head = (str(deal.get("title") or "") + " " + str(deal.get("brand") or "")).lower()
    if any(_has_phrase(head, w) for w in BROKERAGE_EXCLUDE):
        return False
    return any(_has_phrase(head, w) for w in BROKERAGE_HINTS)


# ------------------- bank「数字钱包与支付」小节（2026-12-03 由「虚拟卡与 U 卡返现」扩成）
# U 卡 / 虚拟卡 / 数字钱包 / BNPL / 移动支付：PayPal、Klarna、Clearpay、Satispay、手机八达通
# 这类产品名里没有「虚拟卡」二字，只靠 SECT_KEYWORDS 会漏；这里补一份门面词表。
# 同样先排除银行账户、汇款与券商（Sony Bank WALLET 是银行账户礼，不是钱包）。
WALLET_HINTS: tuple[str, ...] = (
    "u卡", "u 卡", "虚拟卡", "预付卡", "预付", "数字钱包", "钱包", "wallet", "paypal", "klarna",
    "clearpay", "satispay", "octopus", "八达通", "alipay", "支付宝", "wechat", "微信支付",
    "apple pay", "google pay", "bnpl", "先买后付", "afterpay", "affirm", "revolut",
    "借记卡", "debit",
)
WALLET_EXCLUDE: tuple[str, ...] = (
    "银行", "bank", "支票", "储蓄", "定存", "checking", "savings", "汇款", "remit", "sendwave",
    "转账", "券商", "股票", "碎股", "isa", "sipp", "投资", "信用卡", "credit card",
)


def is_wallet_deal(deal: dict) -> bool:
    """这条优惠是不是「数字钱包 / U 卡 / BNPL / 移动支付」。"""
    head = (str(deal.get("title") or "") + " " + str(deal.get("brand") or "")).lower()
    if any(_has_phrase(head, w) for w in WALLET_EXCLUDE):
        return False
    return any(_has_phrase(head, w) for w in WALLET_HINTS)


def _has_phrase(head: str, phrase: str) -> bool:
    """拉丁词按词边界比（免得 isa 命中 visa、transfer 命中 transfers），中文按子串。"""
    if phrase.isascii():
        return re.search(r"(?<![a-z0-9])" + re.escape(phrase) + r"(?![a-z0-9])", head) is not None
    return phrase in head


def is_cashback_deal(deal: dict) -> bool:
    """这条优惠是不是「返利平台 / 信用卡开卡礼」。

    只看标题与品牌（不看 highlight）：亮点里常写达标条件（「新客要连一个银行或信用卡
    账户」「按账户不同」），拿它判类型会把 Snoop 这类 App 邀好友错收进来。
    """
    head = (str(deal.get("title") or "") + " " + str(deal.get("brand") or "")).lower()
    if any(_has_phrase(head, w) for w in CARD_EXCLUDE_ACCOUNT):
        return False
    if any(_has_phrase(head, w) for w in CARD_EXCLUDE_PREPAID):
        return False
    if any(_has_phrase(head, w) for w in CARD_EXCLUDE_REMIT):
        return False
    return any(_has_phrase(head, w) for w in CASHBACK_PORTAL_HINTS + CARD_PRODUCT_HINTS)


def sect_match_words(key: str, deal: dict) -> bool:
    """只按关键词表判断某个小节是否命中（供 sect_match 复用，避免递归）。"""
    words = SECT_KEYWORDS.get(key)
    if not words:
        return False
    head_only = SECT_HEAD_ONLY.get(key) or ()
    head = _deal_head_text(deal)
    body = _deal_text(deal)
    for w in words:
        if w in head_only:
            if w in head:
                return True
        elif w in head or w in body:
            return True
    return False


def _deal_text(deal: dict) -> str:
    return " ".join(
        str(deal.get(k) or "")
        for k in ("title", "brand", "highlight", "conditions", "content", "regions", "value")
    ).lower()


def _deal_head_text(deal: dict) -> str:
    """只要「门面文字」：标题、品牌、一句话亮点（不含正文与资格条件）。"""
    return " ".join(str(deal.get(k) or "") for k in SECT_HEAD_FIELDS).lower()


# 域名注册类条目的标题特征词：只要标题在说「卖域名 / 送域名」，就归到 cloud 的
# 「域名注册 / CDN / 对象存储」小节，不再被 hosting 的「黑五 / 年付 / 主机」关键词抢先收走
# （2026-12-02 用户指出域名优惠错桶）。标题里同时出现 VPS / 主机 / 服务器 / hosting /
# 容器这类词时，仍按主机处理——「含 1 年免费域名」的 VPS 套餐不是域名优惠。
HOSTING_TITLE_HINTS: tuple[str, ...] = (
    "vps", "主机", "hosting", "服务器", "容器", "container", "kvm", "独服", "面板机", "二手", "1c1g", "bgp",
)
_TLD_HINTS: tuple[str, ...] = (
    ".com", ".net", ".xyz", ".io", ".me", ".co", ".asia", ".app", ".dev", ".org",
    ".ggff", ".dpdns", ".qzz", ".us.ci",
)


def _domain_hint_pos(title: str) -> list[int]:
    """标题里「域名」类线索的位置。TLD 要求前面不是字母/数字，
    避开 SmarterASP.NET、Trip.com 这种品牌名里的 .net / .com。"""
    pos = [title.find(h) for h in ("域名", "domain", "子域", "subdomain") if h in title]
    for tld in _TLD_HINTS:
        m = re.search(r"(?<![a-z0-9])" + re.escape(tld), title)
        if m:
            pos.append(m.start())
    return pos


def _is_domain_deal(deal: dict) -> bool:
    """标题是否在卖域名本身（而不是带域名的 VPS / 主机套餐）。

    按「谁先出现」判：标题先提域名再提主机/套餐的（如「免费.com域名…含主机/邮箱」）算域名优惠；
    先说 VPS / 主机、顺带送域名的（如「VPS 永久免费，含1年免费域名」）仍归主机。
    """
    title = str(deal.get("title") or "").lower()
    if not title:
        return False
    d_pos = _domain_hint_pos(title)
    if not d_pos:
        return False
    h_pos = [title.find(h) for h in HOSTING_TITLE_HINTS if h in title]
    if not h_pos:
        return True
    return min(d_pos) < min(h_pos)


# ------------------- cloud 重分节（2026-12-04 Zov 拍板）
# cloud 只看门面文字（title / brand / highlight）+ cost 字段判类型，不再拿全文子串匹配
# （正文里的「黑五」「年付」「另送 $300」会把免费条目拖进 VPS / 体验金）。判定顺序：
#   1. 二手 / 转让        → resale
#   2. 域名 / DNS / DDNS  → domain（带免费域名的 VPS 套餐仍按主机，见 _is_domain_deal）
#   3. 美元额度 / 限时免费 → credits（标题里有「$300额度」「首月免费」「60天」，或 cost=免费试用）
#   4. 真正免费           → always
#   5. 其余（要花钱）      → hosting
# 「更多」只留给指南文章，不收优惠条目；判不准的用 SECT_PIN 点名。
CLOUD_RESALE_HINTS: tuple[str, ...] = ("二手", "转让", "出售", "secondhand", "second-hand", "resale")
CLOUD_DNS_HINTS: tuple[str, ...] = ("dns", "dyndns", "ddns", "二级域", "子域")
_CLOUD_CREDIT_RE = re.compile(
    r"[$¥€£]\s?[\d,]+\s*(?:/\s*\d+\s*天)?\s*(?:额度|体验金|试用金|算力金|赠金|优惠券|credits?|云开发机额度|云电脑额度|试用额度)"
    r"|(?:送|最高|额度|体验金)\s*[$¥€£]\s?[\d,]+"
    r"|[$¥€£]\s?[\d,]+\s*/\s*\d+\s*天"
)
_CLOUD_TRIAL_RE = re.compile(
    r"首月免费|首\s*\d+\s*天\s*[$¥€£]?0|\d+\s*天免费|0元用\s*\d+\s*个月|免费用满一年|免费.{0,6}一年|(?<!期)限免|免费试用"
)


def cloud_section(deal: dict) -> str:
    """cloud 分类页的小节 key（always / credits / hosting / resale / domain）。"""
    title = str(deal.get("title") or "").lower()
    if any(h in title for h in CLOUD_RESALE_HINTS):
        return "resale"
    if _is_domain_deal(deal) or any(h in title for h in CLOUD_DNS_HINTS):
        return "domain"
    cost = deal.get("cost")
    if cost == "免费试用" or _CLOUD_CREDIT_RE.search(title) or _CLOUD_TRIAL_RE.search(title):
        return "credits"
    if cost == "真正免费":
        return "always"
    return "hosting"


# ------------------- crypto 重分节（2026-12-04）
# 只看标题与品牌，不看正文（正文里的「任务」「测试网」「竞赛」「交易量」原来把黑客松、
# 悬赏和 ECOS 拉进空投节，把 AI 代理比赛拉进交易赛节）。判定顺序，先中先得：
#   1. U 卡 / 用币消费 → cards（2026-12-04 从「空投、积分与 U 卡」拆出；卡类最先判，
#      排在交易所前，Bitget Wallet Card 不会被品牌抢走）
#   1b. 积分 / 空投 / 算力 → airdrop
#   2. 交易赛 / 模拟盘 / 黑客松 / 悬赏      → trading（限时活动）
#   3. 交易所品牌                            → exchange
# 拉丁词按词边界比（gate 不会命中 gateway / delegate），中文按子串；
# 不用单字「卡」（「免绑卡」）和单字「赛」（ECOS「Achievers赛事」）。
# 「更多」只留给指南文章，不收优惠条目；判不准的用 SECT_PIN 点名。
CRYPTO_CARD_HINTS: tuple[str, ...] = (
    "u卡", "u 卡", "虚拟卡", "visa卡", "开卡", "礼品卡", "card", "visa", "mastercard", "gift card",
    "bitrefill", "coinsbee",
)
CRYPTO_POINTS_HINTS: tuple[str, ...] = (
    "算力", "挖矿", "mining", "积分", "points", "空投", "airdrop", "抽奖", "sweepstakes", "快照",
)
CRYPTO_CONTEST_HINTS: tuple[str, ...] = (
    "模拟盘", "交易赛", "预测赛", "黑客松", "hackathon", "buildathon", "悬赏", "bounty", "bounties",
    "审计赛", "竞赛", "比赛", "arena",
)
CRYPTO_EXCHANGE_HINTS: tuple[str, ...] = (
    "交易所", "exchange", "binance", "okx", "bybit", "bitget", "gate", "coinbase", "kraken", "htx",
    "mexc", "kucoin",
)


def crypto_section(deal: dict) -> str:
    """crypto 分类页的小节 key（cards / airdrop / trading / exchange）；都不中返回空串。"""
    head = (str(deal.get("title") or "") + " " + str(deal.get("brand") or "")).lower()
    if any(_has_phrase(head, w) for w in CRYPTO_CARD_HINTS):
        return "cards"
    if any(_has_phrase(head, w) for w in CRYPTO_POINTS_HINTS):
        return "airdrop"
    if any(_has_phrase(head, w) for w in CRYPTO_CONTEST_HINTS):
        return "trading"
    if any(_has_phrase(head, w) for w in CRYPTO_EXCHANGE_HINTS):
        return "exchange"
    return ""


# ------------------- AI「免费 GPU 算力」小节（2026-12-04 Zov：从 cloud 挪来）
# 标题在说「免费显卡 / Notebook GPU / H100 / MI300X」的条目；标题同时卖 API / Token 的
# （AMD AI Developer Program 这类 API 额度礼包）仍留在「免费额度」。
AI_GPU_HINTS: tuple[str, ...] = ("gpu", "显卡", "mi300x", "h100", "colab", "notebook", "kaggle")
AI_GPU_EXCLUDE: tuple[str, ...] = ("api", "token")


def is_ai_gpu_deal(deal: dict) -> bool:
    title = str(deal.get("title") or "").lower()
    if any(_has_phrase(title, w) for w in AI_GPU_EXCLUDE):
        return False
    return any(w in title for w in AI_GPU_HINTS)


# ------------------- AI 重分节（2026-12-04 Jun 定稿）
# 学生与科研 / 免费 GPU / AI 编程与建站工具 / 模型 API 与 Token / AI 应用与会员权益 / 更多。
# 只看标题与品牌（不看正文与 cost：原来 free 按 cost 一刀切、排第一，138 条全挤在「免费额度」，
# 学生、编程节只剩付费条目）。判定顺序，先中先得：
#   1. 学生 / 科研身份          → student（资格决定读者：Zed / Kiro / Codex 学生版也归这里）
#   2. 免费显卡（is_ai_gpu_deal）→ gpu
#   3. 编程助手 / 编码代理 / 建站 → coding（「智能体」「claude code」不算编程词，会误收语音 AI 等）
#   4. 模型 API / Token / MCP    → api（订阅附赠的 API 额度也在这里）
#   5. 其余                      → apps（C 端应用、个人代理、订阅附赠与设备 / 运营商捆绑会员）
# 不收裸「edu」（Free.ai「.edu每月50万」不是学生计划）；拉丁词按词边界比，
# 「code」按子串比（CCode / ZCode / Step Code / Viktor Code）。原 deposit（需要充值）节删除，
# 这条分支只管 AI，不影响 eSIM / 软件共用的 free 判定与 SECT_KEYWORDS。
AI_STUDENT_HINTS: tuple[str, ...] = (
    "学生", "student", "students", "校园", "高校", "学术", "科研", "研究者", "科学计划", "for science",
    "教职", "在读", "unidays", "sheerid",
)
AI_CODING_HINTS: tuple[str, ...] = (
    "编程", "编码", "代码", "coding", "cursor", "copilot", "devin", "codex", "kiro", "qoder", "zed",
    "junie", "droid", "opencode", "ide", "cli", "建站", "vibe", "lovable", "onlook",
)
AI_API_HINTS: tuple[str, ...] = (
    "api", "apis", "token", "tokens", "mcp", "gateway", "网关", "模型", "调用", "输入输出", "兼容",
    "嵌入", "embedding", "转写", "tts", "语音合成", "openrouter", "千帆", "maas", "sdk", "沙盒",
    "sandbox", "抓取", "serverless", "ai engine", "ai services", "开发者版",
)


def ai_section(deal: dict) -> str:
    """AI 分类页的小节 key（student / gpu / coding / api / apps）。"""
    head = (str(deal.get("title") or "") + " " + str(deal.get("brand") or "")).lower()
    if any(_has_phrase(head, w) for w in AI_STUDENT_HINTS):
        return "student"
    if is_ai_gpu_deal(deal):
        return "gpu"
    if "code" in head or any(_has_phrase(head, w) for w in AI_CODING_HINTS):
        return "coding"
    if any(_has_phrase(head, w) for w in AI_API_HINTS):
        return "api"
    return "apps"


# ------------------- eSIM 重分节（2026-12-04 Jun 定稿）
# 免费流量 / 长期保号 / 会员与折扣 / 按目的地 / 更多。原「中国大陆可用」（按 cn_usable 属性分，
# 混进日本转网、沙特银行卡）与「eUICC 写卡」（被前面的节抢到只剩 2 条）两节撤掉：
# 「大陆可用」照旧以绿色标注挂在卡片上，eUICC 实测仍写在每张卡片里，分节不再看这两个字段。
# 只看标题 / 品牌 / 亮点 + cost，判定顺序（与页面顺序无关），先中先得：
#   1. 长期保号 keep：保号、0 月租、+区号号码、实体号（旧写法真号）、365 天有效期……（排除转网、无号码、N 个月月租促销）
#   2. 会员赠送与首单折扣 deposit：需要邀请条件，或标题 / 品牌里有联名「×」、会员、乘客、持卡、
#      航空、保单、银行、首单、邀请、码 XXX（标题有转网 / 合约 / 月租的除外，那是当地运营商活动）
#   3. 免费流量 free：真正免费 / 免费试用（「前 N 个月 0 元」「通话满送」这类合约促销除外）
#   4. 按目的地 destinations：其余，即要当地号码或身份的运营商套餐、转网礼与充值赠送
# 「更多」只挂指南文章；判不准的用 SECT_PIN 点名。
ESIM_KEEP_RE = re.compile(
    r"保号|0月租|月租0|基本料0|\+\d{1,4}\s*(?:真|实体)?号码|\+\d{1,4}号|真号|实体号|号码有效|自带[^，,；;]{0,12}余额|365天有效期"
)
ESIM_KEEP_EXCLUDE_RE = re.compile(r"无号码|携号转网|号码转入|他社转网|\d+个月月租")
ESIM_PERK_RE = re.compile(
    r"×(?!\d)|会员|乘客|旅客|持卡|visa|mastercard|航空|鹰航|保单|旅险|银行|通行证|首单|邀请|推荐|码[a-z0-9_]{3,}|新客\s*\d+%"
)
ESIM_PERK_EXCLUDE_RE = re.compile(r"转网|合约|月租")
ESIM_FREE_EXCLUDE_RE = re.compile(r"月租|免费试用\s*\d+\s*个月|\d+\s*个月每月|通话满|开通.{0,8}免费领")


def esim_section(deal: dict) -> str:
    """eSIM 分类页的小节 key（keep / deposit / free / destinations）。"""
    title = str(deal.get("title") or "").lower()
    brand = str(deal.get("brand") or "").lower()
    hl = str(deal.get("highlight") or "").lower()
    if (ESIM_KEEP_RE.search(title) or ESIM_KEEP_RE.search(hl)) and not ESIM_KEEP_EXCLUDE_RE.search(title):
        return "keep"
    cost = deal.get("cost")
    if (cost == "需要邀请条件" or ESIM_PERK_RE.search(title + " " + brand)) and not ESIM_PERK_EXCLUDE_RE.search(title):
        return "deposit"
    if cost in ("真正免费", "免费试用") and not ESIM_FREE_EXCLUDE_RE.search(title):
        return "free"
    return "destinations"


# ------------------- 软件重分节（2026-12-04 Jun 定稿）
# 学生计划 / 开发者礼包 / 订阅折扣 / skill与开源 / 免费与限免 / 更多。原来按 SECT_KEYWORDS 全文匹配，
# 正文里的 api / github / 开源 把限免 App、VPN、Skill 全拉进「开发者礼包」（32 条）。
# 只看门面文字 + cost，判定顺序，先中先得：
#   1. student：资格是学籍 / 教育身份 / 年龄（GitHub Student Developer Pack、JetBrains 学生包也归这里）
#   2. developer：开发者 / 初创身份，或本身是给开发者的免费 API / 平台（只看标题）
#   3. subscription：要花钱 / 要交易量 / 要邀请 / 试用（cost），或标题里有优惠码、返现、折扣、年付
#   4. oss：门面文字写明开源许可证或 Stars；给 AI / 编码代理用的 Skill、提示词库、案例库不论是否开源都在这里
#   5. free：其余（闭源但免费的软件、限时免费与赠品）
# 开源与免费按许可证分，不按功能分；「更多」不收优惠条目，只挂指南文章（2026-12-05 起有 WinXDVD 圣诞日历指南）。
SW_STUDENT_HINTS: tuple[str, ...] = ("学生", "校园", "学籍", "教育", "student", "young adults")
SW_DEV_HINTS: tuple[str, ...] = (
    "开发者", "developer", "api", "初创", "startup", "startups", "创业", "free edition", "sdk",
)
SW_SUB_COSTS: tuple[str, ...] = ("需要充值", "需要交易量", "需要邀请条件", "免费试用")
SW_SUB_HINTS: tuple[str, ...] = ("返现", "cashback", "折扣", "年付", "off")
_SW_CODE_RE = re.compile(r"码[a-z0-9]")
SW_OSS_HINTS: tuple[str, ...] = (
    "开源", "open source", "open-source", "mit", "apache", "apache-2.0", "gpl", "gpl-3.0", "agpl", "agpl-3.0",
    "skill", "skills", "技能", "prompt",
)
_SW_STARS_RE = re.compile(r"\d[\d,.]*\s*[万kK]?\s*(?:星|stars?)")


def software_section(deal: dict) -> str:
    """软件分类页的小节 key（student / developer / subscription / oss / free）。"""
    title = str(deal.get("title") or "").lower()
    head = (title + " " + str(deal.get("brand") or "")).lower()
    face = _deal_head_text(deal)
    if any(_has_phrase(head, w) for w in SW_STUDENT_HINTS):
        return "student"
    if any(_has_phrase(title, w) for w in SW_DEV_HINTS):
        return "developer"
    if (
        deal.get("cost") in SW_SUB_COSTS
        or _SW_CODE_RE.search(title)
        or any(_has_phrase(title, w) for w in SW_SUB_HINTS)
    ):
        return "subscription"
    if any(_has_phrase(face, w) for w in SW_OSS_HINTS) or _SW_STARS_RE.search(face):
        return "oss"
    return "free"


def sect_match(key: str, deal: dict, today, slug: str = "") -> bool:
    """分类页 H2 小节归类。结构化字段优先，关键词只做兜底。

    2026-12-01 修正（Jun 指出分类混乱）：
      free    —— 真正免费 + 免费试用（原来只认前者，NuCel 这类被漏在别的节）
      china   —— 只认 cn_usable is True，不再拿「大陆」做子串匹配
                 （原来缅甸 ATOM「不支持大陆漫游」被误收进来，而
                  ctexcel 大湾区这种真·中国大陆可用的反倒被 deposit 吞掉）
      euicc   —— euicc_compat 结构化字段
      destinations —— 只在 title + regions 里找目的地词，不看 content/conditions
      deposit —— 结构化的充值/邀请/交易量代价 + 首单折扣关键词

    2026-12-03：bank 新增 cashback 小节后，信用卡与返利平台的条目只进这一节
    （这类条目正文里满是「开户」「直存」「刷卡」这些达标条件，不能让 signup /
    ucard / remit / ending 先抢走）。
    """
    if slug == "cloud":
        return key != "more" and cloud_section(deal) == key
    if slug == "crypto":
        return key != "more" and crypto_section(deal) == key
    if slug == "ai":
        return key != "more" and ai_section(deal) == key
    if slug == "esim":
        return key != "more" and esim_section(deal) == key
    if slug == "software":
        return key != "more" and software_section(deal) == key
    if slug == "bank":
        if key == "cashback":
            return is_cashback_deal(deal)
        if key != "more" and is_cashback_deal(deal):
            return False
        # 2026-12-04：券商 / 投资账户不再单列，并进 signup（开户奖励）；
        # 仍先认出来直接归 signup，免得被 ucard / remit 的「转账」「借记卡」抢走。
        if key == "signup" and is_brokerage_deal(deal):
            return True
        if key != "more" and is_brokerage_deal(deal):
            return False
    if key == "free":
        return deal.get("cost") in ("真正免费", "免费试用")
    # 2026-12-03 Zov：「近期截止」小节已从全站专题删掉（AI / eSIM / 云 / Crypto / 软件 / 银行
    # 一致），这里不再有 key == "ending" 的判定；临期信息仍在卡片上的「剩 N 天」与首页热榜里。
    if key == "china":
        return deal.get("cn_usable") is True
    if key == "euicc":
        return deal.get("euicc_compat") in ("works", "partial", "blocked", "whitelist")
    if key == "destinations":
        words = SECT_KEYWORDS.get("destinations") or ()
        text = (str(deal.get("title") or "") + " " + str(deal.get("regions") or "")).lower()
        return any(w in text for w in words)
    if key == "ucard" and slug == "bank" and is_wallet_deal(deal):
        return True
    if key == "deposit":
        if deal.get("cost") in ("需要充值", "需要邀请条件", "需要交易量"):
            return True
    if key == "domain":
        if _is_domain_deal(deal):
            return True
        # CDN / 对象存储 / DNS 只在标题上认，避免正文里顺带提一句就被拉进来
        title = str(deal.get("title") or "").lower()
        return any(w in title for w in ("cdn", "对象存储", "object storage", "s3", "dns", "证书", "ssl"))
    if key == "hosting":
        # 域名优惠先归 domain，别再被「黑五 / 年付 / 主机」这些词抢到 VPS 小节
        return (not _is_domain_deal(deal)) and bool(sect_match_words("hosting", deal))
    words = SECT_KEYWORDS.get(key)
    if not words:
        return False
    head_only = SECT_HEAD_ONLY.get(key) or ()
    head = _deal_head_text(deal)
    body = _deal_text(deal)
    for w in words:
        if w in head_only:
            if w in head:
                return True
        elif w in head or w in body:
            return True
    return False


# ── 分类页小节广告卡（2026-12-08，Pages CMS「分类页广告卡」→ content/settings/category-ads.yml）──────
# 结构：{分类: {小节 key: [广告, ...]}}，字段同首页广告卡（enabled / position / title(_en) / desc(_en) / url / image）。
# 插在该小节列表第 position 位；标「广告 / Ad」，整张卡是外链（rel="sponsored noopener"），不计小节条数。
def _parse_ad_list(lst, where: str) -> list[dict]:
    if not isinstance(lst, list):
        lst = [lst] if lst else []
    out = []
    for i, ad in enumerate(lst, 1):
        if not isinstance(ad, dict) or ad.get("enabled") is False:
            continue
        slot = _ga_slot_of(ad, where, i)
        if slot:
            out.append({"pos": _ga_pos(ad), "google": slot, "cat": str(ad.get("category") or "").strip()})
            continue
        url = str(ad.get("url") or "").strip()
        title = str(ad.get("title") or "").strip()
        if not url or not title:
            continue
        if not re.match(r"^https?://", url):
            print(f"::warning::{where} 第 {i} 张广告链接不是 http(s)，已跳过", file=sys.stderr)
            continue
        try:
            pos = int(ad.get("position") or 3)
        except (TypeError, ValueError):
            pos = 3
        out.append({
            "pos": max(1, pos), "url": url,
            "title": (title, str(ad.get("title_en") or "").strip()),
            "desc": (str(ad.get("desc") or "").strip(), str(ad.get("desc_en") or "").strip()),
            "image": str(ad.get("image") or "").strip(),
            "banner": str(ad.get("banner") or "").strip(),
            "cat": str(ad.get("category") or "").strip(),
        })
    out.sort(key=lambda a: a["pos"])
    return out


def _load_cat_ads() -> dict[str, dict[str, list[dict]]]:
    # 2026-12-20 同 ADSENSE_ENABLED：关闭时不加载分类页广告位（代码保留）
    if not ADSENSE_ENABLED:
        return {}
    path = ROOT / "content" / "settings" / "category-ads.yml"
    if not path.exists():
        return {}
    try:
        import yaml  # type: ignore
        raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except Exception as exc:
        print(f"::warning file=content/settings/category-ads.yml::分类页广告卡设置读不了（{exc}），本次不放广告", file=sys.stderr)
        return {}
    out: dict[str, dict[str, list[dict]]] = {}
    if not isinstance(raw, dict):
        return out
    for cat, secs in raw.items():
        if not isinstance(secs, dict):
            continue
        valid = {str(m["key"]) for m in (CAT_SECTIONS.get(str(cat)) or [])}
        for key, lst in secs.items():
            if str(key) not in valid:
                print(f"::warning file=content/settings/category-ads.yml::{cat} 没有小节 {key}，已忽略", file=sys.stderr)
                continue
            ads = _parse_ad_list(lst, f"分类页广告 {cat}/{key}")
            if ads:
                out.setdefault(str(cat), {})[str(key)] = ads
    return out


CAT_ADS = _load_cat_ads()


def _load_simple_ads(name: str, keys) -> dict[str, list[dict]]:
    # 2026-12-20 同 ADSENSE_ENABLED：关闭时不加载指南 / 详情页广告位（代码保留）
    if not ADSENSE_ENABLED:
        return {}
    """content/settings/<name>.yml：{key: [广告]}（详情页按分类 / 指南合集用 ads 一组）。"""
    path = ROOT / "content" / "settings" / f"{name}.yml"
    if not path.exists():
        return {}
    try:
        import yaml  # type: ignore
        raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except Exception as exc:
        print(f"::warning file=content/settings/{name}.yml::广告设置读不了（{exc}），本次不放广告", file=sys.stderr)
        return {}
    if not isinstance(raw, dict):
        return {}
    out = {}
    for k in keys:
        ads = _parse_ad_list(raw.get(k) or [], f"{name} {k}")
        if ads:
            out[k] = ads
    return out


# 详情页广告（2026-12-08 用户批准）：正文之后、「相关推荐」之前，按分类各一组，不占相关推荐 5 个名额。
DETAIL_ADS = _load_simple_ads("detail-ads", ("ai", "crypto", "bank", "cloud", "esim", "software"))
# 指南合集页广告（2026-12-08 用户：同首页逻辑，数量 / 位置任意）：第 1 页按 position 插；
# 按分类筛选时只出该分类和没标分类的，位置按筛选后第 N 篇算，篇数不够放末尾。
GUIDE_ADS = _load_simple_ads("guides-ads", ("ads",)).get("ads", [])


def text_ad_card(ad: dict, is_en: bool, cls: str) -> str:
    """没有广告图时的文字广告卡（详情页 / 指南合集共用 .gd-link-card 外观）。

    标题用 <span class="gd-ix-t"> 而不是 <h2>（2026-12-08 #9）：广告标题不该占全站标题大纲，
    .gd-ix-t 本来就自带 display:block / 字号 / 字重，样式一模一样。
    """
    title = ad["title"][1] if is_en else ad["title"][0]
    desc = ad["desc"][1] if is_en else ad["desc"][0]
    label = "Ad" if is_en else "广告"
    d = f'<span class="gd-ix-x">{e(desc)}</span>' if desc else ""
    return (
        f'<a class="{cls}" href="{e(ad["url"])}" target="_blank" rel="sponsored noopener">'
        f'<span class="gd-ix-top"><span class="gd-ix-topic">{label}</span></span>'
        f'<span class="gd-ix-t">{e(title)}</span>{d}</a>'
    )


def detail_ads_html(cat: str, lang: str) -> str:
    is_en = lang == "en"
    parts = []
    for ad in DETAIL_ADS.get(cat, []):
        if ad.get("google"):
            return (f'<aside class="dp-sp ga-slot" aria-label="{"Ads" if is_en else "广告"}">'
                    f'{ga_unit(ad, is_en)}</aside>')
        title = ad["title"][1] if is_en else ad["title"][0]
        if not title:
            continue
        parts.append(ad_banner_link(ad, is_en) if ad.get("banner")
                     else text_ad_card(ad, is_en, "gd-ix-card dp-sp-card"))
        break  # 只放一张（2026-12-08 批准）
    if not parts:
        return ""
    return f'<aside class="dp-sp" aria-label="{"Ads" if is_en else "广告"}">{"".join(parts)}</aside>'


GUIDE_PAGE_ADS = _load_simple_ads("guide-page-ads", ("ai", "crypto", "bank", "cloud", "esim", "software"))


def guide_page_ads_html(cat: str, lang: str) -> str:
    is_en = lang == "en"
    parts = []
    for ad in GUIDE_PAGE_ADS.get(cat, []):
        if ad.get("google"):
            return (f'<aside class="gd-sp-box ga-slot" aria-label="{"Ads" if is_en else "广告"}">'
                    f'{ga_unit(ad, is_en)}</aside>')
        title = ad["title"][1] if is_en else ad["title"][0]
        if not title:
            continue
        parts.append(ad_banner_link(ad, is_en) if ad.get("banner")
                     else text_ad_card(ad, is_en, "gd-ix-card gd-sp-card"))
        break  # 只放一张（2026-12-08 批准）
    if not parts:
        return ""
    return f'<aside class="gd-sp-box" aria-label="{"Ads" if is_en else "广告"}">{"".join(parts)}</aside>'


def gi_cards_with_ads(cards: list[str], lang: str, page: int) -> list[str]:
    """指南合集每一页：第 5 个位置放一张广告、列表末尾再放一张；本页不足 5 篇时只在末尾放一张。
    2026-12-08 Jun 定的固定规则（筛选视图同规则，见 gi_filter JS）；广告内容取「指南合集广告卡」里第一张通用（未限分类）的。"""
    out = list(cards)
    items = [it for it in guide_ad_items(lang) if not it["cat"]]
    if not items or not out:
        return out
    html = items[0]["html"]
    if len(out) >= 5:
        out.insert(4, html)
    out.append(html)
    return out


def gi_ads_tpl(lang: str) -> str:
    """筛选视图用：全部广告放进 <template>，JS 按分类挑出来插进筛选结果。"""
    items = guide_ad_items(lang)
    if not items:
        return ""
    return '<template id="gi-ads">' + "".join(it["html"] for it in items) + "</template>"


def guide_ad_items(lang: str) -> list[dict]:
    """指南合集页的广告：[{pos, cat, html}]，html 是一个 <li>。"""
    is_en = lang == "en"
    out = []
    for ad in GUIDE_ADS:
        if ad.get("google"):
            out.append({"pos": ad["pos"], "cat": ad["cat"],
                        "html": f'<li class="gd-sp ga-slot" data-sp-pos="{ad["pos"]}" data-k="{e(ad["cat"])}">'
                                f'{ga_unit(ad, is_en)}</li>'})
            continue
        title = ad["title"][1] if is_en else ad["title"][0]
        if not title:
            continue
        inner = ad_banner_link(ad, is_en) if ad.get("banner") else text_ad_card(ad, is_en, "gd-ix-card")
        out.append({"pos": ad["pos"], "cat": ad["cat"],
                    "html": f'<li class="gd-sp" data-sp-pos="{ad["pos"]}" data-k="{e(ad["cat"])}">{inner}</li>'})
    return out


def cat_ad_row(ad: dict, lang: str) -> str:
    is_en = lang == "en"
    if ad.get("google"):
        return f'<li class="cat-sp ga-slot">{ga_unit(ad, is_en)}</li>'
    title = ad["title"][1] if is_en else ad["title"][0]
    if not title:
        return ""
    if ad.get("banner"):
        return f'<li class="cat-sp is-ban">{ad_banner_link(ad, is_en)}</li>'
    desc = ad["desc"][1] if is_en else ad["desc"][0]
    label = "Ad" if is_en else "广告"
    img = ad["image"]
    if img and not re.match(r"^(https?://|/)", img):
        img = "/" + img.lstrip("/")
    ico = (f'<img class="fav" src="{e(img)}" width="26" height="26" alt="" loading="lazy" decoding="async">'
           if img else f'<span class="fav-fallback" aria-hidden="true">{e(title[:1].upper())}</span>')
    snip = f'<span class="cat-snip">{e(desc)}</span>' if desc else ""
    return (
        f'<li class="cat-sp"><a class="cat-card" href="{e(ad["url"])}" target="_blank" rel="sponsored noopener">'
        f'<span class="cat-crow"><span class="ico-col cat-ico-col">{ico}</span><span class="cat-cmain">'
        f'<h3 class="cat-ct">{e(title)}</h3>'
        f'<span class="cat-csub"><span class="aff-tag">{label}</span></span></span></span>'
        f'{snip}</a></li>'
    )


def cat_rows_with_ads(rows: list[str], slug: str, key: str, lang: str) -> str:
    out = list(rows)
    prev_pos, prev_idx = None, -1
    for ad in CAT_ADS.get(slug, {}).get(key, []):
        html = cat_ad_row(ad, lang)
        if html:
            # 同一位置多条：接在上一条后面，保持配置顺序
            idx = prev_idx + 1 if ad["pos"] == prev_pos else min(ad["pos"] - 1, len(out))
            out.insert(idx, html)
            prev_pos, prev_idx = ad["pos"], idx
    return "".join(out)


def split_cat_sections(slug: str, deals: list[dict], today) -> list[tuple[dict, list[dict]]]:
    """按 CAT_SECTIONS 的顺序把条目分到各 H2 小节：一条只进第一个命中的小节，
    没命中的落到 "more"。空小节不渲染（不输出空 H2），但 "more" 例外（见下）。
    条目一条不丢：定义里没写 more 的分类，剩下的一律挂在最后一节。

    2026-12-01 Jun 定稿：每个分类页结尾都要有一节「更多...」（胶囊最后一枚也跳到这里），
    所以 "more" 即使 0 条也保留——它同时是底部导语 / FAQ / 最近收录的落点。
    """
    meta = CAT_SECTIONS.get(slug) or []
    if not meta:
        return []
    buckets: dict[str, list[dict]] = {str(m["key"]): [] for m in meta}
    rest: list[dict] = []
    # 2026-12-03 Zov：bank 改成纯业务小节；2026-12-04 起为 5 节（signup / ucard / remit / cashback / more，
    # 原 brokerage 并进 signup，「更多」只挂指南），
    # 没有时间维度的「近期截止」，所以这里也不再做到期优先；其余 5 个分类照旧。
    for deal in deals:
        # 人工点名（SECT_PIN）：关键词判不出类型的条目由这里定小节；
        # 点名到 "more" 表示「明确不进任何业务节」，落到「更多…」（不能当普通 pin 处理，
        # 否则会被忽略、又被关键词拉回 signup）。
        pin = SECT_PIN.get(str(deal.get("id") or ""))
        if pin == "more" and "more" in buckets:
            rest.append(deal)
            continue
        if pin and pin in buckets and pin != "more":
            buckets[pin].append(deal)
            continue
        for m in meta:
            k = str(m["key"])
            if k == "more":
                continue
            if sect_match(k, deal, today, slug):
                buckets[k].append(deal)
                break
        else:
            rest.append(deal)
    has_more = "more" in buckets
    if has_more:
        buckets["more"] = rest
    elif rest:
        buckets[str(meta[-1]["key"])].extend(rest)
    return [
        (m, buckets[str(m["key"])])
        for m in meta
        if buckets.get(str(m["key"])) or (has_more and str(m["key"]) == "more")
    ]


def order_category_deals(deals: list[dict], slug: str, today=None, lang: str = "zh") -> list[dict]:
    """分类列表排序：分层排序（口径见 score_deal 与 docs/scoring.md），再做服务商多样性护栏。

    排序键 (-S, -added_at, id)：S 编码门槛层 → 价值档 → 7 天内到期 → 刚需，同 S 新收录在前。
    每个分类前 10 条同一服务商最多 2 条，超出的顺延到第 11 位起。
    """
    today = today or today_local()
    scored = [(score_deal(d, today, lang), d) for d in deals]
    # 三段稳定排序，等价于元组键 (-S, -added_at, id)
    scored.sort(key=lambda pair: pair[1]["id"])
    scored.sort(
        key=lambda pair: str(pair[1].get("added_at") or pair[1].get("added") or ""),
        reverse=True,
    )
    scored.sort(key=lambda pair: round(pair[0]["S"], 1), reverse=True)
    return diversity_guard([d for _, d in scored])


# 分类页「更多...」顶部的常青指南入口（2026-12-03 Zov 拍板：eSIM → 银行 → AI）
# 哪个分类挂哪些指南只在这里映一次；文案与图标放在指南自己的 card 字段里（i18n.py），
# 不在渲染函数里写死，第四、五份指南就不用复制一遍这段 HTML。每条是一张暖橙卡，
# 不进入 cat-list，不影响卡片排序与计数。
# 2026-12-03 晚：一份分类可以挂多篇（eSIM / bank 同时挂两篇 TopCashback 提醒卡），
# 所以值统一写成列表（顺序即页面上从上到下的顺序）。
CAT_GUIDE_SLUGS = {c: () for c in ("esim", "bank", "ai", "cloud", "software")}
# 2026-12-07 起全部指南都是 content/guides/*.md（Pages CMS「文章」集合，见 md_guides.py），GUIDES 只从这里来。
# 顺序：GUIDE_ORDER（原手写 30 篇，详情页「所在指南」的先后与之一致）在前，其余按 md 读入顺序；
# 写了分类、还没排进「分类页文章」的新文章追加到所属分类「更多」小节末尾；文件删掉的 slug 自动跳过。
# 2026-12-08 起顺序只在 content/settings/category-guides.yml（Pages CMS「分类页文章」）；上面的表已清空，
# 文件缺失 / 写坏时每类按 GUIDES 顺序自动排（不再保留一份过时的手排兜底）。
def _load_cat_guides(fallback: dict) -> dict:
    path = ROOT / "content" / "settings" / "category-guides.yml"
    if not path.exists():
        return fallback
    try:
        import yaml  # type: ignore
        raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    except Exception as exc:
        print(f"::warning file=content/settings/category-guides.yml::分类页文章设置读不了（{exc}），本次每类按文章默认顺序自动排", file=sys.stderr)
        return fallback
    out = dict(fallback)
    if isinstance(raw, dict):
        for cat, lst in raw.items():
            if cat not in fallback:
                print(f"::warning file=content/settings/category-guides.yml::未知分类 {cat}，已忽略", file=sys.stderr)
                continue
            if lst in (None, ""):
                lst = []
            if not isinstance(lst, list):
                lst = [lst]
            out[cat] = tuple(dict.fromkeys(str(x).strip() for x in lst if str(x or "").strip()))
    return out


CAT_GUIDE_SLUGS = _load_cat_guides(CAT_GUIDE_SLUGS)
_MD = load_md_guides()
GUIDES = {s: _MD[s] for s in GUIDE_ORDER if s in _MD}
GUIDES.update({s: g for s, g in _MD.items() if s not in GUIDES})
for _c, _v in CAT_GUIDE_SLUGS.items():
    for _s in _v:
        if _s not in GUIDES:
            print(f"  ! 分类页文章：{_c} 里的 {_s} 没有这篇文章（或未上线），已跳过", file=sys.stderr)
CAT_GUIDE_SLUGS = {c: tuple(s for s in v if s in GUIDES) for c, v in CAT_GUIDE_SLUGS.items()}
_PLACED = {s for v in CAT_GUIDE_SLUGS.values() for s in v}
# 文章表单「还放进哪些分类页」：没在该分类列表里的追加到末尾（2026-12-08）
for _slug, _g in GUIDES.items():
    for _c in _g.get("show_in") or ():
        if _c in CAT_GUIDE_SLUGS and _slug not in CAT_GUIDE_SLUGS[_c]:
            CAT_GUIDE_SLUGS[_c] = tuple(CAT_GUIDE_SLUGS[_c]) + (_slug,)
for _slug, _g in GUIDES.items():
    if _slug not in _PLACED and _g["cat"] in CAT_GUIDE_SLUGS:  # crypto 分类页已删，不再补挂
        CAT_GUIDE_SLUGS[_g["cat"]] = tuple(CAT_GUIDE_SLUGS.get(_g["cat"], ())) + (_slug,)


CAT_GUIDE_MAX = 5


def cat_guide_card(lang: str, slug: str) -> str:
    """分类页「更多...」顶部的常青指南入口（只给 CAT_GUIDE_SLUGS 里的分类）。"""
    is_en = lang == "en"
    html = []
    shown = [g for g in CAT_GUIDE_SLUGS.get(slug, ()) if GUIDES.get(g) and guide_in(g, lang)]
    for guide_slug in shown[:CAT_GUIDE_MAX]:
        guide = GUIDES.get(guide_slug)
        card = guide["card"]
        kicker = card["kicker"][1] if is_en else card["kicker"][0]
        title = card["title"][1] if is_en else card["title"][0]
        desc = card["desc"][1] if is_en else card["desc"][0]
        html.append(
            f'<a class="cat-guide" href="/{e(guide_path(str(guide["slug"]), lang))}">'
            f'<span class="cat-guide-i">{icon(str(card["icon"]), "cat-guide-ico")}</span>'
            f'<span class="cat-guide-body">'
            f'<span class="cat-guide-k">{e(kicker)}</span>'
            f'<strong class="cat-guide-t">{e(title)}</strong>'
            f'<span class="cat-guide-d">{e(desc)}</span></span>'
            f'{icon("chevron", "cat-guide-arr")}</a>'
        )
    if len(shown) > CAT_GUIDE_MAX:
        # 2026-12-08 Jun：分类页最多挂 CAT_GUIDE_MAX 篇（按「分类页文章」顺序），其余走「全部指南」
        html.append(
            f'<p class="cat-arch"><span>{"More guides in this category" if is_en else "本分类还有更多指南"}</span>'
            f'<a href="/{"en/" if is_en else ""}guides/">{"All guides" if is_en else "全部指南"}</a></p>'
        )
    return "".join(html)


def _guide_deal_ids(node, out: list[str]) -> None:
    """递归收集一份指南数据里引用的全部条目 id（榜单项、对比表行、近期变动、文章式指南的 deal 链接）。"""
    if isinstance(node, dict):
        val = node.get("id")
        if isinstance(val, str):
            out.append(val)
        for child in node.values():
            _guide_deal_ids(child, out)
    elif isinstance(node, (list, tuple)):
        for child in node:
            _guide_deal_ids(child, out)


_DEAL_GUIDES: dict[str, list[str]] | None = None

# 2026-12-05：详情页「所在指南」兜底。没被任何指南点名收录的条目，按它在分类页所在的小节
# 挂一张该主题的常青指南（每页最多 1 张），让 700 多个详情页都能链回主题中心页。
# 只给有「主题汇总型」指南的分类配兜底：bank / crypto / software 现有指南都是单个活动的
# 实操（Maya 邀请、WinXDVD 日历……），硬挂到不相干的条目上反而像推广，等有汇总指南再加。
# 键是 split_cat_sections 的小节 key；只列主题与指南确实对得上的小节，没列的小节不挂兜底
# （如 ai/apps、cloud/domain、esim/deposit：现有指南讲的不是这些，硬挂会文不对题）。
SECTION_GUIDE_FALLBACK: dict[str, dict[str, tuple[str, ...]]] = {
    "ai": {"api": ("free-ai-api-credits",), "coding": ("opencode-free-models",)},
    "cloud": {"always": ("cloud-free-tier-comparison",), "credits": ("cloud-free-tier-comparison",)},
    "esim": {"free": ("free-esim-trials",)},
}

# 2026-12-05 站长：eSIM 分类的每个详情页（中英、含归档）都挂「免费 eSIM 盘点」指南；
# 已被别的指南点名或已按小节兜底的，追加在后面（去重），不替换原有的那张。
# 整类详情页必挂的文章：来自文章表单「这些分类的详情页全挂本文」（all_deals_in），按 GUIDES 顺序（2026-12-08 起不再写死）
CATEGORY_GUIDE_ALWAYS: dict[str, tuple[str, ...]] = {}
for _slug, _g in GUIDES.items():
    for _c in _g.get("always_in") or ():
        CATEGORY_GUIDE_ALWAYS[_c] = CATEGORY_GUIDE_ALWAYS.get(_c, ()) + (_slug,)

_DEAL_SECTION: dict[str, str] = {}


def deal_section_key(deal: dict, today) -> str:
    """条目在分类页落在哪个 H2 小节（与 split_cat_sections 同一套判定，含 SECT_PIN）。"""
    did = str(deal.get("id") or "")
    if did in _DEAL_SECTION:
        return _DEAL_SECTION[did]
    key = ""
    for meta, items in split_cat_sections(str(deal.get("category") or ""), [deal], today):
        if items:
            key = str(meta["key"])
            break
    _DEAL_SECTION[did] = key
    return key


def fallback_guide_slugs(deal: dict, today) -> list[str]:
    rules = SECTION_GUIDE_FALLBACK.get(str(deal.get("category") or ""))
    if not rules:
        return []
    sect = deal_section_key(deal, today)
    slugs = rules.get(sect, ())
    return [s for s in slugs if s in GUIDES][:1]


# ------------------------------------ 详情页 → 指南：按类目 + 品牌/主题词补齐相关指南（2026-12-07 Gemini 第三刀）
# 诊断（Gemini SEO 体检）：803 个详情页里只有 484 个能链回指南，其中 5 篇吃掉 441 条，
# 其余 28 篇几乎只能从汇总页点到。机制本来就有（下面的「列出 → 兜底 → 整类必挂」），
# 缺的是覆盖面：原来只有「指南正文明列了这条」一种关系，准，但只覆盖被点名的条目。
# 这里补一层自动匹配，全部在构建层算一次、产物照旧：
#   · 只在同一分类内匹配（指南 cat 必须等于条目 category，free-esim-trials 这种没写 cat 的走默认值），
#     跨分类不硬挂；
#   · 指南自己的品牌/产品词与主题词（GUIDE_MATCH_TERMS）在条目的品牌、标题、一句话说明里命中才算相关；
#     一个词都没命中、小节也不搭的条目不强挂；
#   · 每个详情页最多 GUIDE_LINKS_PER_DEAL 条（含原来的那几张），已经够数的不再加；
#   · 最后扫一遍入链不足 GUIDE_MIN_INBOUND 个详情页的指南，按品牌/主题词亲和度、再按分类页小节
#     （GUIDE_MATCH_SECTIONS）往同类目的详情页补挂，直到够数或没有空位为止——只补同类目，宁缺毋滥。
GUIDE_LINKS_PER_DEAL = 3
GUIDE_MIN_INBOUND = 5
# 自然分配的门槛：命中一个品牌词（+3）就算相关；只有分类相同、词一个没中的，留给后面的平衡补挂
GUIDE_MATCH_MIN_SCORE = 3

# 每篇指南的匹配词：(品牌/产品词, 主题词)。品牌词命中标题/品牌名 +3，主题词命中标题/说明/正文 +5。
# 词都写小写，匹配前两段文本一起转小写。写词的原则：
#   · 品牌词只写这条玩意儿自己的名字（wise / lyca / claude / oracle），不写「bank」「esim」这类分类词；
#   · 主题词写只有这类内容才会出现的说法（「api 额度」「查流量」「开户奖励」），不写全分类都有的泛词，
#     否则每篇同类指南都会往每个同类条目上挂。
GUIDE_MATCH_TERMS: dict[str, tuple[tuple[str, ...], tuple[str, ...]]] = {
    "travelgoogoo-visa-free-esim-check-data-balance": (("travelgoogoo",), ("查流量", "数据余额", "balance")),
    "free-vps-2026": (("oracle", "aws", "azure", "google cloud"), ("vps", "vcpu", "云服务器")),
    "bank-bonus-roundup-2026-12": ((), ("开户奖励", "办卡", "checking", "账户奖励")),
    "topcashback-asda-mobile-uk-esim": (("asda",), ("topcashback",)),
    "chatgpt-subscription-api-credits": (("chatgpt", "openai"), ("api 额度", "api credit")),
    "free-esim-trials": ((), ()),  # 已是全站最大的汇入指南（195 个详情页），不再自动加
    "change-wise-wisetag": (("wise",), ("wisetag",)),
    "free-ai-api-credits": ((), ("免费 api", "api 额度", "免费额度")),
    "topcashback-lyca-mobile-us": (("lyca",), ("topcashback",)),
    "topcashback-lebara-uk-esim": (("lebara",), ("topcashback",)),
    "google-workspace-turkey-domain": (("workspace",), ("域名", "domain")),
    "opencode-free-models": (("opencode",), ()),
    "maya-referral-dito": (("maya", "dito"), ()),
    "sendwave-uk-maya-first-transfer": (("sendwave",), ()),
    "alwaysdata-free-plan": (("alwaysdata",), ()),
    "cloud-free-tier-comparison": (("oracle", "aws", "azure", "google cloud"), ("免费额度", "free tier")),
    "google-ai-plan-api-credits": (("gemini", "google ai"), ("api 额度",)),
    "ai-startup-credits": ((), ("初创", "startup", "创业额度")),
    "winxdvd-christmas-giveaway": (("winxdvd",), ("圣诞", "限免")),
    "makefun-real-earnings": (("make.fun", "makefun"), ()),
    "wajo-og-fo-invite": (("wajo",), ()),
    "esim-pdp-authentication-failure": ((), ("pdp", "apn", "有信号")),
    "fix-esim-activation-errors-3-8-timeout": ((), ("激活失败", "下载失败", "eid")),
    "free-test-esim-qr-codes": ((), ("测试二维码", "qr 码")),
    "google-ai-region-not-available": (("gemini", "google ai"), ("地区不可用",)),
    "reset-gemini-app-history": (("gemini",), ()),
    "claude-code-usage-limits": (("claude",), ("用量限制",)),
    "wise-account-deactivated": (("wise",), ("封号", "停用", "申诉")),
    "crypto-deposit-not-credited": ((), ("充值未到账", "txid", "转账未到账")),
    "github-student-pack-rejected": (("github",), ("学生", "student")),
    "topcashback-missing-cashback-claim": (("topcashback",), ("返现未追踪", "missing cashback")),
    "povnomad-advent-calendar": (("povnomad",), ("抽奖", "advent")),
    "esim-compatible-phones-devices-list": (("iphone", "samsung", "pixel"), ("机型", "手机型号")),
}

# 每篇指南「讲的是哪一块」：分类页里的 H2 小节 key（split_cat_sections 那套）。
# 词命中不上的时候用它兜底——同类目同一个小区块，才算相关；跨小节不硬挂。
# 空着的表示词匹配已经够（free-esim-trials 这类全站汇入的大指南不需要再补）。
GUIDE_MATCH_SECTIONS: dict[str, tuple[str, ...]] = {
    "travelgoogoo-visa-free-esim-check-data-balance": ("free",),
    "topcashback-asda-mobile-uk-esim": ("free", "destinations", "keep"),
    "topcashback-lyca-mobile-us": ("free", "destinations", "keep"),
    "topcashback-lebara-uk-esim": ("free", "destinations", "keep"),
    "change-wise-wisetag": ("remit",),  # Wisetag 只出现在汇款类页面，别挂到开户奖励上
    "maya-referral-dito": ("signup",),
    "sendwave-uk-maya-first-transfer": ("remit",),
    "alwaysdata-free-plan": ("hosting", "always"),
    "wajo-og-fo-invite": ("apps",),
    "esim-pdp-authentication-failure": ("free", "destinations", "keep"),
    "fix-esim-activation-errors-3-8-timeout": ("free", "destinations", "keep"),
    "free-test-esim-qr-codes": ("free", "destinations", "keep"),
    "povnomad-advent-calendar": ("free", "destinations"),
    "google-ai-region-not-available": ("apps", "api"),
    "reset-gemini-app-history": ("apps",),
    "claude-code-usage-limits": ("coding",),
    "wise-account-deactivated": ("remit",),
    "crypto-deposit-not-credited": ("exchange",),  # 交易所入金是这类排障的真实场景；交易/比赛小节不挂
    "github-student-pack-rejected": ("student", "developer"),
    "topcashback-missing-cashback-claim": ("cashback",),
}
# 规划结果：条目 id → 本次构建补上的相关指南 slug（write_deal_pages 里算一次）
_GUIDE_MATCHED: dict[str, list[str]] = {}


def _guide_cat(slug: str) -> str:
    return str((GUIDES.get(slug) or {}).get("cat") or "")


def _guide_match_score(deal: dict, slug: str) -> int:
    """一条条目对一篇指南的相关度：品牌词命中标题/品牌名 +3，主题词命中标题/说明/正文 +5。只做同类目。"""
    cat = _guide_cat(slug)
    if cat and str(deal.get("category") or "") != cat:
        return 0
    brands, topics = GUIDE_MATCH_TERMS.get(slug, ((), ()))
    head = f'{deal.get("brand") or ""} {deal.get("title") or ""}'.lower()
    body = " ".join(str(deal.get(k) or "") for k in ("title", "highlight", "content", "regions")).lower()
    score = 0
    for w in brands:
        if w and w in head:
            score += 3
    for w in topics:
        if w and w in body:
            score += 5
    return score


def base_guide_slugs(deal_id: str, deal: dict | None, today) -> list[str]:
    """详情页「所在指南」原有关系：指南正文明列的 → 按小节兜底 1 张 → 整类必挂的追加（去重）。"""
    global _DEAL_GUIDES
    if _DEAL_GUIDES is None:
        _DEAL_GUIDES = {}
        for guide_slug, guide in GUIDES.items():
            ids: list[str] = []
            _guide_deal_ids(guide.get("sections", []), ids)
            _guide_deal_ids(guide.get("table", []), ids)
            for ref in dict.fromkeys(ids):
                _DEAL_GUIDES.setdefault(ref, []).append(guide_slug)
    slugs = list(_DEAL_GUIDES.get(deal_id, []))
    if not slugs and deal is not None:
        slugs = fallback_guide_slugs(deal, today or today_local())
    if deal is not None:
        for extra in CATEGORY_GUIDE_ALWAYS.get(str(deal.get("category") or ""), ()):
            if extra in GUIDES and extra not in slugs:
                slugs.append(extra)
    return slugs


def plan_guide_matches(deals: list[dict], today) -> None:
    """算一遍「哪些详情页补挂哪篇指南」，结果写进 _GUIDE_MATCHED（write_deal_pages 开头调一次）。

    两遍：
    1. 按 GUIDE_MATCH_TERMS 的命中分数自然分配，每页最多补到 GUIDE_LINKS_PER_DEAL 条；
    2. 平衡：入链数不足 GUIDE_MIN_INBOUND 的指南，按（命中分数 + 同类目小节 5 分）从高到低
       补挂到还有空位的详情页；同分优先挂到目前链接更少的页面，别让补挂全挤在一页上。
    只补同类目，候选用尽就停：够不到 5 个只能说明站内真没有相关内容，不硬凑。
    """
    _GUIDE_MATCHED.clear()
    order = {s: i for i, s in enumerate(GUIDE_SLUGS)}
    base: dict[str, list[str]] = {}
    for deal in deals:
        did = str(deal.get("id") or "")
        base[did] = base_guide_slugs(did, deal, today)
    counts: dict[str, int] = {s: 0 for s in GUIDE_SLUGS}
    for slugs in base.values():
        for s in set(slugs):
            counts[s] = counts.get(s, 0) + 1
    slots = {did: max(0, GUIDE_LINKS_PER_DEAL - len(slugs)) for did, slugs in base.items()}

    # 第一遍：自然匹配（词命中 ≥ GUIDE_MATCH_MIN_SCORE 才算，按分数、再按 GUIDES 顺序）
    for deal in deals:
        did = str(deal.get("id") or "")
        if slots.get(did, 0) <= 0:
            continue
        scored = sorted(
            ((_guide_match_score(deal, s), -order[s], s) for s in GUIDE_SLUGS if s not in base[did]),
            reverse=True,
        )
        for score, _, slug in scored:
            if score < GUIDE_MATCH_MIN_SCORE or slots[did] <= 0:
                break
            _GUIDE_MATCHED.setdefault(did, []).append(slug)
            base[did].append(slug)
            counts[slug] += 1
            slots[did] -= 1

    # 第二遍：平衡（只给不足 5 个详情页的指南补挂）
    for slug in sorted(GUIDE_SLUGS, key=lambda s: (counts.get(s, 0), s)):
        if counts.get(slug, 0) >= GUIDE_MIN_INBOUND:
            continue
        sect_ok = GUIDE_MATCH_SECTIONS.get(slug, ())
        cands = []
        for deal in deals:
            did = str(deal.get("id") or "")
            if slots.get(did, 0) <= 0 or slug in base[did]:
                continue
            if _guide_cat(slug) != str(deal.get("category") or ""):
                continue  # 跨分类不挂
            score = _guide_match_score(deal, slug)
            same_sect = 1 if deal_section_key(deal, today) in sect_ok else 0
            if score <= 0 and not same_sect:
                continue  # 词也没中、小节也不搭：不硬挂
            cands.append((score + 5 * same_sect, -slots[did], did))
        cands.sort(reverse=True)
        for score, _, did in cands:
            if counts.get(slug, 0) >= GUIDE_MIN_INBOUND:
                break
            if slots.get(did, 0) <= 0 or slug in base[did]:
                continue
            _GUIDE_MATCHED.setdefault(did, []).append(slug)
            base[did].append(slug)
            counts[slug] += 1
            slots[did] -= 1


def deal_guide_cards(deal_id: str, lang: str, deal: dict | None = None, today=None) -> str:
    """详情页底部的「所在指南」入口卡：哪些指南引用了这条，就按 GUIDES 顺序挂哪几张；
    一篇都没引用时，按小节兜底挂 1 张主题指南（SECTION_GUIDE_FALLBACK）；
    CATEGORY_GUIDE_ALWAYS 里的分类指南再追加在后面（去重）；
    还没到 3 张时，接上 plan_guide_matches 按类目/品牌词补的相关指南
    （2026-12-07 Gemini 第三刀：孤儿指南入链）。"""
    slugs = base_guide_slugs(deal_id, deal, today)
    for extra in _GUIDE_MATCHED.get(deal_id, []):
        if len(slugs) >= GUIDE_LINKS_PER_DEAL:
            break
        if extra in GUIDES and extra not in slugs:
            slugs.append(extra)
    if not slugs:
        return ""
    is_en = lang == "en"
    cards = []
    for guide_slug in slugs:
        if not guide_in(guide_slug, lang):
            continue
        guide = GUIDES[guide_slug]
        card = guide["card"]
        kicker = card["kicker"][1] if is_en else card["kicker"][0]
        title = card["title"][1] if is_en else card["title"][0]
        # 2026-12-05 用户：关联挂件（本条所属指南）比普通推荐高亮，统一用 .gd-link-card.is-key。
        cards.append(
            f'<li><a class="gd-link-card is-key" href="/{e(guide_path(str(guide["slug"]), lang))}">'
            f'<span class="gd-link-b"><span class="gd-link-k">{e(kicker)}</span>'
            f'<span class="gd-link-t">{e(title)}</span></span>'
            f'{icon("chevron", "gd-link-i")}</a></li>'
        )
    if not cards:
        return ""
    return f'<ul class="dp-guides gd-links gd-cards">{"".join(cards)}</ul>'


# 分类页英文标题里的月份（{my} 占位）：按构建当天的北京时间生成，不写死月份。
# 与 date.strftime("%b") 同形，但固定英文缩写，不随服务器 locale 变。
_MONTHS_EN = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")


def render_category_page(
    slug: str, cat_deals: list[dict], expired_n: int, en_map: dict, today, lang: str,
    live_slugs: set[str] | None = None,
) -> str:
    """一个分类目录页（单语）：面包屑 + 标题导语 + 全部活跃条目 + 其他分类导航。

    live_slugs：本语言下在架（非 expired）条目所在的分类；2026-12-13 起在架 0 条的分类
    （crypto）不进底部切换条，有货自动回来。None = 不过滤（保持旧行为）。
    """
    set_lang(lang)
    is_en = lang == "en"
    pick = 1 if is_en else 0
    cs_btn, cs_modal = cat_search_parts(lang)
    meta = CATEGORY_PAGE[slug]
    # 2026-12-09：标题里的在架数量用 len(cat_deals) 现算（{n} 占位），不写死数字——
    # 站每天新增条目，写死的「186 个在架优惠」几天就成假信息。
    # 2026-12-12：英文分类标题的月份 / 年份（{my}）也按构建当天的北京时间生成，跨月那天
    # 每日重建会自动换成新月份；中文侧不使用 {my}，标题不变。
    live_n = str(len(cat_deals))
    h1 = meta["h1"][pick]
    month_year = f"{_MONTHS_EN[today.month - 1]} {today.year}" if is_en else ""
    seo_title = list_title(
        meta["title"][pick].replace("{n}", live_n).replace("{my}", month_year), is_en
    )
    lead = meta["lead"][pick]
    desc = fit_description(meta["desc"][pick].replace("{n}", live_n))
    # 面包屑的当前页用「短分类名」，避免和下面一模一样的 H1 长尾标题重复
    # （2026-12-01 Jun 指出）；H1 本身保持长尾不动。英文页走 CAT_EN 的短名。
    cat_short = (
        CAT_EN.get(slug, (CAT_META[slug]["label"], ""))[0] if is_en
        else CAT_META[slug]["label"]
    )

    site_name = "CLMOW" if is_en else "CLMOW"
    home = "/en/" if is_en else "/"
    canon = cat_url(slug, lang)
    other_lang = "zh" if is_en else "en"
    switch_href = "/" + cat_path(slug, other_lang)
    switch_lang = "zh-CN" if is_en else "en"
    switch_aria = ui("cat_switch_aria_zh") if is_en else ui("cat_switch_aria")
    cat_icon = CAT_ICON.get(slug, "software")
    og_image = OG_IMAGE_EN if is_en else OG_IMAGE
    og_locale = "en_US" if is_en else "zh_CN"
    og_locale_alt = "zh_CN" if is_en else "en_US"

    lastmod = max(
        (lastmod_of(d, today.isoformat()) for d in cat_deals),
        default=today.isoformat(),
    )

    # 2026-12-13 站长点单「1234」：在架 0 条的分类页（crypto）自动 noindex, follow——
    # 页面、URL、样式一字不动（只是 <head> 里一条 meta），有货重建后自动恢复 index。
    # 有货分类逐字节不变（Hark 口径：看不出变化、URL 不动、有货自动恢复）。
    robots = "noindex, follow" if not cat_deals else "index, follow, max-image-preview:large"

    rows = "".join(cat_row(d, en_map.get(d["id"], {}), lang, today) for d in cat_deals)
    if not rows:
        rows = f'<li class="cat-empty">{ui("cat_empty")}</li>'

    # H2 子主题分区（2026-12-01）：整块列表按 CAT_SECTIONS 拆开，每节一个 <h2> + 一句导语 +
    # 原来的 ul.cat-list。卡片标记与样式一字未改（还是 a.cat-card），只是多了上层锚点，
    # 「学生免费」「免绑卡」「永久免费实例」「黑五主机」这类长尾词在页面上终于有了标题落点。
    sections_html = []
    jump_html = ""
    more_sec = None
    more_deals: list[dict] = []
    sec_pairs = list(split_cat_sections(slug, cat_deals, today) if cat_deals else [])
    for sec, sec_deals in sec_pairs:
        key = str(sec["key"])
        if key == "more":
            # 先存着："更多..." 不放这里渲染，它要包住页面底部的导语 / FAQ / 最近收录
            more_sec, more_deals = sec, sec_deals
            continue
        sec_rows = cat_rows_with_ads(
            [cat_row(d, en_map.get(d["id"], {}), lang, today) for d in sec_deals], slug, key, lang)
        sections_html.append(
            f'<section class="cat-sec" id="sec-{e(key)}">'
            f'<h2 class="cat-h2">{e(sec["h2"][pick])}'
            f'<span class="cat-h2-n">{len(sec_deals)}</span></h2>'
            f'<p class="cat-h2-lead">{e(sec["lead"][pick])}</p>'
            f'<ul class="cat-list">{sec_rows}</ul></section>'
        )
    # 小节快捷跳转条：分类页有 ≥2 个 H2 小节时才出现（手机 138 条一屏滑不动）。
    # 只做锚点跳转，不改变条目归属；计数来自同一份 split 结果，和 H2 上的数字一致。
    # 2026-12-01 终稿（照 135887/135890 两张截图）：单行 26px 胶囊，和「‹ 返回首页 / EN /
    # 真正免费」同一套语言；条底用暖米白 .94 + blur 融进页面。胶囊内不放条数
    # （参考图里是干净的短标签，宽数字胶囊会把胶囊抽长）——条数仍写在 aria-label
    # 与 H2 右侧的小徽标里，信息一点没丢；真的横滑溢出时才出右端渐隐 + •••（assets/js/jump.js）。
    if len(sec_pairs) >= 2:
        short_map = CAT_SECT_SHORT.get(slug, {})
        jump_lis = ""
        for idx, (sec, sec_deals) in enumerate(sec_pairs):
            skey = str(sec["key"])
            sec_title = sec["h2"][pick]
            lines = (short_map.get(skey) or ((sec_title,),))[pick]
            lbl_html = e("".join(lines) if not is_en else " ".join(lines))
            cls = "cat-jump-a is-on" if idx == 0 else "cat-jump-a"
            n_aria = f" {len(sec_deals)}" if sec_deals else ""
            jump_lis += (
                f'<li><a class="{cls}" href="#sec-{e(skey)}" data-sec="sec-{e(skey)}" '
                f'aria-label="{e(sec_title)}{n_aria}">'
                f'<span class="cat-jump-t">{lbl_html}</span></a></li>'
            )
        jump_html = (
            f'<nav class="cat-jump" aria-label="{e("快速跳转" if not is_en else "Jump to section")}">'
            f'<ul>{jump_lis}</ul>'
            f'<button class="cat-jump-more" type="button" '
            f'aria-label="{e("向右看更多小节" if not is_en else "More sections")}">'
            f'<span aria-hidden="true">•••</span></button></nav>'
        )
    if not sections_html:
        sections_html.append(f'<ul class="cat-list">{rows}</ul>')

    # 底部 FAQ：每个分类 4 条专属长尾问答，同时输出 FAQPage 结构化数据（同一段 JSON-LD
    # 里并列一组节点，CollectionPage/ItemList 仍各自合法，check_schema.py 照旧通过）。
    faq_nodes = []
    faq_html = ""
    faqs = CAT_FAQ.get(slug) or []
    if faqs:
        dt_dd = "".join(
            f'<dt>{e(item["q"][pick])}</dt><dd>{e(item["a"][pick])}</dd>' for item in faqs
        )
        faq_html = f'<section class="cat-faq"><h2>{ui("cat_faq_h2")}</h2><dl>{dt_dd}</dl></section>'
        faq_nodes.append(
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "@id": canon + "#faq",
                "url": canon,
                "inLanguage": "en" if is_en else "zh-CN",
                "isPartOf": {"@type": "WebSite", "@id": SITE_WEB_ID},
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": item["q"][pick],
                        "acceptedAnswer": {"@type": "Answer", "text": item["a"][pick]},
                    }
                    for item in faqs
                ],
            }
        )

    # 最近收录：按收录时间取最新 3 条（都是本分类已经列出的条目，不引入新链接面）。
    latest_html = ""
    newest = sorted(
        cat_deals,
        key=lambda d: str(d.get("added_at") or d.get("added") or ""),
        reverse=True,
    )[:3]
    if newest:
        latest_lis = []
        for d in newest:
            raw_t = (en_map.get(d["id"], {}).get("title") or d.get("title", "")) if is_en else d.get("title", "")
            _, t_text = title_parts(raw_t)
            latest_lis.append(
                f'<li><a href="/{e(deal_path(d["id"], lang))}">'
                f'<span class="cl-t">{e(t_text)}</span>'
                f'<span class="cl-d">{e(added_day(d, today))}</span></a></li>'
            )
        latest_html = (
            f'<section class="cat-latest"><h2>{ui("cat_latest_h2")}</h2>'
            f'<p class="cat-h2-lead">{ui("cat_latest_note")}</p>'
            f'<ul class="cat-latest-list">{"".join(latest_lis)}</ul></section>'
        )

    # 其他分类的横向切换条（不包含当前分类），图标与首页分区一致；
    # 没有分类页的分类（crypto，2026-12-13 删页）与在架 0 条的分类都不进入口。
    chips = []
    for other_slug, other_meta in CAT_META.items():
        if other_slug == slug or other_slug not in CAT_PAGE_SLUGS:
            continue
        if live_slugs is not None and other_slug not in live_slugs:
            continue
        label = CAT_EN.get(other_slug, (other_meta["label"], ""))[0] if is_en else other_meta["label"]
        chips.append(
            f'<a class="cat-chip" href="/{e(cat_path(other_slug, lang))}">'
            f'{icon(CAT_ICON.get(other_slug, "software"), "cat-chip-i")}<span>{e(label)}</span></a>'
        )

    archive_line = ""
    if expired_n:
        archive_line = (
            f'<p class="cat-arch">{icon("archive", "cat-arch-i")}'
            f'<span>{ui("cat_archive_note", n=expired_n)}</span>'
            f'<a href="/{e(archive_path(lang))}">{ui("cat_archive_link")}</a></p>'
        )

    # 底部「更多...」小节（2026-12-01 Jun 定稿）：每个分类页都有，就算一条未归类条目都没有
    # 也照样输出 —— 它同时是分类导语 / FAQ / 最近收录的落点，胶囊最后一枚「更多...」就跳到这里。
    # 有未归类条目时：H2 + 导语 + 卡片列表，再接导语 / FAQ / 最近收录；没有时省掉导语与列表，
    # H2 不带计数徽标（「0」很难看，也会让读屏把它当成一个空小节）。
    if more_sec is not None:
        mk = str(more_sec["key"])
        more_head_n = f'<span class="cat-h2-n">{len(more_deals)}</span>' if more_deals else ""
        more_body = ""
        if more_deals:
            more_rows = cat_rows_with_ads(
                [cat_row(d, en_map.get(d["id"], {}), lang, today) for d in more_deals], slug, mk, lang)
            more_body = (
                f'<p class="cat-h2-lead">{e(more_sec["lead"][pick])}</p>'
                f'<ul class="cat-list">{more_rows}</ul>'
            )
        tail_html = (
            f'<section class="cat-sec cat-sec-more" id="sec-{e(mk)}">'
            f'<h2 class="cat-h2">{e(more_sec["h2"][pick])}{more_head_n}</h2>'
            f'{cat_guide_card(lang, slug)}'
            f'{more_body}{archive_line}'
            f'<p class="cat-lead cat-lead-foot">{e(lead)}</p>'
            f'{faq_html}{latest_html}</section>'
        )
    else:
        # 没定义 "more" 的分类（目前 6 个都有，留作兼容）：底部三块照旧平铺
        tail_html = (
            f'{archive_line}<p class="cat-lead cat-lead-foot">{e(lead)}</p>'
            f'{faq_html}{latest_html}'
        )

    items = []
    for i, deal in enumerate(cat_deals, start=1):
        en = en_map.get(deal["id"], {})
        name = (en.get("title") or deal.get("title", "")) if is_en else deal.get("title", "")
        _, name = title_parts(name)
        items.append(
            {"@type": "ListItem", "position": i, "name": name, "url": deal_url(deal["id"], lang)}
        )

    ld = ld_json(
        [
            {
                "@context": "https://schema.org",
                "@type": "CollectionPage",
                "@id": canon + "#webpage",
                "url": canon,
                "name": seo_title,
                "description": desc,
                "inLanguage": "en" if is_en else "zh-CN",
                "isPartOf": {"@type": "WebSite", "@id": SITE_WEB_ID},
                "breadcrumb": {"@id": canon + "#breadcrumb"},
                **({"mainEntity": {"@id": canon + "#itemlist"}} if items else {}),
                "dateModified": lastmod,
            },
            {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "@id": canon + "#breadcrumb",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": ui("dp_crumb_home"),
                        "item": SITE_URL + ("en/" if is_en else ""),
                    },
                    {"@type": "ListItem", "position": 2, "name": h1, "item": canon},
                ],
            },
            *([{
                "@context": "https://schema.org",
                "@type": "ItemList",
                "@id": canon + "#itemlist",
                "name": h1,
                "numberOfItems": len(cat_deals),
                "itemListElement": items,
            }] if items else []),
            *faq_nodes,
        ],
        indent=2,
    )

    # 吸顶胶囊条的滚动同步只活在这一类页面（app.min.js 不上分类页），单独一个 ~1KB 的小脚本，
    # 没胶囊就不加载，首页与详情页一字节都不多背。
    jump_js = (
        f'<script src="/assets/js/jump.min.js?v={asset_ver("assets/js/jump.min.js")}" defer></script>'
        if jump_html
        else ""
    )

    return _page_model('CategoryPage', {
        'html_lang': _av(format('en' if is_en else 'zh-CN')),
        'data_lang': _av(format('en' if is_en else 'zh')),
        'today': _av(format(today.isoformat())),
        'consent_required': _av(format(CONSENT_REQUIRED)),
        'security_meta': format(security_meta()),
        'JS_CLASS_JS': format(JS_CLASS_JS),
        'seo_title': format(e(seo_title)),
        'description': _av(format(e(desc))),
        'author': _av(format(site_name)),
        'content_robots': _av(format(robots)),
        'canonical': _av(format(canon)),
        'hreflang_zh': _av(format(HREFLANG_ZH)),
        'zh_href': _av(format(cat_url(slug, 'zh'))),
        'en_href': _av(format(cat_url(slug, 'en'))),
        'og_site_name': _av(format(SITE_WEB_NAME)),
        'og_locale': _av(format(og_locale)),
        'og_locale_alt': _av(format(og_locale_alt)),
        'seo_title_attr': _av(format(e(seo_title))),
        'og_image': _av(format(og_image), '?v=', format(OG_IMAGE_VER)),
        'content_e_h1': _av(format(e(h1))),
        'style_css': _av('/assets/css/style.min.css?v=', format(asset_ver('assets/css/style.min.css'))),
        'detail_css': _av('/assets/css/detail.min.css?v=', format(asset_ver('assets/css/detail.min.css'))),
        'consent_css_link': format(consent_css_link()),
        'votes_base': _av(format(SUBMIT_ENDPOINT)),
        'jsonld': _html('\n', format(ld), '\n'),
        'adsense_head': format(adsense_head()),
        'sprite_svg': format(sprite_svg(CAT_PAGE_ICONS)),
        'href_home': _av(format(home)),
        'brand_attrs': _attrs(format(al(*U['brand_aria']))),
        'top_tg_html': format(top_tg_html()),
        'cs_btn': format(cs_btn),
        'dp_guides_pill': format(dp_guides_pill()),
        'float_html': format(dp_float_html(switch_href, switch_lang, switch_aria)),
        'crumb_attrs': _attrs(format(al(*U['dp_crumb_aria']))),
        'ui_dp_crumb_home': format(ui('dp_crumb_home')),
        'cat_short': format(e(cat_short)),
        'icon_cat_icon': format(icon(cat_icon)),
        'h1': format(e(h1)),
        'ui_cat_count': format(ui('cat_count', n=len(cat_deals))),
        'jump_html': format(jump_html),
        'join_sections_html': format(''.join(sections_html)),
        'tail_html': format(tail_html),
        'aria_label_e_ui_cat_aria': _av(format(e(ui('cat_aria')))),
        'ui_cat_other': format(ui('cat_other')),
        'join_chips': format(''.join(chips)),
        'ui_cat_all_home': format(ui('cat_all_home')),
        'ui_foot_brand': format(ui('foot_brand', y=today.year)),
        'legal_footer': format(legal_footer(lang)),
        'icp_footer': format(icp_footer()),
        'DP_FAV_JS': format(DP_FAV_JS),
        'jump_js': format(jump_js),
        'consent_js': format(consent_js()),
        'votes_js': _av('/assets/js/votes.min.js?v=', format(asset_ver('assets/js/votes.min.js'))),
        'cs_modal': format(cs_modal),
    })


def write_category_pages(deals: list[dict], en_map: dict, today, zh_only: list[dict] | None = None) -> int:
    """重建 category/ 与 en/category/：先整目录删掉，再按 CAT_PAGE_SLUGS 各写中英两份。

    2026-12-13 站长「删」：crypto 不在 CAT_PAGE_SLUGS 里，币圈分类页不再生成（中英两页一起变 404）；
    整目录重写的写法顺带把旧产物 category/crypto/ 节点也清干净。"

    zh_only：英文侧暂停的条目（hold_back_broken）——中文分类页照列（中文详情页本来就在架，
    2026-12-07 #12），英文分类页只列 deals。"""
    zh_only = zh_only or []
    for base in (CATEGORY_DIR, CATEGORY_DIR_EN):
        if base.exists():
            shutil.rmtree(base)
        base.mkdir(parents=True, exist_ok=True)

    def pick_cat(pool: list[dict], slug: str, lang: str) -> list[dict]:
        """一个分类的列表：先滤掉已归档，再按构建期的综合序（S 分 + 多样性护栏）排；中英各排各的。"""
        return order_category_deals(
            [d for d in pool if d.get("category") == slug and d.get("status") != "expired"], slug, today, lang
        )

    # 2026-12-13：切换条只列「本语言有在架条目」的分类（crypto 在架 0 条 → 不进入口，有货自动恢复）
    live_zh = {str(d.get("category") or "") for d in deals + zh_only if d.get("status") != "expired"}
    live_en = {str(d.get("category") or "") for d in deals if d.get("status") != "expired"}
    count = 0
    for slug in CAT_PAGE_SLUGS:
        cat_zh = pick_cat(deals + zh_only, slug, "zh")
        cat_en = pick_cat(deals, slug, "en")
        expired_n = len([d for d in deals if d.get("category") == slug and d.get("status") == "expired"])
        for lang, base in (("zh", CATEGORY_DIR), ("en", CATEGORY_DIR_EN)):
            out = base / slug / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            emit_page(out, finalize_model(render_category_page(
                slug, cat_zh if lang == "zh" else cat_en, expired_n, en_map, today, lang,
                live_slugs=live_zh if lang == "zh" else live_en,
            )))
            count += 1
    return count


# ------------------------------------------------- 常青指南页 /guides/<slug>/
# 2026-12-03 Zov 拍板的「免费 eSIM 常青盘点」：标题带年份、URL 不带年份，内容全部取
# data/deals.json 的在效条目——卡片图标、大陆印章与详情链接都按 id 从数据里拿，
# 这样巡检修完某条额度或停服规则，指南页不需要再改一遍代码。
# 版式与分类页共用同一个 .dp 外壳、面包屑、页脚与胶囊跳转条；正文用 .gd-* 命名空间，
# 按 build_assets() 的拆分规则落进 detail.min.css（首页不加载这份样式）。

# 内页右下角浮钮（2026-12-05 审计统一）：EN / 中文 语言圆钮与首页 .lang-switch 同位同形（右下角），
# 回到顶部火箭叠在它正上方同一竖列；滚过一屏才出现（JS 加 .is-on），无 JS 时不显示。
# 放在 </header> 之后：顶栏有 backdrop-filter，固定定位的子元素会被它困住。
# ── 顶栏右组 .top-right（2026-12-05 站长）：首页 [TG][搜索][指南]、指南合集 [TG][搜索][回首页]、
#    6 个分类页与指南文章页 [TG][搜索][指南]（2026-12-05 Jun 起分类页与文章页也挂 TG），绝对定位在顶栏右侧，
#    各页右缘、尺寸、垂直中线完全一致（样式见 style.css「顶栏右组」）。 ──────────────
def top_tg_html() -> str:
    """页头「社区」圆钮：站里自己的对话气泡图标（2026-12-12 点单换掉 Telegram 纸飞机）。

    尺寸 / 位置 / 点击区不变（.top-tg 的 34px、手机上 30px），只换图形与链接：
    点进去是站内链接合集页 /i/（英文页 /en/i/）。
    读屏名用自己的 key（2026-12-12）：这枚已经不是「加 Telegram 群」而是「交流群与链接」，
    submit_tg_aria 仍归投稿弹窗那颗 .sd-tg 用，两者不能混。
    """
    href = "/en/i/" if CUR_LANG == "en" else "/i/"
    return (
        f'<a class="top-tg" href="{href}" '
        f'{al(*U["community_icon_aria"])} {tt(*U["community_icon_aria"])}>{community_icon_svg()}</a>'
    )


def top_home_html(lang: str) -> str:
    """指南合集页右组最后一枚：回首页。

    2026-12-13 站长终口径（「房子改成指南的那种按钮」「房子图标加首页」「和指南图标一样」）：
    从 34px 圆钮改成与「指南」胶囊**逐像素同款**的胶囊（同 .top-guides 类、同配色 /
    字号 / 内边距，图标居左 + 文字居右），只换内容：房子图标 + 「首页 / Home」。
    功能仍是回首页，位置不变。
    """
    href = "/en/" if lang == "en" else "/"
    label = "Home" if lang == "en" else "首页"
    return (
        f'<a class="top-guides" href="{href}" {al("回首页", "Back to home")} {tt("回首页", "Back to home")}>'
        '<svg class="top-guides-i" viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" '
        'stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M3.5 10.6 12 3.8l8.5 6.8"/><path d="M5.8 9v10.7h12.4V9"/><path d="M10 19.7v-5.4h4v5.4"/></svg>'
        f'<span class="top-guides-t">{e(label)}</span><span class="top-guides-s">{e(label)}</span></a>'
    )


def top_search_btn(btn_id: str, aria: str, text: str) -> str:
    """顶栏搜索圆钮：标记与首页 .search-btn 同一套（放大镜 + 文案 + ⌘K），在 .top-right 里只显示放大镜。"""
    return (
        f'<button class="search-btn top-search" id="{btn_id}" type="button" aria-haspopup="dialog" '
        f'aria-label="{e(aria)}"><span class="sb-q">{icon("search")}<span class="sb-text">{e(text)}</span></span>'
        f'<kbd>⌘K</kbd></button>'
    )


def cat_search_parts(lang: str) -> tuple[str, str]:
    """分类页搜索：只搜本页条目（2026-12-05 站长）。

    按钮与弹窗沿用首页的 .search-btn / .modal / .sheet / .input-wrap 与同一套文案（搜索优惠 / 占位提示 /
    该分类暂无符合条件的优惠）；结果直接克隆本页 .cat-list 里的卡片（同一条只出现一次），不另取索引。
    """
    btn = top_search_btn("open-search", ui("search_open_aria"), ui("search_open"))
    title = ui("search_field_aria")
    modal = f"""<div class="modal cs-modal" id="search-modal" role="dialog" aria-modal="true" aria-hidden="true" aria-label="{e(title)}">
  <div class="modal-bg" data-close></div>
  <div class="sheet cs-sheet">
    <div class="sheet-top"><h2>{e(title)}</h2><button class="sheet-close" type="button" data-close aria-label="{e(ui('close'))}">✕</button></div>
    <div class="input-wrap">{icon('search')}<input id="q" type="search" placeholder="{e(ui('search_ph'))}" aria-label="{e(title)}" autocomplete="off" spellcheck="false"></div>
    <ul class="cat-list cs-res" id="cs-res"></ul>
    <p class="cs-empty" id="cs-empty" hidden>{e(ui('mod_empty'))}</p>
  </div>
</div>
<script>
(function(){{
  var m=document.getElementById('search-modal'),q=document.getElementById('q'),res=document.getElementById('cs-res'),
      emp=document.getElementById('cs-empty'),last=null,seen={{}},items=[];
  [].forEach.call(document.querySelectorAll('main .cat-list > li'),function(li){{
    var a=li.querySelector('a'),h=a&&a.getAttribute('href');if(!h||seen[h])return;seen[h]=1;
    items.push({{li:li,t:li.textContent.toLowerCase()}});
  }});
  function draw(){{
    var ws=q.value.toLowerCase().trim().split(/\\s+/).filter(Boolean),n=0;res.innerHTML='';
    if(!ws.length){{emp.hidden=true;return;}}
    items.forEach(function(x){{if(ws.every(function(w){{return x.t.indexOf(w)>=0;}})){{res.appendChild(x.li.cloneNode(true));n++;}}}});
    emp.hidden=n>0;
  }}
  function open(){{last=document.activeElement;m.classList.add('on');m.setAttribute('aria-hidden','false');setTimeout(function(){{q.focus();}},30);}}
  function close(){{m.classList.remove('on');m.setAttribute('aria-hidden','true');if(last)last.focus();}}
  document.getElementById('open-search').addEventListener('click',open);
  m.addEventListener('click',function(ev){{if(ev.target.closest('[data-close]'))close();}});
  q.addEventListener('input',draw);
  document.addEventListener('keydown',function(ev){{
    if((ev.metaKey||ev.ctrlKey)&&ev.key.toLowerCase()==='k'){{ev.preventDefault();m.classList.contains('on')?close():open();}}
    else if(ev.key==='Escape'&&m.classList.contains('on'))close();
  }});
}})();
</script>"""
    return btn, modal


def guide_find_parts(lang: str) -> tuple[str, str]:
    """指南文章页的「页内查找」（2026-12-05 站长）：顶栏放大镜打开吸顶查找条，
    高亮正文全部匹配（<mark class="gf-hit">），显示 n/m，上一个 / 下一个（Enter = 下一个、Shift+Enter = 上一个），
    当前项滚到屏幕中间；落在收起的 <details>（本文目录等）里就自动展开；Esc / 关闭清掉高亮。"""
    is_en = lang == "en"
    ph = "Find in this guide" if is_en else "在本文中查找"
    prev_l, next_l, close_l = ("Previous", "Next", "Close") if is_en else ("上一个", "下一个", "关闭")
    btn = top_search_btn("gf-open", ph, ph)
    bar = f"""<div class="gf-bar" id="gf-bar" role="search" hidden>
  <div class="shell gf-in">
    <div class="input-wrap">{icon('search')}<input id="gf-q" type="search" placeholder="{e(ph)}" aria-label="{e(ph)}" autocomplete="off" spellcheck="false" enterkeyhint="next"></div>
    <span class="gf-n" id="gf-n" aria-live="polite">0/0</span>
    <button class="gf-b" type="button" id="gf-prev" aria-label="{e(prev_l)}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 15 6-6 6 6"/></svg></button>
    <button class="gf-b" type="button" id="gf-next" aria-label="{e(next_l)}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button>
    <button class="gf-b gf-x" type="button" id="gf-close" aria-label="{e(close_l)}">✕</button>
  </div>
</div>
<script>
(function(){{
  var bar=document.getElementById('gf-bar'),q=document.getElementById('gf-q'),out=document.getElementById('gf-n'),
      root=document.querySelector('main'),hits=[],cur=-1,tm=null;
  function clear(){{
    hits.forEach(function(m){{var p=m.parentNode;if(!p)return;p.replaceChild(document.createTextNode(m.textContent),m);p.normalize();}});
    hits=[];cur=-1;out.textContent='0/0';
  }}
  function run(){{
    clear();var w=q.value.trim().toLowerCase();if(!w)return;
    var tw=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{{acceptNode:function(n){{
      var p=n.parentNode;if(!p||/^(SCRIPT|STYLE|NOSCRIPT|TEXTAREA|INPUT)$/.test(p.nodeName))return 2;
      return n.nodeValue.toLowerCase().indexOf(w)<0?2:1;}}}}),ns=[],n;
    while((n=tw.nextNode()))ns.push(n);
    ns.forEach(function(node){{
      var t=node.nodeValue,lt=t.toLowerCase(),i=0,j,f=document.createDocumentFragment();
      while((j=lt.indexOf(w,i))>=0){{
        if(j>i)f.appendChild(document.createTextNode(t.slice(i,j)));
        var m=document.createElement('mark');m.className='gf-hit';m.textContent=t.slice(j,j+w.length);f.appendChild(m);hits.push(m);i=j+w.length;
      }}
      if(i<t.length)f.appendChild(document.createTextNode(t.slice(i)));
      node.parentNode.replaceChild(f,node);
    }});
    if(hits.length)go(0);else out.textContent='0/0';
  }}
  function go(k){{
    if(!hits.length)return;
    if(cur>=0&&hits[cur])hits[cur].classList.remove('is-cur');
    cur=(k+hits.length)%hits.length;var m=hits[cur];m.classList.add('is-cur');
    for(var d=m.parentNode;d&&d!==root;d=d.parentNode)if(d.nodeName==='DETAILS')d.open=true;
    out.textContent=(cur+1)+'/'+hits.length;
    m.scrollIntoView({{block:'center',behavior:'smooth'}});
  }}
  function open(){{bar.hidden=false;document.body.classList.add('gf-on');setTimeout(function(){{q.focus();q.select();}},30);}}
  function close(){{clear();q.value='';bar.hidden=true;document.body.classList.remove('gf-on');}}
  document.getElementById('gf-open').addEventListener('click',function(){{bar.hidden?open():close();}});
  document.getElementById('gf-close').addEventListener('click',close);
  document.getElementById('gf-prev').addEventListener('click',function(){{go(cur-1);}});
  document.getElementById('gf-next').addEventListener('click',function(){{go(cur+1);}});
  q.addEventListener('input',function(){{clearTimeout(tm);tm=setTimeout(run,180);}});
  q.addEventListener('keydown',function(ev){{
    if(ev.key==='Enter'){{ev.preventDefault();if(cur<0)run();else go(ev.shiftKey?cur-1:cur+1);}}
    else if(ev.key==='Escape'){{close();}}
  }});
  document.addEventListener('keydown',function(ev){{
    if((ev.metaKey||ev.ctrlKey)&&ev.key.toLowerCase()==='f'&&bar.hidden){{ev.preventDefault();open();}}
    else if(ev.key==='Escape'&&!bar.hidden)close();
  }});
}})();
</script>"""
    return btn, bar


def dp_float_html(switch_href: str, switch_lang: str, switch_aria: str) -> str:
    return (
        f'<a class="lang-switch dp-lang" id="lang-switch" href="{switch_href}" hreflang="{switch_lang}" '
        f'{al(switch_aria, switch_aria)}><span lang="{switch_lang}">{ui("dp_switch")}</span></a>'
        + totop_html()
    )


def totop_html() -> str:
    """右下角「回到顶部」火箭（叠在语言圆钮正上方）+ 显隐脚本；内页与首页共用。

    2026-12-06 站长：语言切换圆钮（.lang-switch）常显，不加动画、不做显隐特效，
    所以这里只剩火箭自己的逻辑 —— 滚过约一屏就出现，行为与改前完全一致
    （原来两者共用一个滚动控制器，现在解耦，火箭不看滚动方向、不随语言圆钮变）。
    """
    return (
        f'<a class="to-top" href="#top" {al("回到顶部", "Back to top")}>{icon("rocket")}</a>'
        "<script>!function(){var t=document.querySelectorAll('.to-top');"
        "var f=function(){var c=scrollY;"
        "t.forEach(function(x){x.classList.toggle('is-on',c>innerHeight*.8)})};"
        "addEventListener('scroll',f,{passive:true});f()}()</script>"
    )


GUIDE_ICONS = ("archive", "chevron", "info", "warn", "esim", "bank", "send", "ai", "rocket", "cloud", "software", "crypto", "search")


def _gd(pair: tuple[str, str], is_en: bool) -> str:
    return pair[1] if is_en else pair[0]


# 2026-12-05 批次 5（可读性）：指南文案里用「\n\n」标段落分界，只为把过长的英文段落按句拆开、
# 不改措辞。正文 p / 导语拆成多个 <p>；列表项、答案行、步骤、提示框里拆成块级 .gd-para。
# 摘要 / 搜索数据走 _gd_flat，分界折成空格。
_GD_PARA_RE = re.compile(r"\s*\n\n\s*")


def _gd_flat(pair: tuple[str, str], is_en: bool) -> str:
    return _GD_PARA_RE.sub(" ", _gd(pair, is_en))


def _gd_paras(text: str) -> list[str]:
    return [x for x in _GD_PARA_RE.split(text) if x]


# 正文段落里的 Markdown 链接（2026-12-11）：md_guides._plain_bold 保留下来，这里换成 <a>。
# 站内只收 /… 的普通路径（不留 //host、/\host 这类协议相对写法），站外只收 http(s) 并照站内惯例加 target/rel。
_GD_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^()\s]+)\)")
_GD_HREF_SITE = re.compile(r"^/(?!/)[A-Za-z0-9._~\-/]*$")
_GD_HREF_WEB = re.compile(r"^https?://[A-Za-z0-9.-]+(?:[/?#][^\s\"'<>]*)?$", re.I)


def _gd_strong(text: str) -> str:
    """段内 **粗体** → <b>、[文字](链接) → <a>（2026-12-08 粗体 / 2026-12-11 链接）。

    先转义再替换：e() 不动星号与方括号，替换进去的标签不会被再转义一次。
    链接只放行两种：站内 /… 普通路径与 http(s) 外链（后者与「来源与参考」一样 target=_blank +
    rel=noopener noreferrer）；别的写法（javascript:、//host、/\\host）只留文字、不出标签。
    """
    out: list[str] = []
    pos = 0
    for m in _GD_LINK_RE.finditer(text):
        out.append(_gd_bold(text[pos:m.start()]))
        label = _gd_bold(m.group(1))
        href = m.group(2)
        if _GD_HREF_SITE.match(href):
            out.append(f'<a href="{e(href)}">{label}</a>')
        elif _GD_HREF_WEB.match(href):
            out.append(f'<a href="{e(href)}" target="_blank" rel="noopener noreferrer">{label}</a>')
        else:
            out.append(label)
        pos = m.end()
    out.append(_gd_bold(text[pos:]))
    return "".join(out)


def _gd_bold(text: str) -> str:
    """_gd_strong 的粗体部分：先转义，再把 **…** 换回 <b>。"""
    return re.sub(r"\*\*(.+?)\*\*", lambda m: f"<b>{e(m.group(1))}</b>", e(text))


def _gd_ps(text: str, cls: str) -> str:
    """一段或多段 → 多个 <p class=cls>。"""
    return "".join(f'<p class="{cls}">{_gd_strong(x)}</p>' for x in _gd_paras(text))


def _gd_inline(text: str) -> str:
    """行内容器里的多段：第一段照常，其余包成块级 .gd-para。"""
    parts = _gd_paras(text)
    if not parts:
        return ""
    return e(parts[0]) + "".join(f'<span class="gd-para">{e(x)}</span>' for x in parts[1:])


# ── 指南合集 / 文章页共用部件（2026-12-05 用户：合集卡片换发布日期、专题文字筛选；
#    文章页目录可折叠、核验日期并成一行、顶栏同款「只搜指南」按钮） ──────────────────
_EN_MON = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")


def gd_published(slug: str) -> str:
    """指南首发日期（ISO）；没写 published 的老指南按合集排序同一口径记 2026-12-03。"""
    return str(GUIDES[slug].get("published") or "2026-12-03")


def gd_date_label(iso: str, is_en: bool) -> str:
    """中文页直接用 ISO（2026-12-05），英文页写成 Dec 5, 2026。"""
    if not is_en:
        return iso
    try:
        y, m, d = (int(x) for x in iso.split("-"))
        return f"{_EN_MON[m - 1]} {d}, {y}"
    except (ValueError, IndexError):
        return iso


def gd_published_at(slug: str) -> str:
    """指南发布日期里的具体时间（HH:MM:SS）；frontmatter 只写了日期就没有，返回空串。"""
    return str(GUIDES[slug].get("published_at") or "")


def gi_ordered(lang: str) -> list[str]:
    """合集页的指南顺序：首发日期倒序，同一天里按发布时间倒序。

    2026-12-08 站长（「修」）：同一天里原来是 GUIDE_SLUGS 索引小的在前，当天先写的（DeepSeek
    缓存）反而压过后面新写的，最新那篇被挤到第三。那时改成同一天按 GUIDE_SLUGS 索引倒序——
    md 新文章的读入顺序就是「后加的在后」，倒序即「后加的在前」。

    2026-12-09 站长（截图「新发的怎么靠后了」）：索引序其实是 slug 字母序，当天四篇按字母倒排，
    最新的 .cd 指南落到第四。现在同一天先比 frontmatter 里 date 带的时间（Pages CMS 打开时间后
    新文章自带，见 md_guides._published_at），有时间的新稿在前、按时间倒序；没带时间的老文章
    （以及还是手写指南的日期）排在后面，仍按索引倒序——原 30 篇与历史同日排序不变。
    """
    order = {s: n for n, s in enumerate(GUIDE_SLUGS)}
    md = set(md_guide_slugs(GUIDE_ORDER))  # 不在 GUIDE_ORDER 里的新文章：同日内排在原 30 篇前面
    return sorted(
        (s for s in GUIDE_SLUGS if guide_in(s, lang)),
        key=lambda s: (gd_published(s), gd_published_at(s), s in md, order[s]),
        reverse=True,
    )


def gi_card_html(slug: str, lang: str) -> str:
    """合集页的一条（卡片）：顶行「专题胶囊 + 灰色副标题 …… 发布日期（右端）」→ 粗体标题 → 导语摘要（CSS 限 2 行）。"""
    is_en = lang == "en"
    guide = GUIDES[slug]
    card = guide["card"]
    excerpt = _gd_flat(guide["lead"], is_en).strip() if guide.get("lead") else ""
    title = _gd(card["title"], is_en)
    iso = gd_published(slug)
    return (
        f'<li><a class="gd-ix-card" href="/{e(guide_path(slug, lang))}">'
        # 2026-12-05 用户（二改）：回到线上卡片样式，只把发布日期放到顶行最右端
        f'<span class="gd-ix-top">'
        # 2026-12-05 审计 N4：顶行只留「专题 + 日期」（副标题和专题重复，删掉）；L9：标题用 h2，读屏有大纲
        f'<span class="gd-ix-topic">{e(_gd(guide["topic"], is_en))}</span>'
        f'<time class="gd-ix-date" datetime="{e(iso)}">{e(gd_date_label(iso, is_en))}</time></span>'
        f'<h2 class="gd-ix-t">{e(title)}</h2>'
        + (f'<span class="gd-ix-x">{e(excerpt)}</span>' if excerpt else "")
        + f'<span class="gd-ix-more">{ui("gi_read")}{icon("chevron", "gd-ix-arr")}</span>'
        f'</a></li>'
    )


def gi_data_url(lang: str) -> str:
    """写 /data/guides.<lang>.json 并返回带内容哈希的地址（合集页专题筛选按需 fetch）。

    2026-12-05 站长：指南合集与文章页去掉顶栏「只搜指南」按钮与弹窗，这份数据只剩专题筛选在用。
    数据是全部指南（不是当前页那 GI_PER_PAGE = 8 条）的轻量 JSON：
    u 链接、t 标题、k 专题、g 所属分类（ai / crypto / bank / cloud / esim / software，筛选用）、
    d 发布日期（已按语言格式化）、i ISO 日期、x 导语、q 检索串。
    """
    is_en = lang == "en"
    rows = []
    for s_ in gi_ordered(lang):
        g = GUIDES[s_]
        iso = gd_published(s_)
        rows.append({
            "u": "/" + guide_path(s_, lang),
            "t": _gd(g["card"]["title"], is_en),
            "k": _gd(g["topic"], is_en),
            "g": str(g.get("cat") or "esim"),
            "i": iso,
            "d": gd_date_label(iso, is_en),
            "x": _gd_flat(g["lead"], is_en).strip() if g.get("lead") else "",
            "q": " ".join(
                x for x in (
                    _gd(g["card"]["title"], is_en), _gd(g["topic"], is_en),
                    _gd(g["card"]["kicker"], is_en), _gd(g["card"]["desc"], is_en),
                    _gd(g["h1"], is_en) if g.get("h1") else "",
                    _gd_flat(g["lead"], is_en) if g.get("lead") else "",
                ) if x
            ).lower(),
        })
    # 2026-12-05 审计 N1：不再每页内联（17KB，且随篇数增长），写成 /data/guides.<lang>.json，
    # 点开搜索或点专题筛选时才 fetch；地址带内容哈希。
    gi_bytes = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    gi_file = ROOT / "data" / f"guides.{lang}.json"
    if not gi_file.exists() or gi_file.read_bytes() != gi_bytes:
        gi_file.write_bytes(gi_bytes)
    gi_url = f"/data/guides.{lang}.json?v={hashlib.sha1(gi_bytes).hexdigest()[:8]}"
    return gi_url


def gi_search_parts(lang: str) -> tuple[str, str]:
    """指南合集页顶栏「只搜指南」圆钮 + 弹窗 / 脚本（2026-12-05 站长：只留合集页，文章页不放）。

    数据走 gi_data_url() 写出的 /data/guides.<lang>.json；脚本同时定义 window.__giLoad，专题筛选也用它。
    """
    is_en = lang == "en"
    gi_url = gi_data_url(lang)
    ph = "Search guides, platforms, topics…" if is_en else "搜索指南、平台、主题…"
    title = "Search guides" if is_en else "搜索指南"
    empty = "No guide matches. Try another word." if is_en else "没有匹配的指南，换个词试试。"
    close = "Close" if is_en else "关闭"
    btn = (
        f'<button class="search-btn gi-search-btn top-search" id="gi-open" type="button" aria-haspopup="dialog" aria-label="{e(title)}">'
        f'<span class="sb-q">{icon("search")}<span class="sb-text">{e(ph)}</span></span><kbd>⌘K</kbd></button>'
    )
    # 索引取不到时用现有样式（.gi-empty / .idx-fail）写明原因：不加新版式、不动列表显隐以外的结构
    e_empty = json.dumps(empty, ensure_ascii=False)
    e_fail = json.dumps(ui("gi_load_fail"), ensure_ascii=False)
    # 内联脚本里的 window.__giLoad：全部指南的轻量数据，第一次点搜索 / 专题筛选时才取（专题筛选脚本也走这里）。
    # 注释留在 Python 里，不进产物（2026-12-05 审计：英文页内联 JS 不留中文注释）。
    modal = f"""<div class="modal gi-modal" id="gi-modal" role="dialog" aria-modal="true" aria-hidden="true" aria-label="{e(title)}" data-src="{gi_url}">
  <div class="modal-bg" data-close></div>
  <div class="sheet">
    <div class="sheet-top"><h2>{e(title)}</h2><button class="sheet-close" type="button" data-close aria-label="{e(close)}">✕</button></div>
    <div class="input-wrap">{icon('search')}<input id="q" type="search" placeholder="{e(ph)}" aria-label="{e(title)}" autocomplete="off" spellcheck="false"></div>
    <ul class="gd-links gd-cards gi-res" id="gi-res"></ul>
    <p class="gi-empty" id="gi-empty" hidden>{e(empty)}</p>
  </div>
</div>
<script>
(function(){{
  var m=document.getElementById('gi-modal'),q=document.getElementById('q'),res=document.getElementById('gi-res'),
      emp=document.getElementById('gi-empty'),emsg={e_empty},fmsg={e_fail},
      data=null,req=null,failed=false,tries=0,last=null,WAIT=[1000,3000,9000];
  /* Offline / 404: retry after 1s, 3s, 9s; give up after 4 requests in total and stop
     retrying automatically. __giRetry() resets it (the "Retry" button calls it).
     Comment kept in English: this inline script also lands on the English pages. */
  window.__giLoad=function(){{
    if(data)return Promise.resolve(data);
    if(failed)return Promise.reject(new Error('gi-load-failed'));
    if(req)return req;
    tries=0;
    function attempt(){{
      return fetch(m.getAttribute('data-src')).then(function(r){{
        if(!r.ok)throw new Error('HTTP '+r.status);
        return r.json();
      }}).then(function(j){{data=j;return j;}}).catch(function(err){{
        tries++;
        if(tries<=WAIT.length)return new Promise(function(ok){{setTimeout(ok,WAIT[tries-1]);}}).then(attempt);
        failed=true;req=null;throw err;
      }});
    }}
    req=attempt();
    return req;
  }};
  window.__giRetry=function(){{ if(data)return true; failed=false;tries=0; window.__giLoad(); return true; }};
  function esc(t){{return t.replace(/[&<>"]/g,function(c){{return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c];}});}}
  function draw(){{
    if(!data){{window.__giLoad().then(draw,function(){{ if(data)return; emp.textContent=fmsg; emp.hidden=false; res.innerHTML=''; }});return;}}
    emp.textContent=emsg;
    var ws=q.value.toLowerCase().trim().split(/\\s+/).filter(Boolean),h='',n=0;
    data.forEach(function(g){{
      if(ws.every(function(w){{return g.q.indexOf(w)>-1;}})){{n++;
        h+='<li><a class="gd-link-card is-mini" href="'+esc(g.u)+'"><span class="gd-link-b"><span class="gd-link-k">'+esc(g.k)+'</span><span class="gd-link-t">'+esc(g.t)+'</span></span></a></li>';}}
    }});
    res.innerHTML=h;emp.hidden=n>0;
  }}
  function open(){{last=document.activeElement;m.classList.add('on');m.setAttribute('aria-hidden','false');draw();setTimeout(function(){{q.focus();}},30);}}
  function close(){{m.classList.remove('on');m.setAttribute('aria-hidden','true');if(last)last.focus();}}
  document.getElementById('gi-open').addEventListener('click',open);
  m.addEventListener('click',function(ev){{if(ev.target.closest('[data-close]'))close();}});
  q.addEventListener('input',draw);
  document.addEventListener('keydown',function(ev){{
    if((ev.metaKey||ev.ctrlKey)&&ev.key.toLowerCase()==='k'){{ev.preventDefault();m.classList.contains('on')?close():open();}}
    else if(ev.key==='Escape'&&m.classList.contains('on'))close();
  }});
}})();
</script>"""
    return btn, modal


GI_FILTER_CATS = ("ai", "bank", "cloud", "esim", "software")
GI_FILTER_LABEL = {
    "ai": ("AI 工具", "AI tools"), "bank": ("海外卡与汇款", "Banking"),
    "cloud": ("云服务", "Cloud"), "esim": ("eSIM", "eSIM"), "software": ("软件", "Software"),
}


def gi_filter_parts(lang: str) -> tuple[str, str]:
    """合集页标题下的纯文字专题筛选（「全部」+ 各专题），以及它的脚本。

    点专题：用 /data/guides.<lang>.json（window.__giLoad 按需取，全部指南，不止当前页）按同样的卡片结构渲染所有匹配项，
    隐藏原分页列表与翻页条；点「全部」恢复。button 元素，不改 hash、不滚动。
    无 JS 时由 <head> 里的 <noscript> 样式藏掉整行，页面就是普通分页列表。
    """
    is_en = lang == "en"
    # 2026-12-05 审计 N2：12 个细专题（9 个只有 1 篇）改成全站 6 个分类，没有文章的分类不显示
    present = {str(GUIDES[s_].get("cat") or "esim") for s_ in gi_ordered(lang)}
    cats = [c for c in GI_FILTER_CATS if c in present]
    all_l = "All" if is_en else "全部"
    aria = "Filter by category" if is_en else "按分类筛选"
    btns = [f'<button type="button" class="gi-f is-on" aria-pressed="true" data-k="">{all_l}</button>']
    btns += [
        f'<button type="button" class="gi-f" aria-pressed="false" data-k="{c}">{e(GI_FILTER_LABEL[c][1 if is_en else 0])}</button>'
        for c in cats
    ]
    # 2026-12-05 站长：手机端固定两行、前多后少（7 个 → 4 + 3），不留孤行；桌面一行（换行点只在 ≤768 生效）
    if len(btns) > 4:
        cut = (len(btns) + 1) // 2
        btns.insert(cut, '<span class="gi-f-br" aria-hidden="true"></span>')
    nav = f'<div class="gi-filter" id="gi-filter" role="group" aria-label="{aria}">{"".join(btns)}</div>'
    # 专题索引取不到时的一行轻提示 + 「重试」：沿用搜索弹窗里 .idx-fail / .idx-retry 同一套样式，
    # 默认 hidden（不占位）；失败时原列表照旧显示，不拿空白替换它。
    nav += (
        f'<p class="idx-fail" id="gi-filter-fail" hidden><span>{e(ui("gi_filter_fail"))}</span>'
        f'<button class="idx-retry" type="button" data-gi-retry>{e(ui("idx_retry"))}</button></p>'
    )
    js = f"""<script>
(function(){{
  var bar=document.getElementById('gi-filter'),list=document.getElementById('gi-list'),flt=document.getElementById('gi-flt'),
      pager=document.querySelector('.gd-pager'),hit=document.getElementById('gi-filter-fail'),
      more={json.dumps(ui('gi_read'), ensure_ascii=False)},arr={json.dumps(icon("chevron", "gd-ix-arr"), ensure_ascii=False)},
      cur='',want='';
  if(!bar||!list||!flt)return;
  function paint(k){{
    [].forEach.call(bar.querySelectorAll('.gi-f'),function(b){{var on=b.getAttribute('data-k')===k;b.classList.toggle('is-on',on);b.setAttribute('aria-pressed',on?'true':'false');}});
  }}
  function esc(t){{return String(t).replace(/[&<>"]/g,function(c){{return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c];}});}}
  function pick(k){{
    paint(k);
    want=k;
    if(hit)hit.hidden=true;
    if(!k){{flt.hidden=true;flt.innerHTML='';list.hidden=false;if(pager)pager.hidden=false;cur='';return;}}
    window.__giLoad().then(function(data){{
    if(bar.querySelector('.gi-f.is-on').getAttribute('data-k')!==k)return;
    var h='';
    data.forEach(function(g){{if(g.g!==k)return;
      h+='<li><a class="gd-ix-card" href="'+esc(g.u)+'">'+
         '<span class="gd-ix-top"><span class="gd-ix-topic">'+esc(g.k)+'</span>'+
         '<time class="gd-ix-date" datetime="'+esc(g.i)+'">'+esc(g.d)+'</time></span><h2 class="gd-ix-t">'+esc(g.t)+'</h2>'+
         (g.x?'<span class="gd-ix-x">'+esc(g.x)+'</span>':'')+'<span class="gd-ix-more">'+esc(more)+arr+'</span></a></li>';}});
    flt.innerHTML=h;
      /* 2026-12-09 双路评审 P0：筛选视图原来把模板里的广告格 cloneNode 两次插进列表，
         而 flt.innerHTML 每次点击都重建——等于每切一次分类就多一次广告请求，克隆出来的脚本
         又不会执行（永远是空盒子）。审核期不赌这个灰区：筛选视图不再放广告格，
         静态列表里的 2 个广告格（第 5 位与列表末尾）照旧由页面自己加载。 */
      flt.hidden=false;list.hidden=true;if(pager)pager.hidden=true;cur=k;if(hit)hit.hidden=true;
    }},function(){{
      /* Load failed: keep the page list and the current filter results, revert the chips
         to the last applied category, and show the hint line (with Retry) under the bar. */
      if(bar.querySelector('.gi-f.is-on').getAttribute('data-k')!==k)return;
      paint(cur);
      if(hit)hit.hidden=false;
    }});
  }}
  bar.addEventListener('click',function(ev){{var b=ev.target.closest('.gi-f');if(b)pick(b.getAttribute('data-k'));}});
  if(hit)hit.addEventListener('click',function(ev){{
    var b=ev.target.closest('[data-gi-retry]');
    if(!b||!window.__giRetry)return;
    window.__giRetry();
    pick(want);
  }});
}})();
</script>"""
    return nav, js


# 目录折叠脚本（内联在目录后，不单独发请求）：
# 首屏 HTML 就是全展开的完整目录 —— 没 JS 时所有小标都在、所有链接都能点；
# 脚本跑起来才把「带小标的大节」变成展开/收起按钮（role=button + aria-expanded），
# 小标默认收起。点「N 小标」那枚计数胶囊＝全部展开 / 全部收起（只在手机显示）。
GD_TOC_JS = (
    "<script>(function(){var d=document.getElementById('gd-toc');if(!d)return;"
    "if(window.matchMedia&&matchMedia('(min-width: 769px)').matches)d.open=true;"
    "var gs=d.querySelectorAll('.gd-toc-g');"
    "function sub(g){return g.getElementsByTagName('ol')[0];}"
    "function set(g,o){var s=sub(g),a=g.getElementsByTagName('a')[0];if(!s||!a)return;"
    "s.hidden=!o;a.setAttribute('aria-expanded',o?'true':'false');}"
    "function all(o){for(var i=0;i<gs.length;i++)set(gs[i],o);}"
    "d.className+=' is-js';"
    "for(var i=0;i<gs.length;i++){var a=gs[i].getElementsByTagName('a')[0],s=sub(gs[i]);set(gs[i],false);"
    "if(a){a.setAttribute('role','button');if(s&&s.id)a.setAttribute('aria-controls',s.id);}}"
    "d.addEventListener('click',function(ev){var t=ev.target;if(!t||!t.closest)return;"
    "if(t.closest('.gd-toc-sub'))return;"  # 子项仍是普通跳转链接
    "if(t.closest('.gd-toc-g')&&t.closest('.gd-toc-r')){ev.preventDefault();"
    "var g=t.closest('.gd-toc-g'),s=sub(g);set(g,!!(s&&s.hidden));return;}"
    "if(t.closest('.gd-toc-nm')&&d.open){var any=false;"
    "for(var j=0;j<gs.length;j++){var s2=sub(gs[j]);if(s2&&!s2.hidden)any=true;}"
    "all(!any);ev.preventDefault();}},false);"
    "var h=location.hash?location.hash.slice(1):'';"
    "if(h){var a2=null;try{a2=d.querySelector('a[href=\"#'+h+'\"]');}catch(e){}"
    "var p=a2&&a2.closest?a2.closest('.gd-toc-g'):null;"
    "if(p){d.open=true;set(p,true);}}"
    "})();</script>"
)


# ---------------------------------------------- 日期树目录（tool: game-toc，2026-12-11）
# 站长要求：常驻的「限时免费游戏」枢纽文要一个日期日历目录。2026-12-11 第二轮：只折叠到「年 → 月」两级，
# 日（「12 月 11 日」）是不可折叠的小标题，下面直接平铺当天的条目链接——读者不用点第三次。
# Markdown 正文不认识裸 <details>，所以正文只写一行 `tool: game-toc`，节点由 md_guides 按条目 start 日期算好；
# 样式用 .gtc- 前缀随页面内联（照 /links/ 友链页先例），全站 style.min.css / detail.min.css 一个字不动。
# 无 JS、无动画：折叠靠原生 <details>。CSS 里不能写中文（英文页的中文兜底扫描会把 <style> 内容当可见文字）。
GAMETOC_CSS = """<style>
.gtc{margin:6px 0 10px;font:var(--font);}
.gtc details{margin:0;border:0;}
.gtc ul{list-style:none;margin:2px 0 8px;padding:0 0 0 18px;}
.gtc li{margin:0;padding:5px 0;font-size:14px;line-height:1.55;color:var(--ink-2);}
.gtc a{color:var(--ink);text-decoration:none;border-bottom:1px solid var(--line-2);}
.gtc a:hover{color:var(--accent-strong);border-bottom-color:var(--tan-mid);}
.gtc>details>summary{font-size:15.5px;}
.gtc details details>summary{font-size:14.5px;font-weight:600;color:var(--ink-2);}
.gtc-dh{display:flex;align-items:center;gap:8px;margin:9px 0 1px;font-size:13.5px;font-weight:600;color:var(--ink-3);}
.gtc summary{display:flex;align-items:center;gap:8px;padding:8px 0;cursor:pointer;list-style:none;color:var(--ink);}
.gtc summary::-webkit-details-marker{display:none;}
.gtc summary::before{content:"";flex:0 0 auto;width:7px;height:7px;margin-right:2px;border-right:1.6px solid var(--ink-4);border-bottom:1.6px solid var(--ink-4);transform:rotate(-45deg);}
.gtc details[open]>summary::before{transform:rotate(45deg);}
.gtc-n{font:600 11px/1.6 var(--mono);color:var(--ink-4);background:var(--bg-deep);border-radius:999px;padding:1px 7px;}
.gtc-e{font-size:11px;color:var(--ink-4);background:var(--bg-deep);border-radius:999px;padding:1px 7px;margin-left:7px;white-space:nowrap;}
.gtc details details{margin-left:9px;padding-left:12px;border-left:1px solid var(--line-2);}
.gd-points.gtc-games{list-style:disc;margin:8px 0 4px;padding-left:22px;}
.gd-points.gtc-games>li.gtc-g{margin:0 0 12px;padding:0;border:0;font-size:14.5px;line-height:1.65;color:var(--ink-2);}
.gd-points.gtc-games>li.gtc-g:last-child{border:0;}
.gd-points.gtc-games>li.gtc-g::marker{color:var(--tan-mid);}
.gd-points.gtc-games>li.gtc-g b::after{content:none;}
.gd-points.gtc-games>li.gtc-g a{color:var(--ink);}
.gd-points.gtc-games>li.gtc-g a[href^="http"] b{font-weight:750;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px;}
.gd-points.gtc-games>li.gtc-g a:hover b{color:var(--accent-strong);}
.gd-points.gtc-games>li.gtc-g.is-ended{color:var(--ink-3);}
.gd-points.gtc-games>li.gtc-g.is-ended a[href^="http"] b{text-decoration:line-through;text-decoration-color:var(--ink-4);color:var(--ink-3);}
@media (max-width:768px){.gtc li{font-size:13.5px;} .gtc summary{padding:9px 0;} .gd-points.gtc-games>li.gtc-g{font-size:13.5px;}}
</style>"""

# 常见问题折叠（2026-12-11 枢纽页先做，2026-12-14 站长「推广到其他几篇」「好几篇文章我看太长了」）：
# 指南页「常见问题」的问答改成原生 <details>/<summary>：默认收起、零 JS 零动画、细线分行、右端向下箭头。
# 从 GAMETOC_CSS 里拆出来单独注入，因为折叠不再是枢纽页专属——凡是有折叠 FAQ 的指南页都要这一份；
# 选择器、属性、顺序与拆之前逐字相同（枢纽页视觉不变）。CSS 里不能写中文（英文页的中文兜底扫描会当可见文字）。
FAQ_ACC_CSS = """<style>
.gtc-faq{display:block;}
.gtc-faq details{border-top:1px solid var(--line-2);}
.gtc-faq details:last-child{border-bottom:1px solid var(--line-2);}
.gtc-faq summary{display:flex;align-items:center;justify-content:space-between;gap:14px;padding:13px 2px;cursor:pointer;list-style:none;font-size:15px;font-weight:600;line-height:1.5;color:var(--ink);}
.gtc-faq summary::-webkit-details-marker{display:none;}
.gtc-faq summary::after{content:"";flex:0 0 auto;width:7px;height:7px;margin:-4px 3px 0 0;border-right:1.6px solid var(--ink-4);border-bottom:1.6px solid var(--ink-4);transform:rotate(45deg);}
.gtc-faq details[open]>summary::after{margin-top:4px;transform:rotate(-135deg);}
.gtc-faq summary:hover{color:var(--accent-strong);}
.gtc-qa-b{padding:0 2px 14px;font-size:14px;line-height:1.75;color:var(--ink-2);}
@media (max-width:768px){.gtc-faq summary{font-size:14px;padding:12px 2px;} .gtc-qa-b{font-size:13.5px;}}
</style>"""


def game_toc_html(nodes: list, is_en: bool, lang: str) -> str:
    """日期日历：年（默认展开最新一年）→ 月 两级折叠，日是不可折叠的小标题 + 当天条目链接；过期条目带 Ended 小标。"""
    if not nodes:
        return ""

    def lab(node: dict) -> str:
        return e(node["label"][1 if is_en else 0])

    def chip(n: int) -> str:
        return f'<span class="gtc-n">{n}</span>' if n else ""

    def leaf(it: dict) -> str:
        did = str(it.get("id") or "")
        if did and _deal_paused(did, is_en):
            return ""
        title = e(it["title"][1 if is_en else 0])
        # 已结束的条目名加中划线（2026-12-11 第三轮）：与正文那一行同一口径。
        if it.get("ended"):
            title = f"<del>{title}</del>"
        anchor = str(it.get("anchor") or "")
        if anchor:
            href = f"#{e(anchor)}"          # 页内跳到正文那一行（正文行有 id="g-<id>"）
        elif did:
            href = f"/{e(deal_path(did, lang))}"  # 正文里没这行（只写在 frontmatter）才回详情页
        else:
            href = ""
        end = ('<span class="gtc-e">' + ("Ended" if is_en else "已结束") + "</span>") if it.get("ended") else ""
        name = f'<a href="{href}">{title}</a>' if href else title
        return f'<li>{name}{end}</li>'

    def day(node: dict) -> str:
        items = [leaf(it) for it in node["items"]]
        items = [x for x in items if x]
        if not items:
            return ""
        return (f'<p class="gtc-dh">{lab(node)}{chip(len(items))}</p>'
                f'<ul>{"".join(items)}</ul>')

    def month(node: dict) -> str:
        days = [day(d) for d in node["days"]]
        days = [x for x in days if x]
        if not days:
            return ""
        return (f'<details class="gtc-m"><summary>{lab(node)}{chip(node.get("n") or 0)}</summary>'
                f'{"".join(days)}</details>')

    years = []
    for i, node in enumerate(nodes):
        months = [month(m) for m in node["months"]]
        months = [x for x in months if x]
        if not months:
            continue
        years.append(f'<details class="gtc-y"{" open" if i == 0 else ""}>'
                     f'<summary>{lab(node)}{chip(node.get("n") or 0)}</summary>{"".join(months)}</details>')
    if not years:
        return ""
    aria = "Free games by date" if is_en else "按日期浏览的免费游戏"
    return f'<nav class="gtc" aria-label="{aria}">{"".join(years)}</nav>'


def gd_toc_html(aria: str, jump_items: list, is_en: bool) -> str:
    """「本文目录」：<details>，手机默认收起（summary 写节数），桌面由紧随其后的脚本展开。

    2026-12-05 审计：手机端目录只列正文各节；常见问题 / 提醒 / 站内相关 / 来源（jump_items 第 3 项
    为 "x"）带 .gd-toc-x，手机隐藏，节数也分手机 / 桌面两份。
    2026-12-08 站长（Wise 样板截图：「太长了不能折叠吗」）：大节下的小标默认折叠、点大节展开收起。
    分部件：<span class="gd-toc-r"> 里是大节链接 + 折叠箭头（箭头只有 JS 跑起来才显示，见 GD_TOC_JS）；
    <ol class="gd-toc-sub"> 是原来的小标清单，编号仍由 CSS 计数器出（2.1 / 2.2）。"""

    def one(it, sub: bool = False) -> str:
        href = f'<a href="#{e(it[0])}">{e(it[1])}</a>'
        kids = it[3] if len(it) > 3 else ()
        x = ' gd-toc-x' if (not sub and len(it) > 2 and it[2] == "x") else ""
        if not kids:
            return f'<li class="{x.strip()}">{href}</li>' if x else f"<li>{href}</li>"
        sid = f"gd-toc-sub-{e(it[0])}"
        lis = "".join(f'<li><a href="#{e(k[0])}">{e(k[1])}</a></li>' for k in kids)
        return (
            f'<li class="gd-toc-g{x}">'
            f'<span class="gd-toc-r">{href}<span class="gd-toc-tg" aria-hidden="true">'
            f'{icon("chevron", "gd-toc-tg-i")}</span></span>'
            f'<ol class="gd-toc-sub" id="{sid}">{lis}</ol></li>'
        )

    lis = "".join(one(it) for it in jump_items)

    def cnt(n: int) -> str:
        return (f"{n} section" + ("" if n == 1 else "s")) if is_en else f"{n} 节"

    def cnt_sub(n: int) -> str:
        return ("steps" if is_en else "小标") if n else ""

    n = len(jump_items)
    n_body = sum(1 for it in jump_items if not (len(it) > 2 and it[2] == "x")) or n
    n_subs = sum(len(it[3]) for it in jump_items if len(it) > 3)
    sub_bits = f"{n_subs} {cnt_sub(n_subs)}" if n_subs else ""
    n_html = (
        f'<span class="gd-toc-n gd-toc-nd">{e(cnt(n))}</span>'
        + (f'<span class="gd-toc-n gd-toc-nm">{e(cnt(n_body))}'
           + (f" · {e(sub_bits)}" if sub_bits else "") + "</span>" if n_body != n
           else (f'<span class="gd-toc-n">· {e(sub_bits)}</span>' if sub_bits else ""))
    )
    return (
        f'<details class="gd-toc{" has-x" if n_body != n else ""}" id="gd-toc"><summary class="gd-toc-k">'
        f'<span>{e(ui("gd_toc"))}</span>{n_html}</summary>'
        f'<nav aria-label="{e(aria)}"><ol>{lis}</ol></nav></details>'
        + GD_TOC_JS
    )


# 2026-12-07 Gemini 第一刀（E-E-A-T 署名）：指南页要有一个能对得上的人，而不是只有站点名。
# 站长拍板的写法，逐字照抄、不翻译、不加空格：中文「编辑:Rob·2026-12-07」、英文「Author:Rob·2026-12-07」；
# Article 结构化数据的 author 同步成这个人。名字只改这一处。
GUIDE_AUTHOR_NAME = "Rob"


def guide_byline(is_en: bool) -> str:
    """指南署名行：中文「编辑:Rob」、英文「Author:Rob」。

    2026-12-08 #14：署名后面的日期删掉——它与发布日期是同义重复，元信息行一行三个相同日期（站长发来的截图）。
    """
    label = "Author:" if is_en else "编辑:"
    return f"{label}{GUIDE_AUTHOR_NAME}"


def gd_meta_html(published: str, topic: str, verified: str, is_en: bool) -> str:
    """标题下一行小字（博客文章惯例，2026-12-05 用户）：「发布日期 · 专题 · 最后核验 日期 · 署名」。

    2026-12-08 #14（站长截图：一行三个相同日期）：
      · 核验日 == 发布日期时不显示「最后核验」那一段（不重复同一个日期）；不同才显示；
      · 署名后面不再跟日期（署名带日期 = 再抄一遍发布日期）。
    所以常青指南现在就是「2026-12-07 · 银行与汇款 · 编辑:Rob」。
    """
    dot = '<span class="gd-dot" aria-hidden="true">·</span>'
    checked = ""
    if (verified or "")[:10] and (verified or "")[:10] != (published or "")[:10]:
        checked = f'<span class="gd-meta-n">{ui("gd_updated", d=gd_date_label(verified, is_en))}</span>{dot}'
    return (
        f'<p class="gd-meta gd-meta-1">'
        f'<time class="gd-meta-d" datetime="{e(published)}">{e(gd_date_label(published, is_en))}</time>{dot}'
        f'<span class="gd-meta-k">{e(topic)}</span>{dot}'
        f'{checked}'
        f'<span class="gd-meta-a">{e(guide_byline(is_en))}</span></p>'
    )


_EN_HELD_WARNED: set[tuple[str, str]] = set()


def en_guide_skips(slug: str, deal_id: str, is_en: bool) -> bool:
    """指南引用了本次不渲染的条目：整条暂停（_HELD_IDS）中英都跳，英文侧暂停（_EN_HELD）只跳英文页。

    这一行跳过 / 渲染成不可点文字，stderr 只提示一次；真正不存在的 id 仍由 need / need_deal 停止构建。"""
    if not _deal_paused(deal_id, is_en):
        return False
    if (slug, deal_id) not in _EN_HELD_WARNED:
        _EN_HELD_WARNED.add((slug, deal_id))
        where = "本次整条暂停（中英都不出）" if deal_id in _HELD_IDS else "英文侧暂停中"
        print(
            f"  ! 指南 {slug} 引用的 {deal_id} {where}：{('英文' if is_en else '本页')}跳过该条 / 只留文字",
            file=sys.stderr,
        )
    return True


def _gd_spec_li(name_html: str, pairs: list[tuple[str, str]]) -> str:
    """对照数据的一个清单项：条目名领头，下面每列各起一行「小标签：值」。

    2026-12-07 站长拍板「指南去表格」：表格（.gd-table）在手机上把第 4、5 列
    display:none 掉，开户要求 / 来源 / 处理时长这些列等于没写；这里改用站上既有的
    gd-points 清单（b 标签自带「：」），每一列都带自己的标签，任何屏宽都不丢信息。
    name_html / value 传已经转义好的 HTML（可能含站内链接与来源外链）。
    """
    lines = [f'<b>{e(label)}</b>{value}' for label, value in pairs]
    body = f'<br>{"<br>".join(lines)}' if lines else ""
    return f'<li>{name_html}{body}</li>'


def _gd_block_html(block: dict, is_en: bool, lang: str, need_deal) -> str:
    """文章式指南的一个内容块：段落 / 结论表 / 步骤 / 客服对话 / 提醒 / 要点 / 站内链接。

    文案在 i18n.py 里全部成对书写（中文在前、英文在后），这里只按当前语言取一侧；
    客服截图里的原话始终用英文原文（那是用户真会看到的字），中文页再加一行译文。
    """
    t = block["t"]
    if t == "tool":
        # Markdown 里的 `tool: esim-qr` 一行：结构 / 样式 / 脚本都在构建层，
        # 参数来自该指南 frontmatter（批量上限、网格列数、三色、默认底注），缺省／非法值已回退。
        if block.get("tool") == "esim-qr":
            return esim_qr_html(lang, block.get("cfg") or {}, compact=False)
        if block.get("tool") == "game-toc":
            return game_toc_html(block.get("nodes") or [], is_en, lang)
        return ""
    if t == "chat":
        # 客服对话（2026-12-08 站长）：一轮一块，说话人 + 原文一行，译文独立一行，轮间留白。
        turns = []
        for m in block["msgs"]:
            who = _gd(m["who"], is_en)
            me = who.strip().lower() in ("我", "me", "i")
            tr = _gd(m.get("tr") or ("", ""), is_en).strip()
            turns.append(
                f'<div class="gd-dlg{" is-me" if me else ""}">'
                f'<p class="gd-dlg-t"><span class="gd-dlg-who">{e(who)}</span>'
                f'{_gd_strong(_gd(m["text"], is_en))}</p>'
                + (f'<p class="gd-dlg-tr">{_gd_strong(tr)}</p>' if tr else "")
                + "</div>"
            )
        cap = _gd(block.get("caption") or ("", ""), is_en).strip()
        cap_html = f'<div class="gd-dlg-cap">{e(cap)}</div>' if cap else ""
        return f'<div class="gd-dlg-box">{cap_html}{"".join(turns)}</div>'
    if t == "h3":
        # 节内小标题（2026-12-08 指南统一结构）：只出现在正文节里，锚点由渲染层给。
        bid = str(block.get("id") or "")
        return (f'<h3 class="gd-h3"{f" id=\"{e(bid)}\"" if bid else ""}>'
                f'{_gd_strong(_gd(block["text"], is_en))}</h3>')
    if t == "p":
        return _gd_ps(_gd(block["text"], is_en), "gd-p")
    if t == "answer":
        if block.get("acc"):
            # 常见问题折叠（2026-12-11 枢纽页先做，2026-12-14 推广到全部指南；站长「好几篇文章我看太长了」）：
            # 问答改成原生 <details>，默认收起、零 JS 零动画；细线分行 + 右端向下箭头，样式在 FAQ_ACC_CSS。
            rows = "".join(
                f'<details class="gtc-qa"><summary>{e(_gd(r["k"], is_en))}</summary>'
                f'<div class="gtc-qa-b">{_gd_inline(_gd(r["v"], is_en))}</div></details>'
                for r in block["rows"]
            )
            return f'<div class="gtc-faq">{rows}</div>'
        rows = "".join(
            f'<div class="gd-ans"><dt>{e(_gd(r["k"], is_en))}</dt>'
            f'<dd>{_gd_inline(_gd(r["v"], is_en))}</dd></div>'
            for r in block["rows"]
        )
        return f'<dl class="gd-answers">{rows}</dl>'
    if t == "steps":
        lis = []
        for i, it in enumerate(block["items"], start=1):
            say = ""
            if it.get("say"):
                say = f'<span class="gd-said">{e(_gd(it["say"], is_en))}</span>'
            lis.append(
                f'<li class="gd-step"><span class="gd-step-n" aria-hidden="true">{i}</span>'
                f'<span class="gd-step-t">{_gd_inline(_gd(it["text"], is_en))}{say}</span></li>'
            )
        return f'<ol class="gd-steps">{"".join(lis)}</ol>'
    if t == "quote":
        bubbles = []
        for m in block["msgs"]:
            who = " is-me" if m.get("who") == "me" else ""
            tr = ""
            if not is_en and m.get("zh"):
                tr = f'<span class="gd-bubble-tr">{e(m["zh"])}</span>'
            bubbles.append(
                f'<div class="gd-bubble{who}"><p>{e(m["en"])}</p>{tr}</div>'
            )
        return (
            f'<div class="gd-chat"><div class="gd-chat-cap">{e(_gd(block["caption"], is_en))}</div>'
            f'{"".join(bubbles)}</div>'
        )
    if t == "tip":
        cls = " is-warn" if block.get("icon") == "warn" else ""
        return (
            f'<div class="gd-tip{cls}">{icon(str(block.get("icon") or "info"), "gd-tip-i")}'
            f'<div class="gd-tip-b"><b>{e(_gd(block["title"], is_en))}</b>'
            f'<p>{_gd_inline(_gd(block["text"], is_en))}</p></div></div>'
        )
    if t == "list":
        def b_html(it: dict) -> str:
            lab = _gd_inline(_gd(it["b"], is_en).rstrip("：:").rstrip())
            # 粗体领头是条目链接（Markdown「- **[品牌](/d/<id>/)**：说明」，2026-12-07 指南去表格后
            # 对照清单靠它链到详情页）；本次暂停的条目只留文字。
            if it.get("id"):
                deal, _ = need_deal(str(it["id"]))
                if not _deal_paused(deal["id"], is_en):
                    lab = f'<a class="gd-brand" href="/{e(deal_path(deal["id"], lang))}">{lab}</a>'
            return lab

        def game_li(it: dict) -> str:
            # 限时免费游戏日历的一行（2026-12-11 第三轮锚点）：li 带 id 给目录跳；
            # 第四轮（站长「游戏名直链官方商店」）：整行按行内 Markdown 渲染——
            # 游戏名（粗体 + ↗）链官方商店、「→ 详情」链站内详情页；已结束的行加 is-ended 中划线。
            deal, _ = need_deal(str(it["game"]))
            aid = str(it.get("anchor") or "")
            idattr = f' id="{e(aid)}"' if aid else ""
            txt = _gd(it["text"], is_en)
            if _deal_paused(deal["id"], is_en):      # 暂停的条目只留文字，不出任何链接
                plain = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", txt)
                return f'<li class="gtc-g"{idattr}>{_gd_bold(plain)}</li>'
            ended = " is-ended" if it.get("ended") else ""
            return f'<li class="gtc-g{ended}"{idattr}>{_gd_strong(txt)}</li>'

        has_games = any(it.get("game") for it in block["items"])
        lis = "".join(
            # 游戏行（正文有 tool: game-toc 的指南才有这个标记）走上面那条；其余照旧：
            # 没有粗体领头的条（材料清单这类平铺项）不出空的 <b>：b::after 会给空括号
            # 补一个孤零零的「：」（2026-12-08 指南统一结构）。
            game_li(it) if it.get("game") else
            (f'<li><b>{b_html(it)}</b>{_gd_inline(_gd(it["text"], is_en))}</li>'
             if (_gd(it["b"], is_en).strip() or it.get("id"))
             else f'<li>{_gd_inline(_gd(it["text"], is_en))}</li>')
            for it in block["items"]
        )
        cls = "gd-points gtc-games" if has_games else "gd-points"
        return f'<ul class="{cls}">{lis}</ul>'
    if t == "sponsor":
        # 推广/邀请链接按钮（2026-12-03 TopCashback 攻略用）：外链一律 target=_blank +
        # rel="sponsored noopener noreferrer"，旁边固定一行「推广」小字披露——站规是
        # 推广链接必须可见标注，不能只靠 disclosure 页。按钮与字样都是 .gd-sponsor-*，
        # 暖橙实心 + 浅桃底，和指南页其余块同一套材质。
        note = _gd(block["note"], is_en)
        tag = "aff"
        # href 与 refs 同一道协议白名单：javascript: 之类不放行，按钮整块不出（2026-12-06 第三轮复检 1.6）
        sp_href = safe_url(block.get("href"))
        if not sp_href:
            return ""
        return (
            f'<div class="gd-sponsor">'
            f'<a class="gd-sponsor-btn" href="{e(sp_href)}" target="_blank" '
            f'rel="sponsored noopener noreferrer">{e(_gd(block["label"], is_en))}'
            f'{icon("chevron", "gd-sponsor-i")}</a>'
            f'<p class="gd-sponsor-note"><span class="gd-sponsor-tag">{e(tag)}</span>'
            f'{e(note)}</p></div>'
        )
    if t == "links":
        lis = []
        for it in block["items"]:
            if it["kind"] == "deal":
                deal, _ = need_deal(it["id"])
                if _deal_paused(deal["id"], is_en):  # 本次暂停的条目：整行不出（不链到不存在的详情页）
                    continue
                href = "/" + deal_path(deal["id"], lang)
            elif it["kind"] == "guide":
                # 指南之间互链（2026-12-03）：美区那篇与英区那篇要能互相跳。
                # 对方这个语言没有页面（只中文 / 只英文 / 文件不在）就不出这一张，免得链到 404（2026-12-07）
                if str(it["slug"]) not in GUIDES or not guide_in(str(it["slug"]), lang):
                    continue
                href = "/" + guide_path(str(it["slug"]), lang)
            else:
                href = "/" + cat_path(it["slug"], lang)
            # 2026-12-05 Jun「减少条条框框」：一行「标题链接 — 一句说明」，不要小标、箭头和分隔线；
            # kicker 字段保留在数据里不渲染。
            # 2026-12-05 用户（对齐详情页「相关推荐 / 相关指南」）：关联条目与指南做成白底无边框
            # 轻阴影卡片，整张可点：小标签 + 标题 + 箭头；一句说明保留在数据里不渲染。
            kick = _gd(it["kicker"], is_en) if it.get("kicker") else ""
            kick_html = f'<span class="gd-link-k">{e(kick)}</span>' if kick else ""
            # 2026-12-05 用户：关联挂件（本指南讲的条目）高亮，普通推荐（其他指南）做小，排在后面。
            mod = "is-key" if it["kind"] == "deal" else "is-mini"
            lis.append(
                f'<li><a class="gd-link-card {mod}" href="{e(href)}"><span class="gd-link-b">{kick_html}'
                f'<span class="gd-link-t">{e(_gd(it["title"], is_en))}</span></span>'
                f'{icon("chevron", "gd-link-i")}</a></li>'
            )
        if block["items"] and not lis:  # 全是英文侧暂停的条目：英文页整块不出
            return ""
        lis.sort(key=lambda x: "is-mini" in x)  # 关联挂件在前，稳定排序保留原顺序
        return f'<ul class="gd-links gd-cards">{"".join(lis)}</ul>'
    if t == "table":
        # 文章式指南里的对照表 → 「条目领头 + 小标签」清单（2026-12-07 站长：指南去表格）。
        # 原版是 .gd-table，手机上第 4、5 列被 display:none 藏掉；现在每列都带标签。
        # 第一列有 id 就链到站内详情页，最后一列是官方来源外链（新窗口、非推广）。
        # 行里的 id 仍会被 _guide_deal_ids / ItemList 收进去，结构化数据不变。
        head = block["head"]
        li_html = []
        for row in block["rows"]:
            name = e(_gd(row["name"], is_en))
            if row.get("id"):
                deal, _ = need_deal(row["id"])
                if not _deal_paused(deal["id"], is_en):  # 本次暂停：只留文字，不做站内链
                    name = f'<a class="gd-brand" href="/{e(deal_path(deal["id"], lang))}">{name}</a>'
            if "<a " not in name:
                # 没有站内详情页的行（或本次暂停的行）：名字同样是条目领头，用 strong 保持粗体
                name = f'<strong>{name}</strong>'
            sep = ", " if is_en else "、"
            # 来源外链过 safe_url（与 refs 同一函数）：不合规的协议降级成不可点的文字（第三轮复检 1.6）
            srcs = sep.join(
                f'<a href="{e(safe_url(s.get("href")))}" target="_blank" rel="noopener noreferrer">'
                f'{e(_gd(s["label"], is_en))}</a>'
                if safe_url(s.get("href")) else e(_gd(s["label"], is_en))
                for s in row.get("src", [])
            )
            pairs = [
                (_gd(head[1], is_en), e(_gd(row["value"], is_en))),
                (_gd(head[2], is_en), e(_gd(row["gate"], is_en))),
                (_gd(head[3], is_en), e(_gd(row["region"], is_en))),
            ]
            if head[4:]:
                pairs.append((_gd(head[4], is_en), srcs or "—"))
            li_html.append(_gd_spec_li(name, pairs))
        key = e(str(block["key"]))
        return (
            f'<p class="gd-table-note" id="gd-tbl-{key}">{e(_gd(block["caption"], is_en))}</p>'
            f'<ul class="gd-points" aria-describedby="gd-tbl-{key}">{"".join(li_html)}</ul>'
        )
    if t == "img":
        src = str(block.get("src") or "")
        if not (src.startswith("/") and not src.startswith("//")) and not safe_url(src):
            return ""  # 只放行站内路径与 http(s) 图片（2026-12-06 审计 L1）
        # 指南里的截图（2026-12-05 Maya 邀请指南，站长本人截图、敏感字段已遮盖）：
        # 图放 assets/guides/（guides/ 每次构建会整目录重建），懒加载、写死宽高防布局抖动。
        return (
            f'<figure class="gd-fig"><img src="{e(block["src"])}" width="{int(block["w"])}" '
            f'height="{int(block["h"])}" loading="lazy" decoding="async" alt="{e(_gd(block["alt"], is_en))}">'
            f'<figcaption>{e(_gd(block["caption"], is_en))}</figcaption></figure>'
        )
    if t == "refs":
        # 来源与参考（2026-12-04 Workspace 土区域名指南）：站外官方 / 社区页面，
        # 与站内链接卡同一套 .gd-link 版式；新窗口打开，非推广链接，不加 sponsored。
        # href 过 safe_url：javascript: 之类的协议降级成不可点的文字（2026-12-06 审计 L1）。
        def ref_li(it: dict) -> str:
            raw_href = it.get("href")
            if isinstance(raw_href, (tuple, list)):  # 手机写作入口：href 成对（中 / 英）
                raw_href = raw_href[1] if is_en else raw_href[0]
            href, title = safe_url(raw_href), e(_gd(it["title"], is_en))
            desc = _gd(it["desc"], is_en)
            # 邀请 / 推广链接（说明以「邀请链接」或 "Referral link" 开头）：rel 加 sponsored，
            # 说明前挂 aff 小标——全站推广链接必须可见标注（2026-12-08 指南并入 CMS 后补回）。
            aff = str(desc).lstrip().startswith(("邀请链接", "Referral link"))
            rel = "sponsored noopener noreferrer" if aff else "noopener noreferrer"
            head = (
                f'<a class="gd-link-t" href="{e(href)}" target="_blank" rel="{rel}">{title}</a>'
                if href else f'<span class="gd-link-t">{title}</span>'
            )
            tag = '<span class="gd-sponsor-tag">aff</span>' if aff else ""
            return f'<li>{head}<span class="gd-link-d">{tag}{e(desc)}</span></li>'

        lis = "".join(ref_li(it) for it in block["items"])
        return f'<ul class="gd-links gd-refs">{lis}</ul>'
    raise SystemExit(f"指南里出现未知内容块：{t}")


# 2026-12-05 文章式指南统一骨架：节 key → 角色；固定角色的标题在这里统一，顺序按 PROSE_GUIDE_ORDER。
PROSE_GUIDE_ROLES = {
    "answer": "answer",
    "faq": "faq",
    "caution": "caution",
    "unverified": "caution",
    "before": "caution",
    "sources": "sources",
    "related": "related",
    "next": "related",
}
# 2026-12-05 用户（指南对齐详情页规矩）：正文 → 常见问题 → 附录（提醒与待核实 → 来源与参考 → 站内相关；2026-12-08 起来源在前）。
# 来源只出现一处：页尾「来源：…」一句并进「来源与参考」节末尾。附录三节同正文一样用灰色小标题，
# 只多加一档上边距（.gd-appx），不加分隔线、不加框。
# 2026-12-08 用户：来源与参考在前、站内相关在后（同详情页：来源 → 相关推荐）。
PROSE_GUIDE_ORDER = ("answer", "body", "faq", "caution", "sources", "related")
# 2026-12-05 用户：灰色小标题只留给真正的附录（站内相关、来源与参考）；「提醒与待核实」属正文，用正文 h2。
PROSE_GUIDE_APPENDIX = ("related", "sources")
PROSE_GUIDE_H2 = {
    "faq": ("常见问题", "FAQ"),
    "caution": ("提醒与待核实", "Caveats and open questions"),
    "sources": ("来源与参考", "Sources"),
    "related": ("站内相关", "Related on this site"),
}


# ---------------------------------------------------------------- eSIM 激活码 → 二维码工具（2026-12-08）
# 这篇指南的主体是一个前端工具：输入 SM-DP+ 地址 + 激活码（或整段 LPA），在浏览器里生成
# 站内风格二维码，可加底注文字、存 PNG；批量模式能从一大段杂乱文字里识别出几十条并 3 列出码。
# Markdown 里只写一行 `tool: esim-qr`（CMS 友好），结构 / 样式 / 脚本都在这里与 assets/ 下：
#   assets/js/qrcode.js     二维码矩阵（本地打包，不用 CDN）
#   assets/js/esim-qr.js    解析 / 绘制 / 下载 / 历史（构建时压成 esim-qr.min.js）
#   assets/css/esim-qr.css  工具块样式（构建时压成 esim-qr.min.css，只挂在两处页面）
# 参数（批量上限、网格列数、三色、默认底注）来自指南 frontmatter，见 md_guides._tool_cfg。
# 2026-12-08 起不再写死文章 slug：正文里有 `tool: esim-qr` 的已发布文章就是工具页（多篇取 GUIDES 里第一篇）；
# 该语言没有这样的文章时，eSIM 详情页不嵌工具块、也不出链接（文章下线 / 只发一种语言不再造成死链）。
def esimqr_guide(lang: str) -> str | None:
    for slug, g in GUIDES.items():
        if not guide_in(slug, lang):
            continue
        if any(b.get("t") == "tool" and b.get("tool") == "esim-qr"
               for sec in g.get("sections") or [] for b in sec.get("blocks") or []):
            return slug
    return None

_ESIMQR_UI = {
    "zh": {
        "tab_single": "单条生成",
        "tab_batch": "批量生成",
        "addr": "SM-DP+ 地址",
        "addr_ph": "SM-DP+ 地址",
        "code": "激活码 Activation Code",
        "code_ph": "激活码",
        "lpa": "完整 LPA 字符串（可选）",
        "lpa_ph": "粘贴或输入 LPA:1$地址$激活码",
        "caption": "卡片底部文字（可选）",
        "caption_ph": "有就填，没有留空（最多 40 字）",
        "legend_esim": "激活码（LPA）",
        "legend_plain": "文字或链接",
        "legend_caption": "卡片底部文字（可选）",
        "legend_bulk": "批量内容",
        "go": "生成二维码",
        "clear": "清空",
        "dl": "保存图片",
        "copy": "复制 LPA 串",
        "share": "分享",
        "bulk": "把商家发来的文字整段贴进来",
        "bulk_plain": "粘贴或输入文字/链接，一行一条",
        "list_tip_plain": "清单可以直接改：内容和底注文字都能动；删掉不要的行再生成。",
        "no_rows_plain": "清单是空的，先贴入内容或手动填一行。",
        "bulk_ph": "把商家发来的文字整段粘贴到这里",
        "parse": "识别激活码",
        "gen": "生成二维码",
        "zip": "全部下载 ZIP",
        "list_tip": "识别出来的清单可以直接改：地址、激活码、文字都能动；删掉不要的行再生成。",
        "hist": "上次生成的码（只存在这台设备上）",
        "hist_empty": "还没有记录。生成过的码会留在本机，下次打开可以直接重新保存。",
        "keep": "觉得好用？把本页加入收藏（电脑 Ctrl+D，手机「分享 → 添加到主屏幕」），下次直接打开就能用。",
        "canvas_alt": "eSIM 激活码生成的二维码",
        "sec_h": "没有二维码，只有激活码：现场生成一个",
        "sec_lead": "商家只发了一段 LPA 字符（LPA:1$地址$激活码）时，把它粘进下面的框就有二维码，不用再找电脑。",
        "sec_link": "看完整说明：批量转换 30 条、常见问题",
        "msg_hint": "激活码只在你的浏览器里处理，不上传、不需注册：本站是纯静态站，没有后端服务器。",
        "mode_esim": "eSIM 模式",
        "mode_plain": "普通模式",
        "mode_aria": "选择模式",
        "plain_text": "任意文字或链接（网址、文本、Wi-Fi 信息都行）",
        "plain_ph": "粘贴或输入文字/链接",
        "plain_bulk": "每行一条，空行自动跳过",
        "priv": "本地处理：二维码由页面里的 JavaScript 现场画出来，输入的内容不会发到任何服务器。",
        "priv_more": "代码开源在 GitHub，可以自己核对；也能按 F12 打开网络面板看：生成过程中一条对外请求都没有。",
        "slogan": "扫码更轻松，出行更方便！",
        "default_badge": "默认",
        "step1": "输入激活码",
        "v2_idle": "还没识别到激活码",
        "v2_ph": "粘贴您的 eSIM LPA 激活码，支持自动识别（可包含空格、换行等干扰字符）",
        "v2_plain_ph": "粘贴或输入要变成二维码的文字 / 链接（一行一条）",
        "v2_hint": "自动识别 LPA 格式，一次贴多条也可以",
        "adv": "手动填 SM-DP+ 地址和激活码",
        "title_f": "套餐名（印在二维码下方）",
        "title_ph": "eSIM 1GB",
        "sub_f": "有效期或备注（可留空）",
        "sub_ph": "有效期以领取页为准",
        "num": "多张时在套餐名后加编号",
        "pline": "每行生成一张（最多 30 张）",
        "pcap_f": "图下文字（可留空）",
        "pcap_ph": "扫码打开",
        "themes": "配色",
        "step_plain": "输入内容",
        "paste": "粘贴",
        "v2_side_tip": "装 eSIM 用另一台设备扫；同一台手机可以长按图片识别。",
        "v2_multi_ph": "多张二维码在下方逐张显示",
        "expiry_f": "到期时间（可选）",
        "v2_go": "立即生成二维码",
        "c_title": "套餐名（可选）",
        "c_sub": "有效期或备注（可选）",
        "c_title_ph": "套餐名（可选），例如 eSIM 1GB",
        "c_sub_ph": "有效期或备注（可选）",
        "feat_bolt": "一键生成",
        "feat_shield": "本地处理",
        "feat_rocket": "快速高效",
        "feat_smile": "简单易用",
        "v2_ph_embed": "粘贴 LPA:1$地址$激活码，整段粘进来也行（自动识别）",
        "v2_pair": "地址和激活码要一起填",
    },
    "en": {
        "tab_single": "Single code",
        "tab_batch": "Batch",
        "addr": "SM-DP+ address",
        "addr_ph": "SM-DP+ address",
        "code": "Activation code",
        "code_ph": "Activation code",
        "lpa": "Full LPA string (optional)",
        "lpa_ph": "Paste or type LPA:1$address$code",
        "caption": "Caption under the card (optional)",
        "caption_ph": "Optional: leave blank to hide it (40 characters max)",
        "legend_esim": "ACTIVATION CODE (LPA)",
        "legend_plain": "TEXT OR LINK",
        "legend_caption": "CAPTION (OPTIONAL)",
        "legend_bulk": "BATCH",
        "go": "Make the QR code",
        "clear": "Clear",
        "dl": "Save image",
        "copy": "Copy LPA",
        "share": "Share",
        "bulk": "Paste the whole message from your seller",
        "bulk_plain": "Paste or type the text or link, one per line",
        "list_tip_plain": "Edit anything here: the text and caption. Delete the rows you do not need, then generate.",
        "no_rows_plain": "The list is empty: paste the lines or add one by hand.",
        "bulk_ph": "Paste the whole message from your seller here",
        "parse": "Find the codes",
        "gen": "Make the QR codes",
        "zip": "Download all as ZIP",
        "list_tip": "Edit anything in the list: address, code or caption. Delete the rows you do not need, then generate.",
        "hist": "Recently generated (this device only)",
        "hist_empty": "Nothing yet. Codes you generate stay on this device so you can save them again later.",
        "keep": "Useful? Bookmark this page (Ctrl+D, or Share then Add to Home Screen), so it is one tap away next time.",
        "canvas_alt": "QR code generated from an eSIM activation code",
        "sec_h": "No QR code, just an activation code? Make one here",
        "sec_lead": "When the seller only sent the LPA text (LPA:1$address$code), paste it below and you get a scannable code without a computer.",
        "sec_link": "Full guide: convert 30 codes in one go, plus FAQ",
        "msg_hint": "The code is processed in your browser only: this site is plain static, with no backend server.",
        "mode_esim": "eSIM mode",
        "mode_plain": "Plain QR",
        "mode_aria": "Choose mode",
        "plain_text": "Any text or link (URL, note, Wi-Fi details)",
        "plain_ph": "Paste or type the text or link",
        "plain_bulk": "One per line, blank lines are skipped",
        "priv": "Processed locally: the QR code is drawn by JavaScript on this page; nothing you type is sent to a server.",
        "priv_more": "The code is open source on GitHub if you want to check, and the F12 network panel shows zero outbound requests while it draws.",
        "slogan": "Scan it easy. Travel light.",
        "default_badge": "Default",
        "step1": "Paste your activation code",
        "v2_idle": "Nothing detected yet",
        "v2_ph": "Paste your eSIM LPA code — spaces, line breaks and extra text are fine, the code is found automatically",
        "v2_plain_ph": "Paste or type the text or link to turn into a QR code (one per line)",
        "v2_hint": "LPA codes are found automatically; paste several at once if you have them",
        "adv": "Or type the SM-DP+ address and activation code",
        "title_f": "Title on the card",
        "title_ph": "eSIM 1GB",
        "sub_f": "Valid until or a note (optional)",
        "sub_ph": "Check validity at claim",
        "num": "Add #1, #2… to the title when there are several",
        "pline": "One card per line (30 max)",
        "pcap_f": "Caption under the card (optional)",
        "pcap_ph": "Scan to open",
        "themes": "Colours",
        "step_plain": "Paste your content",
        "paste": "Paste",
        "v2_side_tip": "Scan it from another device; on the same phone, touch and hold the image.",
        "v2_multi_ph": "Multiple QR codes are listed below",
        "expiry_f": "Valid until (optional)",
        "v2_go": "Make the QR code",
        "c_title": "Plan name (optional)",
        "c_sub": "Valid until or a note (optional)",
        "c_title_ph": "Plan name (optional), e.g. eSIM 1GB",
        "c_sub_ph": "Valid until or a note (optional)",
        "feat_bolt": "One tap",
        "feat_shield": "On-device",
        "feat_rocket": "Instant",
        "feat_smile": "Simple",
        "v2_ph_embed": "Paste LPA:1$address$code — the whole message works too",
        "v2_pair": "Fill in both the address and the activation code",
    },
}

# 只有用到工具的页面才挂这份样式和脚本（其余页面逐字节不变）；库全部本地，不用 CDN。
ESIMQR_CSS = '<link rel="stylesheet" href="/assets/css/esim-qr.min.css?v={ver}">'
ESIMQR_JS = (
    '<script src="/assets/js/qrcode.min.js?v={ver_q}" defer></script>\n'
    '<script src="/assets/js/esim-qr.min.js?v={ver_e}" defer></script>'
)


def esimqr_head() -> str:
    """工具页 / eSIM 详情页 <head> 里的样式行（其它页面不输出，保持逐字节一致）。"""
    return ESIMQR_CSS.format(ver=asset_ver("assets/css/esim-qr.min.css"))


# 指南目录折叠样式：只给指南页的 <head> 加一行（其它页面不输出，保持逐字节一致）。
GD_TOC_CSS_LINK = '<link rel="stylesheet" href="/assets/css/gd-toc.min.css?v={ver}">'


def gd_toc_head() -> str:
    """指南页 <head> 里的目录折叠样式行（2026-12-08 小标折叠）。"""
    return GD_TOC_CSS_LINK.format(ver=asset_ver("assets/css/gd-toc.min.css"))


def esimqr_scripts() -> str:
    """工具页 / eSIM 详情页 </body> 前的脚本（defer，不阻塞首屏）。"""
    return ESIMQR_JS.format(
        ver_q=asset_ver("assets/js/qrcode.min.js"),
        ver_e=asset_ver("assets/js/esim-qr.min.js"),
    )


def _esimqr_field(name: str, label: str, ph: str, wide: bool = False) -> str:
    return (
        f'<label class="esimqr-field{" is-wide" if wide else ""}"><span>{e(label)}</span>'
        f'<input class="esimqr-input" type="text" data-f="{name}" placeholder="{e(ph)}" '
        'autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false"></label>'
    )


def esim_qr_html(lang: str, cfg: dict | None = None, compact: bool = False) -> str:
    """工具本体：指南页里的完整版与 eSIM 详情页嵌的紧凑版都走 v2（2026-12-09 站长新设计）。

    紧凑版（compact=True）与完整版同一套皮肤（模式胶囊 / 编号步骤 / 奶油底橙主题 /
    同款按钮与结果卡），只去掉页头品牌条、四特性、实时预览与历史记录，
    单条生成后直接在下面出结果卡（详情页没有预览区，绝不能把唯一的码藏起来）。
    """
    if compact:
        return esim_qr_html_v2_embed(lang, cfg)
    return esim_qr_html_v2(lang, cfg)


def _eq2_ico(name: str, cls: str = "eq2-ico") -> str:
    """新工具的线性小图标（24×24，stroke 跟 currentColor）。"""
    p = {
        "signal": '<path d="M5 20.5h3v-5.5H5v5.5zM10.5 20.5h3V11h-3v9.5zM16 20.5h3V6h-3v14.5z"/>',
        "grid": '<path d="M4 4h6.2v6.2H4zM13.8 4H20v6.2h-6.2zM4 13.8h6.2V20H4zM13.8 13.8H20V20h-6.2z"/>',
        "trash": '<path d="M4 7h16M9.5 7V4.8h5V7M6.2 7l.9 13h9.8l.9-13M10 10.6v6.4M14 10.6v6.4"/>',
        "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.4v.6"/>',
        "spark": '<path d="M11 3.5l1.7 4.4 4.4 1.7-4.4 1.7L11 15.7 9.3 11.3 4.9 9.6l4.4-1.7L11 3.5z"/>'
                 '<path d="M17.6 14.4l.9 2.3 2.3.9-2.3.9-.9 2.3-.9-2.3-2.3-.9 2.3-.9.9-2.3z"/>',
        "bolt": '<path d="M13.4 2.5L5 13.6h5.4L10.6 21.5 19 10.4h-5.4l-.2-7.9z"/>',
        "shield": '<path d="M12 3l7.2 2.8v6c0 4.1-3 7.3-7.2 9.2-4.2-1.9-7.2-5.1-7.2-9.2v-6L12 3z"/>'
                  '<path d="M8.8 12.1l2.2 2.2 4.3-4.5"/>',
        "rocket": '<path d="M13.8 3.4c2.6 1.4 4.3 4.2 4.3 7.6 0 1.3-.2 2.5-.7 3.5l-2.5 2.5H9.1L6.6 14.5c-.5-1-.7-2.2-.7-3.5 0-3.4 1.7-6.2 4.3-7.6"/>'
                  '<path d="M12 3.4c1 1 1.6 2.4 1.6 4.2 0 1.4-.6 2.7-1.6 3.9-1-1.2-1.6-2.5-1.6-3.9 0-1.8.6-3.2 1.6-4.2z"/>'
                  '<path d="M9.3 14.6L6 18.9M14.7 14.6l3.3 4.3"/>',
        "smile": '<circle cx="12" cy="12" r="9"/><path d="M8.6 10.3v.4M15.4 10.3v.4"/>'
                 '<path d="M8.4 14.3c.9 1.4 2.2 2.1 3.6 2.1s2.7-.7 3.6-2.1"/>',
    }[name]
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{p}</svg>'


def esim_qr_html_v2(lang: str, cfg: dict | None = None) -> str:
    """指南页里的完整工具（2026-12-09 站长新设计）。

    结构 / 交互照站长给的 HTML 原型：模式 tags、边打边识别、粘贴/清空、套餐名 + 有效期、
    「多张时在套餐名后加编号」、生成后按张列卡片（可改套餐名、复制地址/激活码/整串、单独下载），
    多张整体打包 ZIP；普通模式三套配色 + 「每行生成一张」。视觉照设计稿：奶油品牌条 + 模式胶囊 +
    白面板（左输入、右实时预览）+ 底部四特性。上限仍由 data-max 管，页面上不给用户选数量。
    """
    is_en = lang == "en"
    ui = _ESIMQR_UI["en" if is_en else "zh"]
    c = dict(TOOL_CFG_DEFAULT)
    c.update(cfg or {})
    mx = int(c["batch_limit"])
    logo_v = asset_ver("assets/img/esimqr/logo.webp")
    plane_v = asset_ver("assets/img/esimqr/plane.webp")
    tpl_v = asset_ver("assets/img/esimqr/card-template.webp")

    def F(name: str, label: str, ph: str, kind: str = "text", extra: str = "") -> str:
        return (
            f'<label class="eq2-f"><span>{e(label)}</span>'
            f'<input class="eq2-in" type="{kind}" data-f="{name}" placeholder="{e(ph)}" {extra}'
            ' autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false"></label>'
        )

    def box(field_name: str, ph: str, rows: int = 4) -> str:
        return (
            '<div class="eq2-box">'
            f'<textarea data-f="{field_name}" rows="{rows}" placeholder="{e(ph)}" spellcheck="false" '
            'autocomplete="off" autocapitalize="off" autocorrect="off"></textarea>'
            f'<button type="button" class="eq2-trash" data-act="clear" aria-label="{e(ui["clear"])}">'
            f'{_eq2_ico("trash", "eq2-trash-i")}</button>'
            '</div>'
        )

    pane_esim = (
        '<div class="eq2-pane" data-pane="esim">'
        f'<div class="eq2-step"><span class="eq2-n">1</span><h3 class="eq2-step-t">{e(ui["step1"])}</h3></div>'
        + box("in", ui["v2_ph"])
        + '<div class="eq2-row">'
        f'<p class="eq2-hint" data-hint="esim" role="status" aria-live="polite">{e(ui["v2_idle"])}</p>'
        '<span class="eq2-tools">'
        f'<button type="button" class="eq2-mini-btn" data-act="paste">{e(ui["paste"])}</button>'
        f'<button type="button" class="eq2-mini-btn" data-act="clear2">{e(ui["clear"])}</button>'
        '</span></div>'
        + '<div class="eq2-meta">'
        + F("title", ui["title_f"], ui["title_ph"], "text", 'maxlength="60"')
        + F("sub", ui["sub_f"], ui["sub_ph"], "text", 'maxlength="40"')
        + '</div>'
        f'<label class="eq2-chk"><input type="checkbox" data-f="num" checked><span>{e(ui["num"])}</span></label>'
        '<button type="button" class="eq2-go" data-act="go" disabled>'
        f'{_eq2_ico("spark", "eq2-go-i")}<span>{e(ui["v2_go"])}</span></button>'
        '</div>'
    )
    pane_plain = (
        '<div class="eq2-pane" data-pane="plain" hidden>'
        f'<div class="eq2-step"><span class="eq2-n">1</span><h3 class="eq2-step-t">{e(ui["step_plain"])}</h3></div>'
        + box("pin", ui["v2_plain_ph"])
        + '<div class="eq2-row">'
        f'<p class="eq2-hint" data-hint="plain" role="status" aria-live="polite"></p>'
        '<span class="eq2-tools">'
        f'<button type="button" class="eq2-mini-btn" data-act="clear2">{e(ui["clear"])}</button>'
        '</span></div>'
        + '<div class="eq2-meta">'
        + F("pcap", ui["pcap_f"], ui["pcap_ph"], "text", 'maxlength="40"')
        + '<div class="eq2-f is-swatches"><span>' + e(ui["themes"]) + '</span>'
        + '<div class="eq2-themes" data-themes></div></div>'
        + '</div>'
        f'<label class="eq2-chk"><input type="checkbox" data-f="pline"><span>{e(ui["pline"])}</span></label>'
        '<button type="button" class="eq2-go" data-act="go" disabled>'
        f'{_eq2_ico("spark", "eq2-go-i")}<span>{e(ui["v2_go"])}</span></button>'
        '</div>'
    )
    feats = "".join(
        f'<li>{_eq2_ico(k)}{e(ui["feat_" + k])}</li>'
        for k in ("bolt", "shield", "rocket", "smile")
    )
    return (
        f'<div class="esimqr esimqr-v2" data-esimqr data-v2 data-mode="full" data-lang="{lang}" '
        f'data-max="{mx}" data-tpl="/assets/img/esimqr/card-template.webp?v={tpl_v}" '
        f'data-logo="/assets/img/esimqr/logo.webp?v={logo_v}" '
        f'data-dark="{e(c["qr_dark"])}" data-accent="{e(c["qr_accent"])}" data-bg="{e(c["qr_bg"])}" '
        f'data-default="{e(c["default_text"])}">'
        '<div class="eq2-band">'
        '<div class="eq2-head">'
        f'<span class="eq2-logo"><img src="/assets/img/esimqr/logo.webp?v={logo_v}" width="620" height="159" '
        f'alt="CLMOW.com" decoding="async" fetchpriority="low"></span>'
        f'<p class="eq2-slogan"><span>{e(ui["slogan"])}</span></p>'
        '<svg class="eq2-trail" viewBox="0 0 70 26" aria-hidden="true" focusable="false">'
        '<path d="M2 22C18 8 40 4 64 11" fill="none" stroke="#EFA24B" stroke-width="2.4" '
        'stroke-linecap="round" stroke-dasharray="5 6"/></svg>'
        f'<img class="eq2-plane" src="/assets/img/esimqr/plane.webp?v={plane_v}" width="86" height="80" alt="" '
        'decoding="async">'
        '</div>'
        f'<div class="eq2-modes" role="tablist" aria-label="{e(ui["mode_aria"])}">'
        '<button type="button" role="tab" class="eq2-mode is-on" data-pane-btn="esim" aria-selected="true">'
        f'{_eq2_ico("signal", "eq2-mico")}<span>{e(ui["mode_esim"])}</span>'
        f'<em class="eq2-def">{e(ui["default_badge"])}</em></button>'
        '<button type="button" role="tab" class="eq2-mode" data-pane-btn="plain" aria-selected="false">'
        f'{_eq2_ico("grid", "eq2-mico")}<span>{e(ui["mode_plain"])}</span></button>'
        '</div>'
        '<div class="eq2-panel">'
        + pane_esim + pane_plain
        + '<div class="eq2-side">'
        '<div class="eq2-frame"><canvas data-canvas width="600" height="600" role="img" '
        f'aria-label="{e(ui["canvas_alt"])}"></canvas>'
        f'<p class="eq2-frame-ph" data-frame-ph hidden>{e(ui["v2_multi_ph"])}</p></div>'
        '<div class="eq2-acts">'
        f'<button type="button" class="eq2-act" data-act="dl">{e(ui["dl"])}</button>'
        f'<button type="button" class="eq2-act" data-act="copy">{e(ui["copy"])}</button>'
        f'<button type="button" class="eq2-act" data-act="share">{e(ui["share"])}</button>'
        '</div>'
        f'<p class="eq2-side-tip">{e(ui["v2_side_tip"])}</p>'
        '</div>'
        '</div>'
        f'<ul class="eq2-feats">{feats}</ul>'
        '</div>'
        '<div class="eq2-out" data-out hidden>'
        '<div class="eq2-bar">'
        '<h2 data-out-h></h2>'
        f'<button type="button" class="eq2-act" data-act="zip" hidden>{e(ui["zip"])}</button>'
        '</div>'
        '<ol class="eq2-grid" data-grid></ol>'
        '</div>'
        '<div class="eq2-hist" data-hist>'
        f'<b>{e(ui["hist"])}</b>'
        f'<p class="eq2-hist-empty" data-hist-empty>{e(ui["hist_empty"])}</p>'
        '<ul class="eq2-hist-list" data-hist-list></ul>'
        '</div>'
        f'<p class="eq2-keep">{e(ui["keep"])}</p>'
        '<div class="esimqr-big" data-big hidden>'
        '<div class="esimqr-big-in">'
        f'<button type="button" class="esimqr-big-x" data-act="big-close" aria-label="{"Close" if is_en else "关闭"}">×</button>'
        '<canvas width="600" height="600"></canvas>'
        '<div class="esimqr-actions">'
        f'<button type="button" class="esimqr-btn" data-act="big-dl">{e(ui["dl"])}</button>'
        f'<button type="button" class="esimqr-btn ghost" data-act="big-copy">{e(ui["copy"])}</button>'
        '</div>'
        '</div>'
        '</div>'
        '<div class="eq2-toast" data-toast role="status" aria-live="polite"></div>'
        '</div>'
    )


def esim_qr_html_v2_embed(lang: str, cfg: dict | None = None) -> str:
    """eSIM 详情页嵌入的紧凑版（2026-12-09 站长：换新设计）。

    与指南页完整版同一套皮肤（奶油底橙主题 / 编号步骤 / 同款输入框、
    主按钮与结果卡），紧凑处只去掉：页头品牌条（绵羊 + 口号 + 纸飞机）、四特性、
    实时预览区、历史记录，以及模式胶囊（2026-12-09 站长「详情页无需普通模式」：
    详情页只有 eSIM 模式，普通模式页签和面板都不渲染）。两种输入方式都保留：
      1) 中国商家给的一整串 LPA 粘进大框（自动识别，可多条）；
      2) 展开「手动填」两个框，分开填 SM-DP+ 地址 + 激活码（老用户的手感）。
    单条生成直接在下面出结果卡（详情页没有预览区，绝不能把唯一的码藏起来）。
    """
    is_en = lang == "en"
    ui = _ESIMQR_UI["en" if is_en else "zh"]
    c = dict(TOOL_CFG_DEFAULT)
    c.update(cfg or {})
    mx = int(c["batch_limit"])
    tpl_v = asset_ver("assets/img/esimqr/card-template.webp")
    logo_v = asset_ver("assets/img/esimqr/logo.webp")

    def F(name: str, label: str, ph: str, extra: str = "") -> str:
        return (
            f'<label class="eq2-f"><span>{e(label)}</span>'
            f'<input class="eq2-in" type="text" data-f="{name}" placeholder="{e(ph)}" {extra}'
            ' autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false"></label>'
        )

    def box(field_name: str, ph: str, rows: int = 3) -> str:
        return (
            '<div class="eq2-box">'
            f'<textarea data-f="{field_name}" rows="{rows}" placeholder="{e(ph)}" spellcheck="false" '
            'autocomplete="off" autocapitalize="off" autocorrect="off"></textarea>'
            f'<button type="button" class="eq2-trash" data-act="clear" aria-label="{e(ui["clear"])}">'
            f'{_eq2_ico("trash", "eq2-trash-i")}</button>'
            '</div>'
        )

    go = (
        '<button type="button" class="eq2-go" data-act="go" disabled>'
        f'{_eq2_ico("spark", "eq2-go-i")}<span>{e(ui["v2_go"])}</span></button>'
    )
    pane_esim = (
        '<div class="eq2-pane" data-pane="esim">'
        f'<div class="eq2-step"><span class="eq2-n">1</span><h3 class="eq2-step-t">{e(ui["step1"])}</h3></div>'
        + box("in", ui["v2_ph_embed"])
        + '<div class="eq2-row">'
        f'<p class="eq2-hint" data-hint="esim" role="status" aria-live="polite">{e(ui["v2_idle"])}</p>'
        '<span class="eq2-tools">'
        f'<button type="button" class="eq2-mini-btn" data-act="paste">{e(ui["paste"])}</button>'
        f'<button type="button" class="eq2-mini-btn" data-act="clear2">{e(ui["clear"])}</button>'
        '</span></div>'
        '<details class="eq2-adv">'
        f'<summary>{e(ui["adv"])}</summary>'
        '<div class="eq2-adv-fields">'
        + F("addr2", ui["addr"], ui["addr_ph"])
        + F("code2", ui["code"], ui["code_ph"])
        + '</div></details>'
        + '<div class="eq2-meta">'
        + F("title", ui["c_title"], ui["title_ph"], 'maxlength="60"')
        + F("sub", ui["c_sub"], ui["sub_ph"], 'maxlength="40"')
        + '</div>'
        f'<label class="eq2-chk"><input type="checkbox" data-f="num" checked><span>{e(ui["num"])}</span></label>'
        + go
        + '</div>'
    )
    return (
        f'<div class="esimqr esimqr-v2 is-embed" data-esimqr data-v2 data-mode="compact" data-lang="{lang}" '
        f'data-max="{mx}" data-tpl="/assets/img/esimqr/card-template.webp?v={tpl_v}" '
        f'data-logo="/assets/img/esimqr/logo.webp?v={logo_v}" '
        f'data-dark="{e(c["qr_dark"])}" data-accent="{e(c["qr_accent"])}" data-bg="{e(c["qr_bg"])}" '
        f'data-default="{e(c["default_text"])}">'
        '<div class="eq2-embed">'
        '<div class="eq2-panel is-embed">'
        + pane_esim
        + '<div class="eq2-out" data-out hidden>'
        '<div class="eq2-bar">'
        '<h2 data-out-h></h2>'
        f'<button type="button" class="eq2-act" data-act="zip" hidden>{e(ui["zip"])}</button>'
        '</div>'
        '<ol class="eq2-grid" data-grid></ol>'
        '</div>'
        f'<p class="eq2-privline">{_eq2_ico("shield", "eq2-priv-i")}<span>{e(ui["priv"])}</span></p>'
        '</div>'
        '</div>'
        '<div class="esimqr-big" data-big hidden>'
        '<div class="esimqr-big-in">'
        f'<button type="button" class="esimqr-big-x" data-act="big-close" aria-label="{"Close" if is_en else "关闭"}">×</button>'
        '<canvas width="600" height="600"></canvas>'
        '<div class="esimqr-actions">'
        f'<button type="button" class="esimqr-btn" data-act="big-dl">{e(ui["dl"])}</button>'
        f'<button type="button" class="esimqr-btn ghost" data-act="big-copy">{e(ui["copy"])}</button>'
        '</div>'
        '</div>'
        '</div>'
        '<div class="eq2-toast" data-toast role="status" aria-live="polite"></div>'
        '</div>'
    )


def esim_qr_html_legacy(lang: str, cfg: dict | None = None, compact: bool = False) -> str:
    """旧版工具（分段控件 + 分开填表单 + 批量清单）。

    2026-12-09 起两个位置都改走 v2：指南页 esim_qr_html_v2、eSIM 详情页 esim_qr_html_v2_embed。
    这个函数已不挂到任何页面，保留只作历史参考（改它不会影响线上）。
    """
    is_en = lang == "en"
    ui = _ESIMQR_UI["en" if is_en else "zh"]
    c = dict(TOOL_CFG_DEFAULT)
    c.update(cfg or {})
    mx, cols = int(c["batch_limit"]), int(c["grid_columns"])
    style = (f'style="--eq-cols:{cols};--eq-dark:{c["qr_dark"]};--eq-accent:{c["qr_accent"]};'
             f'--eq-bg:{c["qr_bg"]}"')
    attrs = (
        f'data-esimqr data-mode="{"compact" if compact else "full"}" data-lang="{lang}" '
        f'data-max="{mx}" data-cols="{cols}" data-dark="{e(c["qr_dark"])}" '
        f'data-accent="{e(c["qr_accent"])}" data-bg="{e(c["qr_bg"])}" '
        f'data-default="{e(c["default_text"])}"'
    )
    # 卡面（2026-12-09 站长拍板）：紧凑版也用新卡面——页面带上底图地址，脚本用它画
    # 「底图 + 圆点码 + 信息条（套餐名 ｜ 有效期）」；底图拿不到时脚本自动退回旧画法。
    if compact:
        tpl_ver = asset_ver("assets/img/esimqr/card-template.webp")
        attrs += f' data-tpl="/assets/img/esimqr/card-template.webp?v={tpl_ver}"'
    cls = "esimqr is-compact is-cardv2" if compact else "esimqr"
    modeswitch = ""
    if not compact:
        modeswitch = (
            f'<div class="esimqr-modes" role="group" aria-label="{e(ui["mode_aria"])}">'
            f'<button type="button" class="esimqr-mode is-on" data-emode="esim" aria-pressed="true">'
            f'{e(ui["mode_esim"])}</button>'
            f'<button type="button" class="esimqr-mode" data-emode="plain" aria-pressed="false">'
            f'{e(ui["mode_plain"])}</button>'
            '</div>'
        )
    qr_icon = (
        '<svg class="esimqr-ico" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
        '<path fill="currentColor" d="M3 3h7v7H3V3zm2 2v3h3V5H5zm9-2h7v7h-7V3zm2 2v3h3V5h-3zM3 14h7v7H3v-7zm2 2v3h3v-3H5z'
        'm9-2h3v3h-3v-3zm5 0h2v2h-2v-2zm-5 5h2v2h-2v-2zm3 1h2v2h-2v-2zm2 2h2v2h-2v-2z"/></svg>'
    )
    priv = (
        '<p class="esimqr-priv">'
        f'<b>{e(ui["priv"])}</b> '
        f'<span>{e(ui["priv_more"])}</span>'
        '</p>'
    )
    single = (
        '<div class="esimqr-single-body">'
        '<div>'
        '<div class="esimqr-fields" data-group="esim">'
        f'<p class="esimqr-legend">{e(ui["legend_esim"])}</p>'
        '<div class="esimqr-fcard">'
        + _esimqr_field("addr", ui["addr"], ui["addr_ph"])
        + _esimqr_field("code", ui["code"], ui["code_ph"])
        + _esimqr_field("lpa", ui["lpa"], ui["lpa_ph"], wide=True)
        + '</div>'
        '</div>'
        '<div class="esimqr-fields" data-group="plain" hidden>'
        f'<p class="esimqr-legend">{e(ui["legend_plain"])}</p>'
        '<div class="esimqr-fcard is-pill is-multi">'
        '<label class="esimqr-field is-wide"><span>'
        f'{e(ui["plain_text"])}</span>'
        f'<textarea data-f="text" rows="4" placeholder="{e(ui["plain_ph"])}" spellcheck="false"></textarea>'
        '</label>'
        '</div>'
        '</div>'
        '<div class="esimqr-fields">'
        + ('' if compact else f'<p class="esimqr-legend" data-lbl="legend_caption">{e(ui["legend_caption"])}</p>')
        + ('<div class="esimqr-fcard">'
           + _esimqr_field("title", ui["c_title"], ui["c_title_ph"], wide=True)
           + _esimqr_field("sub", ui["c_sub"], ui["c_sub_ph"], wide=True)
           + '</div>'
           if compact else
           '<div class="esimqr-fcard is-pill">'
           + _esimqr_field("caption", ui["caption"], ui["caption_ph"], wide=True)
           + '</div>')
        + '</div>'
        '<div class="esimqr-actions">'
        f'<button type="button" class="esimqr-btn" data-act="single-go">{qr_icon}{e(ui["go"])}</button>'
        f'<button type="button" class="esimqr-btn ghost" data-act="single-clear">{e(ui["clear"])}</button>'
        '</div>'
        '<p class="esimqr-msg" data-msg="single" role="status" aria-live="polite"></p>'
        '</div>'
        '<div class="esimqr-out" data-out hidden>'
        f'<div class="esimqr-card"><canvas data-canvas width="600" height="680" role="img" '
        f'aria-label="{e(ui["canvas_alt"])}"></canvas></div>'
        '<div class="esimqr-actions">'
        f'<button type="button" class="esimqr-btn" data-act="single-dl">{e(ui["dl"])}</button>'
        f'<button type="button" class="esimqr-btn ghost" data-act="single-copy">{e(ui["copy"])}</button>'
        f'<button type="button" class="esimqr-btn ghost" data-act="single-share">{e(ui["share"])}</button>'
        '</div>'
        '</div>'
        '</div>'
    )
    tabs = ""
    batch = ""
    if not compact:
        tabs = (
            '<div class="esimqr-tabs" role="tablist">'
            f'<button type="button" class="esimqr-tab is-on" data-tab="single" role="tab" '
            f'aria-selected="true">{e(ui["tab_single"])}</button>'
            f'<button type="button" class="esimqr-tab" data-tab="batch" role="tab" aria-selected="false">'
            f'{e(ui["tab_batch"])} · {mx}</button>'
            '</div>'
        )
        batch = (
            '<div class="esimqr-pane" data-pane="batch" hidden>'
            '<div class="esimqr-fields">'
            f'<p class="esimqr-legend">{e(ui["legend_bulk"])}</p>'
            '<div class="esimqr-fcard is-pill is-multi">'
            '<label class="esimqr-field is-wide">'
            f'<span data-lbl="bulk">{e(ui["bulk"])}</span>'
            f'<textarea data-f="bulk" rows="7" placeholder="{e(ui["bulk_ph"])}" spellcheck="false"></textarea>'
            '</label>'
            '</div>'
            '</div>'
            '<p class="esimqr-msg" data-msg="batch" role="status" aria-live="polite"></p>'
            f'<p class="esimqr-hint" data-count-tip><span data-lbl="list_tip">{e(ui["list_tip"])}</span>'
            f'<span data-count-wrap hidden>{" (" if is_en else "（"}<span data-count></span>'
            f'{")" if is_en else "）"}</span></p>'
            '<ol class="esimqr-list" data-list></ol>'
            '<div class="esimqr-actions">'
            f'<button type="button" class="esimqr-btn" data-act="batch-go">{qr_icon}{e(ui["gen"])}</button>'
            f'<button type="button" class="esimqr-btn ghost" data-act="batch-clear">{e(ui["clear"])}</button>'
            f'<button type="button" class="esimqr-btn ghost" data-act="zip" hidden>{e(ui["zip"])}</button>'
            '</div>'
            '<div class="esimqr-grid" data-grid></div>'
            '</div>'
        )
    hist = ""
    keep = ""
    if not compact:
        hist = (
            '<div class="esimqr-hist" data-hist>'
            f'<b>{e(ui["hist"])}</b>'
            f'<p class="esimqr-hist-empty" data-hist-empty>{e(ui["hist_empty"])}</p>'
            '<ul class="esimqr-hist-list" data-hist-list></ul>'
            '</div>'
        )
        keep = f'<p class="esimqr-keep">{e(ui["keep"])}</p>'
    return (
        f'<div class="{cls}" {attrs} {style}>'
        + modeswitch
        + tabs
        + (f'<p class="esimqr-hint">{e(ui["msg_hint"])}</p>' if compact else "")
        + priv
        + '<div class="esimqr-pane" data-pane="single">' + single + '</div>'
        + batch
        + hist
        + keep
        + '<div class="esimqr-big" data-big hidden>'
        '<div class="esimqr-big-in">'
        f'<button type="button" class="esimqr-big-x" data-act="big-close" '
        f'aria-label="{"Close" if is_en else "关闭"}">×</button>'
        '<canvas width="600" height="680"></canvas>'
        '<div class="esimqr-actions">'
        f'<button type="button" class="esimqr-btn" data-act="big-dl">{e(ui["dl"])}</button>'
        f'<button type="button" class="esimqr-btn ghost" data-act="big-copy">{e(ui["copy"])}</button>'
        '</div>'
        '</div>'
        '</div>'
        '</div>'
    )


def esim_qr_section(lang: str) -> str:
    """eSIM 详情页在「怎么参与」（步骤）之后嵌的紧凑版一块，链回指南看完整说明。"""
    is_en = lang == "en"
    ui = _ESIMQR_UI["en" if is_en else "zh"]
    slug = esimqr_guide(lang)
    if not slug:
        return ""
    guide = GUIDES.get(slug) or {}
    body = esim_qr_html(lang, guide.get("tool_cfg") or {}, compact=True)
    href = "/" + guide_path(slug, lang)
    return (
        f'<section class="dp-sec is-esimqr"><h2>{e(ui["sec_h"])}</h2>'
        f'<p class="esimqr-hint">{e(ui["sec_lead"])}</p>'
        + body
        + f'<p class="esimqr-hint"><a class="esimqr-link" href="{e(href)}">{e(ui["sec_link"])}</a></p>'
        '</section>'
    )


def _gd_section_body(blocks: list[dict], sid: str, is_en: bool, lang: str,
                     need_deal, h3_items: list[tuple[str, str]]) -> str:
    """一节的正文块 → HTML；顺手给节内的 H3 发锚点 sec-<key>-h1..n 并记下目录子项。"""
    out: list[str] = []
    for b in blocks:
        if b["t"] == "h3":
            bid = f"{sid}-h{len(h3_items) + 1}"
            h3_items.append((bid, _gd(b["text"], is_en)))
            b = {**b, "id": bid}
        out.append(_gd_block_html(b, is_en, lang, need_deal))
    return "".join(out)


def render_prose_guide_page(guide: dict, deals_by_id: dict, en_map: dict, today, lang: str) -> str:
    """文章式常青指南（2026-12-03 Wise Wisetag）：面包屑 + 导语 + 吸顶目录 + 分节正文 + 提醒。

    复用榜单式指南的 .dp 外壳、.gd-* 样式与 jump.js；结构化数据只要 Article + Breadcrumb：
    这页没有可列的榜单，硬塞一个 ItemList 反而会误导搜索引擎。
    """
    set_lang(lang)
    is_en = lang == "en"
    # 英文专属追加问答（2026-12-16，来自 front matter 的 faq_en）：接在常见问题末尾，
    # 只改英文页；复制一份 sections 再改，不能动缓存里的 guide，否则下一次渲染中文页也会带上。
    extra_faq = guide.get("faq_en") or []
    if is_en and extra_faq:
        new_secs = []
        for sec in guide["sections"]:
            if str(sec.get("key")) != "faq":
                new_secs.append(sec)
                continue
            blocks = []
            for b in sec["blocks"]:
                if b["t"] == "answer":
                    b = {**b, "acc": True,
                         "rows": list(b["rows"]) + [{"k": (r["k"], r["k"]), "v": (r["v"], r["v"])}
                                                     for r in extra_faq]}
                blocks.append(b)
            new_secs.append({**sec, "blocks": blocks})
        guide = {**guide, "sections": new_secs}
    gf_btn, gf_bar = guide_find_parts(lang)
    slug = str(guide["slug"])
    cat_slug = str(guide.get("cat") or "bank")
    h1 = _gd(guide["h1"], is_en)
    seo_title = brand_title(_gd(guide["seo_title"], is_en), _SITE_NAMES["en" if is_en else "zh"], is_en)
    desc = fit_description(_gd(guide["desc"], is_en))
    lead = _gd(guide["lead"], is_en)
    # 首屏快答（2026-12-16 SEO 结构三条之一）：英文指南在署名行下、导语之上加 2–3 句结论，
    # 带价格 / 国家 / 资格 / 变动日期，内容只从正文提炼（来源是 front matter 的 answer_en）。
    # 纯文字，样式复用 .gd-lead，不加任何 CSS；中文页没有这一段（站长 12-15：新内容只产英文）。
    quick = guide.get("quick") or ""
    quick_html = _gd_ps(f"**Short answer.** {quick}", "gd-lead") if (is_en and quick.strip()) else ""
    crumb = _gd(guide["crumb"], is_en)
    # 工具型指南（正文里有 `tool: esim-qr`）：多带一份工具样式与脚本，
    # 结构化数据除了 Article 还要 FAQPage + WebApplication（2026-12-08 站长要求做满 SEO）。
    # 只认 esim-qr 工具块：WebApplication / FAQPage 是它的结构化数据，别的 tool 块（如 game-toc）不该带
    has_tool = any(b["t"] == "tool" and b.get("tool") == "esim-qr"
                   for sec in guide["sections"] for b in sec["blocks"])
    # 日期树（tool: game-toc）：样式只在这一页的 <head> 出一次，正文里不重复内联（2026-12-11）
    has_game_toc = any(b["t"] == "tool" and b.get("tool") == "game-toc"
                       for sec in guide["sections"] for b in sec["blocks"])
    # 常见问题折叠（2026-12-14 推广到全部指南）：有 acc 问答块的页面才注入 FAQ_ACC_CSS；
    # 枢纽页（本来就有 game-toc）也走这条，样式与拆之前逐字一致。
    has_faq_acc = any(b.get("acc") for sec in guide["sections"] for b in sec["blocks"])
    site_name = "CLMOW" if is_en else "CLMOW"
    home = "/en/" if is_en else "/"
    canon = guide_url(slug, lang)
    other = "zh" if is_en else "en"
    switch_href = "/" + guide_path(slug, other)
    has_en = guide_has_en(slug)
    has_zh = guide_has_zh(slug)
    if not has_en:
        # 只有中文的 Markdown 指南：没有英文页可切，切换按钮去英文版指南汇总页
        switch_href = "/en/guides/"
    if not has_zh:
        # 只有英文（发布语言选「只英文」）：切换按钮去中文版指南汇总页
        switch_href = "/guides/"
    switch_lang = "zh-CN" if is_en else "en"
    switch_aria = ui("gd_switch_aria_zh") if is_en else ui("gd_switch_aria")
    og_image, og_ver = guide_og_image(slug, is_en, _gd(guide.get("cover") or ("", ""), is_en))
    og_locale = "en_US" if is_en else "zh_CN"
    og_locale_alt = "zh_CN" if is_en else "en_US"
    cat_label = (
        CAT_EN.get(cat_slug, (CAT_META[cat_slug]["label"], ""))[0]
        if is_en
        else CAT_META[cat_slug]["label"]
    )
    # 文章式指南也支持 published（与榜单式一致）：schema 里 datePublished=published、
    # dateModified=两者取晚，页面上「更新于」仍走 verified（本页可见日期）。
    # 与 sitemap 的 lastmod 同一口径：common.guide_dates()。
    published, verified, modified = guide_dates(guide, deals_by_id, today.isoformat())
    about = guide.get("about")
    about_ld = {"@type": "Thing", "name": _gd(about, is_en)} if about else None

    def need_deal(deal_id: str) -> tuple[dict, dict]:
        deal = deals_by_id.get(deal_id)
        if not deal:
            raise SystemExit(f"指南 {slug} 引用了不存在的条目：{deal_id}")
        en_guide_skips(slug, deal_id, is_en)  # 英文侧暂停的只提示；块渲染里按 _EN_HELD 降级
        return deal, en_map.get(deal_id, {})

    # 2026-12-05 指南统一骨架（见 PROSE_GUIDE_ROLES）：先说结论 → 正文各节 → 常见问题 →
    # 提醒与待核实 → 来源与参考 → 站内相关。固定节的标题由这里给、不渲染 sec-lead；
    # 站内相关只放条目与指南（分类页入口由页底按钮负责），去掉后为空就整节不出。
    def sec_role(sec: dict) -> str:
        return PROSE_GUIDE_ROLES.get(str(sec["key"]), "body")

    ordered = sorted(guide["sections"], key=lambda s: PROSE_GUIDE_ORDER.index(sec_role(s)))
    # 页尾「来源：…」一句并进「来源与参考」节末尾（来源只出现一处）；没有来源节就补一个只含这句的。
    read_note = _gd(guide.get("read_note") or ("", ""), is_en)
    if read_note and not any(sec_role(x) == "sources" for x in ordered):
        ordered.append({"key": "sources", "h2": PROSE_GUIDE_H2["sources"], "blocks": [], "jump": False})
    sections_html: list[str] = []
    jump_items: list[tuple[str, str]] = []
    appx_at: int | None = None  # 「站内相关 / 来源与参考」第一节的位置，页尾提醒插在它前面
    for sec in ordered:
        key = str(sec["key"])
        role = sec_role(sec)
        sid = f"sec-{key}"
        blocks = sec["blocks"]
        if role == "related":
            blocks = []
            for b in sec["blocks"]:
                if b["t"] == "links":
                    # 2026-12-09 站长（轻量修，批准）：正文手写的相关卡也补上同款小标签。
                    # 手写链接只有 kind、没有 kicker（自动卡才有），按链接目标补：
                    # /d/ → 「情报 / Deal」、/guides/ → 「文章 / Guide」，与自动卡同一份文案（md_guides.REL_KICK）。
                    # 链接、标题、定制描述、引子段全部照旧，这里只多个小标签；外链和别的路径在下面就被滤掉，不加标签。
                    items = []
                    for it in b["items"]:
                        if it["kind"] not in ("deal", "guide"):
                            continue
                        # 2026-12-16 SEO 内链补密：只挂英文页的同族文章链（站长 12-15：新内容只产英文），
                        # 中文页这一条不出——中文页保持逐字节不变。
                        if it.get("en_only") and not is_en:
                            continue
                        # 手写链接的 kicker 是空对 ("", "")（自动卡才有真文案）：两侧都空才补，
                        # 已有文案的自动卡原样不动。
                        kick = it.get("kicker") or ("", "")
                        if not any(str(x or "").strip() for x in kick):
                            it = {**it, "kicker": REL_KICK[it["kind"]]}
                        items.append(it)
                    b = {**b, "items": items}
                    if not b["items"]:
                        continue
                blocks.append(b)
            if not blocks:
                continue
        h3_items: list[tuple[str, str]] = []
        if role == "body":
            body = _gd_section_body(blocks, sid, is_en, lang, need_deal, h3_items)
        else:
            body = "".join(_gd_block_html(b, is_en, lang, need_deal) for b in blocks)
        if role == "sources" and read_note:
            body += f'<p class="gd-src-note">{e(read_note)}</p>'
        h2 = _gd(PROSE_GUIDE_H2[role], is_en) if role in PROSE_GUIDE_H2 else _gd(sec["h2"], is_en)
        sec_lead = _gd(sec["lead"], is_en) if role == "body" and sec.get("lead") else ""
        lead_html = f'<p class="gd-sec-lead">{e(sec_lead)}</p>' if sec_lead else ""
        appx = " gd-appx" if role in PROSE_GUIDE_APPENDIX else ""
        sections_html.append(
            f'<section class="gd-sec{appx}" id="{sid}">'
            f'<h2 class="gd-h2">{e(h2)}</h2>{lead_html}{body}</section>'
        )
        if sec.get("jump") is not False:
            jump_items.append((sid, h2, "x" if role in ("faq", "caution", "related", "sources") else "",
                               h3_items))
        if role in ("related", "sources") and appx_at is None:
            appx_at = len(sections_html) - 1

    # 页尾的「底线提醒」可选：Medium 改版后多数文章的提醒已经并进正文的引用块，
    # 只在真有独立事实时才留一节（旧版这里无条件读 guide["caveats"]）。
    caveats_block = ""
    cav = guide.get("caveats")
    if cav:
        caveats_html = "".join(
            f'<div class="gd-caveat"><h3>{icon(str(c["icon"]), "gd-caveat-i")}'
            f'{e(_gd(c["t"], is_en))}</h3><p>{e(_gd(c["b"], is_en))}</p></div>'
            for c in cav["items"]
        )
        caveats_block = (
            f'<section class="gd-sec gd-sec-cav" id="sec-{e(str(cav["key"]))}">'
            f'<h2 class="gd-h2">{e(_gd(cav["h2"], is_en))}</h2>'
            f'<div class="gd-caveats">{caveats_html}</div></section>'
        )
        if cav.get("jump") is not False:
            jump_items.append((f'sec-{cav["key"]}', _gd(cav["h2"], is_en), "x"))

    if caveats_block:
        # 顺序：正文 → 提醒 → 来源与参考 → 站内相关
        sections_html.insert(len(sections_html) if appx_at is None else appx_at, caveats_block)
        caveats_block = ""

    # 2026-12-08 用户：指南文章的广告放在「来源与参考」前面（提醒之后），按指南分类在 CMS 设。
    # 工具型指南也放（2026-12-08 21:52 站长改为要加）。
    gad = guide_page_ads_html(_guide_cat(str(guide["slug"])), lang)
    if gad:
        at = next((i for i, h in enumerate(sections_html) if h.startswith('<section class="gd-sec gd-appx"')),
                  len(sections_html))
        sections_html.insert(at, gad)

    # 2026-12-03：吸顶胶囊条改成导语下方一份不吸顶的「本文目录」（Medium 式），
    # 目录项用小节完整 H2，锚点不变，搜索结果的「跳至」链接也能直接取用。
    # 2026-12-05 用户：目录改 <details>，手机默认收起、桌面展开（gd_toc_html）
    jump_html = gd_toc_html(_gd(guide["jump_aria"], is_en), jump_items, is_en)

    # 限时指南的收尾（2026-12-07 POVNOMAD 圣诞抽奖）：指南自己写 end，过了最后一天，每日重建
    # 自动在正文顶上挂一条「活动已结束」提示（复用 .gd-tip 组件与 warning 配色，不动版式）；
    # 替代入口由「站内相关」里那张条目卡承担。没有 end 的指南输出与以前逐字节相同。
    ended_html = ""
    end_iso = str(guide.get("end") or "")
    if end_iso and guide.get("ended_t") and today > parse_date(end_iso):
        ended_html = (
            f'<div class="gd-tip is-warn">{icon("warn", "gd-tip-i")}'
            f'<div class="gd-tip-b"><b>{e(_gd(guide["ended_t"], is_en))}</b>'
            + (f'<p>{_gd_inline(_gd(guide["ended_b"], is_en))}</p>' if _gd(guide.get("ended_b") or ("", ""), is_en) else "")
            + '</div></div>'
        )

    # 页底 CTA 的详情页入口：取正文里第一张 deal 链接卡，没有就退回分类页。
    cta_deal = next(
        (it["id"] for sec in guide["sections"] for b in sec["blocks"]
         if b["t"] == "links" for it in b["items"] if it["kind"] == "deal"),
        None,
    )
    cta_deal_html = ""
    # 2026-12-05 用户：页底「相关详情」按钮全部指南统一去掉（正文条目已有链接；cta.deal 文案保留不渲染）。
    if False and cta_deal:
        cta_deal_html = (
            f'<a href="/{e(deal_path(cta_deal, lang))}">{icon("bank", "gd-cta-i")}'
            f'{e(_gd(guide["cta"]["deal"], is_en))}</a>'
        )
    # 2026-12-13：分类页已删（crypto）的文章不再出「看全部 X 优惠」这枚 CTA——指过去是 404，
    # 没有页可落就干脆不出一颗空按钮；页底 CTA 整块跟着不出（那块里只有它和一直在关着的 cta.deal）。
    # 其他分类逐字不变。
    cta_main_html = (
        f'<a class="gd-cta-main" href="/{e(cat_path(cat_slug, lang))}">'
        f'{e(_gd(guide["cta"]["main"], is_en))}'
        '<span class="cta-arr" aria-hidden="true">→</span></a>'
        if cat_slug in CAT_PAGE_SLUGS else ""
    )
    cta_nav_html = ""
    if cat_slug in CAT_PAGE_SLUGS or cta_deal_html:
        # 分行拼而不是塞在模板里的一行：compact_html 会去掉行首缩进但保留换行，
        # 这样非 crypto 的文章页产物与改前逐字节一致（不影响任何已有页面）。
        cta_nav_html = (
            f'<nav class="gd-cta" aria-label="{e(ui("cat_aria"))}">\n'
            f'        {cta_main_html}\n'
            f'        {cta_deal_html}\n'
            f'      </nav>'
        )

    # 文章式指南里的 table 块（2026-12-04 OpenCode 免费模型指南）：页面上有 .gd-table 时
    # check_schema 要求带 ItemList。只收表里带站内详情页 id 的行（ItemList 每条必须落到 /d/），
    # 按表内出现顺序、同一条只计一次；没有任何 id 行时不出 ItemList。
    pl_items: list[dict] = []
    pl_seen: set[str] = set()
    for sec in guide["sections"]:
        for b in sec["blocks"]:
            if b["t"] != "table":
                continue
            for row in b["rows"]:
                rid = row.get("id")
                if not rid or rid in pl_seen:
                    continue
                pl_seen.add(rid)
                deal, _ = need_deal(rid)
                if _deal_paused(deal["id"], is_en):  # 本次暂停的条目不进 ItemList
                    continue
                pl_items.append({
                    "@type": "ListItem",
                    "position": len(pl_items) + 1,
                    "name": _gd(row["name"], is_en),
                    "url": deal_url(deal["id"], lang),
                    "description": " · ".join(
                        x for x in (_gd(row["value"], is_en), _gd(row["gate"], is_en)) if x
                    ),
                })
    # 日期树（tool: game-toc）的 ItemList：只列在架游戏，指各自的 /d/ 详情页，不带 Offer（2026-12-11 站长拍板）
    toc_itemlist: list[dict] = []
    if has_game_toc:
        toc_items: list[dict] = []
        for sec in guide["sections"]:
            for b in sec["blocks"]:
                if b["t"] != "tool" or b.get("tool") != "game-toc":
                    continue
                for y in b.get("nodes") or []:
                    for mo in y.get("months") or []:
                        for dy in mo.get("days") or []:
                            for it in dy.get("items") or []:
                                did = str(it.get("id") or "")
                                if not did or it.get("ended") or _deal_paused(did, is_en):
                                    continue
                                toc_items.append({
                                    "@type": "ListItem",
                                    "position": len(toc_items) + 1,
                                    "name": _gd(it["title"], is_en),
                                    "url": deal_url(did, lang),
                                })
        if toc_items:
            toc_itemlist.append({
                "@context": "https://schema.org",
                "@type": "ItemList",
                "@id": canon + "#itemlist",
                "name": h1,
                "numberOfItems": len(toc_items),
                "itemListElement": toc_items,
            })

    prose_itemlist: list[dict] = []
    if pl_items:
        prose_itemlist.append({
            "@context": "https://schema.org",
            "@type": "ItemList",
            "@id": canon + "#itemlist",
            "name": h1,
            "numberOfItems": len(pl_items),
            "itemListElement": pl_items,
        })

    # 常见问题（FAQPage）2026-12-16：站长 12-16 01:22 看完「旧站规拦 FAQPage vs 他那句『加』算不算推翻」
    # 的说明后回「加」，明确推翻旧站规（指南不加 FAQPage 那条作废）。所以英文指南只要有 FAQ 节
    # 就配一段 FAQPage 结构化，问答逐条等于页面上折叠块里的字，不新写、不改可见内容；中文页不动。
    # 工具型指南的 FAQPage 仍走 tool_ld（下面 has_tool 那段），不在这里重复一份。
    faq_rows: list[tuple[str, str]] = []
    for sec in guide["sections"]:
        if str(sec.get("key")) != "faq":
            continue
        for b in sec["blocks"]:
            if b["t"] == "answer":
                for row in b["rows"]:
                    q_txt, a_txt = _gd(row["k"], is_en), _gd(row["v"], is_en)
                    if q_txt and a_txt:
                        faq_rows.append((q_txt, a_txt))

    plain_faq_ld: list[dict] = []
    if faq_rows and is_en and not has_tool:
        plain_faq_ld.append({
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "@id": canon + "#faq",
            "url": canon,
            "inLanguage": "en",
            "isPartOf": {"@id": canon + "#article"},
            "mainEntity": [
                {"@type": "Question", "name": q_txt,
                 "acceptedAnswer": {"@type": "Answer", "text": a_txt}}
                for q_txt, a_txt in faq_rows
            ],
        })

    # 工具型指南的额外结构化数据：WebApplication（工具本体）+ FAQPage（页面上的常见问题逐条一致）。
    # 注意：不带 offers（全站禁 Product / Offer），用 isAccessibleForFree 表达免费。
    tool_ld: list[dict] = []
    if has_tool:
        tool_ld.append({
            "@context": "https://schema.org",
            "@type": "WebApplication",
            "@id": canon + "#app",
            "name": h1,
            "url": canon,
            "description": desc,
            "applicationCategory": "UtilitiesApplication",
            "operatingSystem": "Any (runs in the browser)",
            "browserRequirements": "Requires JavaScript",
            "isAccessibleForFree": True,
            "inLanguage": "en" if is_en else "zh-CN",
            "isPartOf": {"@type": "WebSite", "@id": SITE_WEB_ID},
            "publisher": {"@type": "Organization", "name": site_name, "url": SITE_URL},
        })
        if faq_rows:
            tool_ld.append({
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "@id": canon + "#faq",
                "inLanguage": "en" if is_en else "zh-CN",
                "mainEntity": [
                    {"@type": "Question", "name": q_txt,
                     "acceptedAnswer": {"@type": "Answer", "text": a_txt}}
                    for q_txt, a_txt in faq_rows
                ],
            })

    ld = ld_json(
        [
            {
                "@context": "https://schema.org",
                "@type": "Article",
                "@id": canon + "#article",
                "headline": h1,
                "description": desc,
                "inLanguage": "en" if is_en else "zh-CN",
                "datePublished": published,
                "dateModified": modified,
                "author": {"@type": "Person", "name": GUIDE_AUTHOR_NAME, "url": SITE_URL + ("about/", "en/about/")[is_en]},
                "publisher": {
                    "@type": "Organization",
                    "name": site_name,
                    "url": SITE_URL,
                    "logo": {"@type": "ImageObject", "url": SITE_URL + "assets/icon-512.png", "width": 512, "height": 512},
                },
                "image": [og_image],
                "mainEntityOfPage": {"@type": "WebPage", "@id": canon},
                "isPartOf": {"@type": "WebSite", "@id": SITE_WEB_ID},
                "articleSection": cat_label,
                **({"about": about_ld} if about_ld else {}),
            },
            *prose_itemlist,
            *toc_itemlist,
            *tool_ld,
            *plain_faq_ld,
            {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "@id": canon + "#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": ui("dp_crumb_home"), "item": SITE_URL + ("en/" if is_en else "")},
                    {"@type": "ListItem", "position": 2, "name": ui("gi_crumb"),
                     "item": guides_index_url(lang)},
                    {"@type": "ListItem", "position": 3, "name": h1, "item": canon},
                ],
            },
        ],
        indent=2,
    )

    jump_js = ""  # 目录不再吸顶，指南页不加载 jump.js

    # 页尾一句话提醒（可选）：Medium 读到底只留一句真容易忘的事，不再推一排提醒卡。
    # 2026-12-05 统一骨架：文章式指南不再渲染页尾 endnote（独有事实已并进「提醒与待核实」）。
    endnote_html = ""

    # 2026-12-05 用户：文章页顶栏补上合集页同款「只搜指南」按钮

    return _page_model('GuidePage', {
        'html_lang': _av(format('en' if is_en else 'zh-CN')),
        'data_lang': _av(format('en' if is_en else 'zh')),
        'today': _av(format(today.isoformat())),
        'consent_required': _av(format(CONSENT_REQUIRED)),
        'security_meta': format(security_meta()),
        'seo_title': format(e(seo_title)),
        'description': _av(format(e(desc))),
        'author': _av(format(site_name)),
        'canonical': _av(format(canon)),
        'hreflang_zh': _av(HREFLANG_ZH),
        'zh_alt_href': _av(guide_url(slug, "zh") if has_zh else ''),
        'en_alt_href': _av(guide_url(slug, "en") if has_en else ''),
        'x_default_href': _av(format(guide_url(slug, 'en') if has_en else guide_url(slug, 'zh'))),
        'og_site_name': _av(format(SITE_WEB_NAME)),
        'og_locale': _av(format(og_locale)),
        'og_locale_alt': _av(format(og_locale_alt)),
        'seo_title_attr': _av(format(e(seo_title))),
        'og_image': _av(format(og_image), '?v=', format(og_ver)),
        'content_e_h1': _av(format(e(h1))),
        'content_published': _av(format(published)),
        'content_modified': _av(format(modified)),
        'content_e_cat_label': _av(format(e(cat_label))),
        'style_css': _av('/assets/css/style.min.css?v=', format(asset_ver('assets/css/style.min.css'))),
        'detail_css': _av('/assets/css/detail.min.css?v=', format(asset_ver('assets/css/detail.min.css'))),
        'consent_css_link': format(consent_css_link()),
        'esimqr_head': format(esimqr_head() if has_tool else ""),
        'gametoc_css': format(GAMETOC_CSS if has_game_toc else ""),
        'faq_acc_css': format(FAQ_ACC_CSS if has_faq_acc else ""),
        'gd_toc_head': format(gd_toc_head()),
        'jsonld': _html('\n', format(ld), '\n'),
        'adsense_head': format(adsense_head()),
        'sprite_svg': format(sprite_svg(GUIDE_ICONS + ("search",))),
        'href_home': _av(format(home)),
        'brand_attrs': _attrs(format(al(*U['brand_aria']))),
        'top_tg_html': format(top_tg_html()),
        'gf_btn': format(gf_btn),
        'dp_guides_pill': format(dp_guides_pill()),
        'float_html': format(dp_float_html(switch_href, switch_lang, switch_aria)),
        'crumb_attrs': _attrs(format(al(*U['dp_crumb_aria']))),
        'ui_dp_crumb_home': format(ui('dp_crumb_home')),
        'guides_href': _av('/', format(e(guides_index_path(lang)))),
        'ui_gi_crumb': format(ui('gi_crumb')),
        'crumb': format(e(crumb)),
        'h1': format(e(h1)),
        'gd_meta_html': format(gd_meta_html(published, _gd(guide['topic'], is_en), verified, is_en)),
        'quick_html': format(quick_html),
        'lead_html': format(_gd_ps(lead, "gd-lead")),
        'jump_html': format(jump_html),
        'ended_html': format(ended_html),
        'join_sections_html': format(''.join(sections_html)),
        'caveats_block': format(caveats_block),
        'endnote_html': format(endnote_html),
        'cta_nav_html': format(cta_nav_html),
        'ui_foot_brand': format(ui('foot_brand', y=today.year)),
        'legal_footer': format(legal_footer(lang)),
        'icp_footer': format(icp_footer()),
        'DP_FAV_JS': format(DP_FAV_JS),
        'jump_js': format(jump_js),
        'consent_js': format(consent_js()),
        'esimqr_scripts': format(esimqr_scripts() if has_tool else ""),
        'gf_bar': format(gf_bar),
    })


GI_PER_PAGE = GUIDES_PER_PAGE  # common.GUIDES_PER_PAGE = 9（2026-12-08 Jun 改为 9）； 2026-12-05 用户：指南合集页一页 8 条（曾短暂改为 10），底部博客式翻页


def gi_page_path(lang: str, n: int) -> str:
    """指南合集第 n 页的站内路径：第 1 页就是 guides/，之后 guides/page/<n>/。"""
    return guides_index_path(lang) + ("" if n <= 1 else f"page/{n}/")


def gi_pager(cur: int, total: int, lang: str) -> str:
    """底部翻页：‹ 1 2 3 … N ›；首尾、当前页前后各一页，其余收成省略号。"""
    if total <= 1:
        return ""
    is_en = lang == "en"
    show = sorted({1, total, cur - 1, cur, cur + 1} & set(range(1, total + 1)))
    parts, last = [], 0
    for n in show:
        if n - last > 1:
            parts.append('<span class="gd-pg-gap" aria-hidden="true">…</span>')
        if n == cur:
            parts.append(f'<span class="gd-pg-n is-cur" aria-current="page">{n}</span>')
        else:
            parts.append(f'<a class="gd-pg-n" href="/{e(gi_page_path(lang, n))}">{n}</a>')
        last = n
    prev_l = "Previous page" if is_en else "上一页"
    next_l = "Next page" if is_en else "下一页"
    if cur > 1:
        prev = f'<a class="gd-pg-n gd-pg-arr" href="/{e(gi_page_path(lang, cur - 1))}" rel="prev" aria-label="{prev_l}">{icon("chevron", "gd-pg-i is-prev")}</a>'
    else:
        prev = f'<span class="gd-pg-n gd-pg-arr is-off" aria-hidden="true">{icon("chevron", "gd-pg-i is-prev")}</span>'
    if cur < total:
        nxt = f'<a class="gd-pg-n gd-pg-arr" href="/{e(gi_page_path(lang, cur + 1))}" rel="next" aria-label="{next_l}">{icon("chevron", "gd-pg-i")}</a>'
    else:
        nxt = f'<span class="gd-pg-n gd-pg-arr is-off" aria-hidden="true">{icon("chevron", "gd-pg-i")}</span>'
    aria = "Pagination" if is_en else "翻页"
    return f'<nav class="gd-pager" aria-label="{aria}">{prev}{"".join(parts)}{nxt}</nav>'


def gi_total_pages(lang: str) -> int:
    n = sum(1 for s in GUIDE_SLUGS if guide_in(s, lang))
    return max(1, -(-n // GI_PER_PAGE))


def render_guides_index_page(today, lang: str, deals_by_id: dict | None = None, page: int = 1) -> str:
    """指南汇总页（单语）：全部常青指南一页列完，作为所有子指南的正式父级页面。

    2026-12-03 Zov 拍板：5 篇不多，不做花哨的分组架子，一屏内把每篇的「所属专题 + 标题 +
    一句话摘要 + 阅读全文」直接摆出来；卡片沿用分类页 .cat-guide 那套暖橙入口语言，
    但独立成 .gd-ix-* 命名空间（更宽的摘要、可换行标题），落在 detail.min.css 里。
    结构化数据：CollectionPage + ItemList（5 条，指向 /guides/<slug>/）+ 两级面包屑；
    不用 Article —— 这一页本身不是文章，只是目录。
    """
    # 2026-12-05 Jun：底部 .gd-cta 不放「回首页看全部优惠」（指南页底部一律不回首页），只留怀旧小屋。
    set_lang(lang)
    is_en = lang == "en"
    site_name = "CLMOW" if is_en else "CLMOW"
    home = "/en/" if is_en else "/"
    total_pages = gi_total_pages(lang)
    canon = SITE_URL + gi_page_path(lang, page)
    other = "zh" if is_en else "en"
    other_page = page if page <= gi_total_pages(other) else 1
    switch_href = "/" + gi_page_path(other, other_page)
    switch_lang = "zh-CN" if is_en else "en"
    switch_aria = ui("gi_switch_aria_zh") if is_en else ui("gi_switch_aria")
    og_image = OG_IMAGE_EN if is_en else OG_IMAGE
    og_locale = "en_US" if is_en else "zh_CN"
    og_locale_alt = "zh_CN" if is_en else "en_US"
    seo_title = list_title(ui("gi_title"), is_en)
    desc = fit_description(ui("gi_desc"))
    if page > 1:
        pg = f"Page {page}" if is_en else f"第 {page} 页"
        seo_title = list_title(ui("gi_title"), is_en, f"{pg} · ")
        desc = fit_description(f"{pg} · {ui('gi_desc')}")
    h1 = ui("gi_h1")
    # dateModified：各篇指南 dateModified 里最晚的一天（与 sitemap lastmod 一致），不再写「今天」
    hub_modified = max(
        (guide_dates(GUIDES[s], deals_by_id or {}, today.isoformat())[2] for s in GUIDE_SLUGS),
        default=today.isoformat(),
    )
    lead = ui("gi_lead")

    cards = []
    items = []
    # 2026-12-05 Jun：新文章靠前（排序见 gi_ordered）
    ordered = gi_ordered(lang)
    start = (page - 1) * GI_PER_PAGE
    for i, slug in enumerate(ordered[start:start + GI_PER_PAGE], start=start + 1):
        guide = GUIDES[slug]
        card = guide["card"]
        topic = _gd(guide["topic"], is_en)
        title = _gd(card["title"], is_en)
        summary = _gd(card["desc"], is_en).strip()
        # 分类页那张入口卡的摘要以「→」收尾，这里把尾巴收干净（摘要只进 ItemList 结构化数据）
        while summary.endswith("→"):
            summary = summary[:-1].rstrip()
        # 2026-12-05 用户：卡片顶部小字由 kicker（与专题标签重复）换成发布日期
        cards.append(gi_card_html(slug, lang))
        items.append(
            {
                "@type": "ListItem",
                "position": i,
                "name": title,
                "url": guide_url(slug, lang),
                "description": f"{topic} · {summary}",
            }
        )

    # hreflang：两种语言都有这一页才互指；第 2 页起只在对方也有同页时才写
    if page == 1:
        gi_alt_links = (
            f'<link rel="alternate" hreflang="{HREFLANG_ZH}" href="{guides_index_url("zh")}">\n'
            f'<link rel="alternate" hreflang="en" href="{guides_index_url("en")}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{guides_index_url("en")}">\n'
        )
    elif page <= gi_total_pages(other):
        zh_u, en_u = SITE_URL + gi_page_path("zh", page), SITE_URL + gi_page_path("en", page)
        gi_alt_links = (
            f'<link rel="alternate" hreflang="{HREFLANG_ZH}" href="{zh_u}">\n'
            f'<link rel="alternate" hreflang="en" href="{en_u}">\n'
            f'<link rel="alternate" hreflang="x-default" href="{en_u}">\n'
        )
    else:
        gi_alt_links = ""
    if page > 1:
        gi_alt_links += f'<link rel="prev" href="{SITE_URL + gi_page_path(lang, page - 1)}">\n'
    if page < total_pages:
        gi_alt_links += f'<link rel="next" href="{SITE_URL + gi_page_path(lang, page + 1)}">\n'
    pager = gi_pager(page, total_pages, lang)
    # 2026-12-05 用户：合集页顶栏加首页同款搜索按钮，但只搜指南（全部页）；标题下纯文字专题筛选读同一份数据
    gi_btn, gi_modal = gi_search_parts(lang)
    gi_filter, gi_filter_js = gi_filter_parts(lang)

    ld = ld_json(
        [
            {
                "@context": "https://schema.org",
                "@type": "CollectionPage",
                "@id": canon + "#webpage",
                "url": canon,
                "name": seo_title,
                "description": desc,
                "inLanguage": "en" if is_en else "zh-CN",
                "isPartOf": {"@type": "WebSite", "@id": SITE_WEB_ID},
                "breadcrumb": {"@id": canon + "#breadcrumb"},
                "mainEntity": {"@id": canon + "#itemlist"},
                "dateModified": hub_modified,
            },
            {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "@id": canon + "#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": ui("dp_crumb_home"), "item": SITE_URL + ("en/" if is_en else "")},
                    {"@type": "ListItem", "position": 2, "name": ui("gi_crumb"), "item": guides_index_url(lang)},
                ],
            },
            {
                "@context": "https://schema.org",
                "@type": "ItemList",
                "@id": canon + "#itemlist",
                "name": h1,
                "numberOfItems": len(items),
                "itemListOrder": "https://schema.org/ItemListOrderAscending",
                "itemListElement": items,
            },
        ],
        indent=2,
    )

    return _page_model('GuidesIndexPage', {
        'html_lang': _av(format('en' if is_en else 'zh-CN')),
        'data_lang': _av(format('en' if is_en else 'zh')),
        'today': _av(format(today.isoformat())),
        'consent_required': _av(format(CONSENT_REQUIRED)),
        'security_meta': format(security_meta()),
        'JS_CLASS_JS': format(JS_CLASS_JS),
        'seo_title': format(e(seo_title)),
        'description': _av(format(e(desc))),
        'author': _av(format(site_name)),
        'canonical': _av(format(canon)),
        'gi_alt_links': format(gi_alt_links),
        'og_site_name': _av(format(SITE_WEB_NAME)),
        'og_locale': _av(format(og_locale)),
        'og_locale_alt': _av(format(og_locale_alt)),
        'seo_title_attr': _av(format(e(seo_title))),
        'og_image': _av(format(og_image), '?v=', format(OG_IMAGE_VER)),
        'content_e_h1': _av(format(e(h1))),
        'style_css': _av('/assets/css/style.min.css?v=', format(asset_ver('assets/css/style.min.css'))),
        'detail_css': _av('/assets/css/detail.min.css?v=', format(asset_ver('assets/css/detail.min.css'))),
        'consent_css_link': format(consent_css_link()),
        'jsonld': _html('\n', format(ld), '\n'),
        'adsense_head': format(adsense_head()),
        'sprite_svg': format(sprite_svg(GUIDE_ICONS + ("search",))),
        'href_home': _av(format(home)),
        'brand_attrs': _attrs(format(al(*U['brand_aria']))),
        'top_tg_html': format(top_tg_html()),
        'gi_btn': format(gi_btn),
        'top_home_html': format(top_home_html(lang)),
        'float_html': format(dp_float_html(switch_href, switch_lang, switch_aria)),
        'crumb_attrs': _attrs(format(al(*U['dp_crumb_aria']))),
        'ui_dp_crumb_home': format(ui('dp_crumb_home')),
        'ui_gi_crumb': format(ui('gi_crumb')),
        'h1': format(e(h1)),
        'lead': format(e(lead)),
        'gi_filter': format(gi_filter),
        'attrs_al_U_gi_aria': _attrs(format(al(*U['gi_aria']))),
        'cards_html': format(''.join(gi_cards_with_ads(cards, lang, page))),
        'gi_ads_tpl': format(gi_ads_tpl(lang)),
        'pager': format(pager),
        'aria_label_e_ui_cat_aria': _av(format(e(ui('cat_aria')))),
        'archive_href': _av('/', format(e(archive_path(lang)))),
        'archive_icon': format(icon('archive', 'gd-cta-i is-arc')),
        'ui_gi_cta_archive': format(ui('gi_cta_archive')),
        'ui_foot_brand': format(ui('foot_brand', y=today.year)),
        'legal_footer': format(legal_footer(lang)),
        'icp_footer': format(icp_footer()),
        'gi_modal': format(gi_modal),
        'gi_filter_js': format(gi_filter_js),
        'consent_js': format(consent_js()),
    })


GUIDE_STUB_MARK = 'http-equiv="refresh"'  # redirect_stub 的标记：旧网址的跳转占位页不是真页
# 故意下线的指南写在这个文件里（一行一个 slug），构建不再把它们当成「掉出」：
# 删 md 前先在这里登记，否则验证不通过就停构建（2026-12-10 P1-4）。`_` 开头的文件不会被当成文章读。
GUIDE_RETIRED_FILE = ROOT / "content" / "guides" / "_retired.txt"


GUIDES_PUBLISHED = ROOT / "data" / "guides-published.json"


def published_guide_pages() -> dict[str, set[str]]:
    """已上线的指南：slug → 已发布成真页的语言（跳转占位页不算）。

    2026-12-23 起生成的 HTML 不再提交进仓库（CI 每次现建），上一轮发布了什么改记在
    data/guides-published.json（每次构建通过后随 data/ 一起回写）；没有这份清单时
    才按老办法扫目录里现有的指南产物。"""
    if GUIDES_PUBLISHED.exists():
        raw = json.loads(GUIDES_PUBLISHED.read_text(encoding="utf-8"))
        return {str(k): set(v) for k, v in raw.items()}
    out: dict[str, set[str]] = {}
    for lang, base in (("zh", GUIDES_DIR), ("en", GUIDES_DIR_EN)):
        if not base.is_dir():
            continue
        for d in sorted(base.iterdir()):
            if not d.is_dir() or d.name == "page":
                continue
            page = d / "index.html"
            if not page.exists():
                continue
            if GUIDE_STUB_MARK in page.read_text(encoding="utf-8", errors="replace"):
                continue
            out.setdefault(d.name, set()).add(lang)
    return out


def retired_guide_slugs() -> set[str]:
    if not GUIDE_RETIRED_FILE.exists():
        return set()
    return {line.strip() for line in GUIDE_RETIRED_FILE.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.lstrip().startswith("#")}


def guard_published_guides() -> None:
    """已发布的指南这次没生成 / 少了一版 → 停构建（2026-12-10 P1-4）。

    write_guide_pages 是先 rmtree 整个 guides/ 与 en/guides/ 再按 GUIDES 重写的：
    一篇指南的 date 写成 2026-12-1（或 verified 写错、标题/正文被清空、被标 draft），
    load_one 返回 None、这篇掉出 GUIDES，旧页就被删掉、新页不写——已收录的 URL 变 404，
    而构建全绿。现在在删之前拿「仓库里现有的产物」对一遍：
      · 已发布过的 slug 这次不在 GUIDES 里 → 失败
      · 已发布过的语言版这次不生成（英文丢掉、正文结构对不上被降级）→ 失败，
        除非作者自己把表单的「发布语言」改成了只中文 / 只英文
    真要让一篇下线，先把 slug 写进 content/guides/_retired.txt。
    """
    published = published_guide_pages()
    if not published:
        return
    retired = retired_guide_slugs()
    problems: list[tuple[str, str]] = []
    for slug, langs in sorted(published.items()):
        if slug in retired:
            continue
        guide = GUIDES.get(slug)
        if not guide:
            problems.append((slug, "这篇已经上线过，但这次没有生成（content/guides/" + slug +
                             ".md 的 date / verified 写错、标题或正文被清空、标了 draft，或文件被删）"))
            continue
        want = str(guide.get("lang") or "both")
        for lang in sorted(langs):
            if guide_in(slug, lang):
                continue
            if (lang == "en" and want == "zh") or (lang == "zh" and want == "en"):
                continue  # 作者自己把发布语言改成单语的，旧网址由跳转占位页接住
            if lang == "en":
                problems.append((slug, "英文版原来有、这次没生成（title_en / body_en 被清空，"
                                       "或英文小节结构和中文对不上被降级成只中文）"))
            else:
                problems.append((slug, "中文版原来有、这次没生成（标题或正文被清空？）"))
    if not problems:
        return
    for slug, why in problems:
        print(f"::error file=content/guides/{slug}.md::{slug}：{why}", file=sys.stderr)
    print(
        f"有 {len(problems)} 篇已上线的指南这次会变成 404 或缺一版，已停止构建（旧页面原样保留）："
        + ", ".join(s for s, _ in problems[:8]) + (" …" if len(problems) > 8 else "")
        + "——修好 content/guides 里那几篇的 front matter 后重新构建；真要下线就把它写进 content/guides/_retired.txt",
        file=sys.stderr,
    )
    raise SystemExit(1)


def write_guide_pages(deals: list[dict], en_map: dict, today) -> int:
    """重建 guides/ 与 en/guides/：先整目录删掉，再按 GUIDE_SLUGS 各写中英两份。

    目录根上的 `guides/index.html` 与 `en/guides/index.html` 是汇总页（2026-12-03），
    作为全部子指南的父级页面，和子页在同一步生成，不会出现「目录删了、入口没写回来」。
    """
    guard_published_guides()  # 删目录之前先确认没有已发布的指南掉出（2026-12-10 P1-4）
    for base in (GUIDES_DIR, GUIDES_DIR_EN):
        if base.exists():
            shutil.rmtree(base)
        base.mkdir(parents=True, exist_ok=True)
    # 传进来的除发布条目外还有本次整条暂停的条目（指南引用到时跳过），其中可能包含
    # 完全没有 id 的条目（hold_back_broken 对空 id 也按暂停处理）：跳过没有 id 的，
    # 否则 d["id"] 直接 KeyError 停全站（2026-12-07 补漏）。
    # 同 id 时**先出现的优先**（2026-12-07 低危批 #1）：deal 列表按「已发布 → 只中文 → 本次暂停」
    # 排列，暂停的重复条目只会出现在最后，用 setdefault 才不会把在架那条覆盖成暂停条目的
    # 名称 / 额度（指南引用处曾因此显示错名称）。
    deals_by_id: dict[str, dict] = {}
    for d in deals:
        did = d.get("id")
        if did:
            deals_by_id.setdefault(did, d)
    count = 0
    for slug in GUIDE_SLUGS:
        guide = GUIDES.get(slug)
        if not guide:
            raise SystemExit(f"GUIDE_SLUGS 里的 {slug} 在 content/guides 中找不到")
        render = render_prose_guide_page  # 全部指南同一套文章式版式（2026-12-07）
        for lang, base in (("zh", GUIDES_DIR), ("en", GUIDES_DIR_EN)):
            if not guide_in(slug, lang):
                continue
            out = base / slug / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            emit_page(out, finalize_model(render(guide, deals_by_id, en_map, today, lang)))
            count += 1
    # 改了发布语言后旧网址不再生成：给缺的那一版写跳转占位页（2026-12-08 #6）。
    # 例：指南改成「只中文」后 /en/guides/<slug>/ 原本直接 404，旧链接（可能已被收录 / 分享过）断掉；
    # 现在改成 meta refresh + canonical 指向还在的那一版，正文里一句人话链接。
    # 占位页 noindex、不进 sitemap（和 d/ 的 data/redirects.json 同一套 redirect_stub）。
    for slug in GUIDE_SLUGS:
        if slug not in GUIDES:
            continue
        have = [lang for lang in ("zh", "en") if guide_in(slug, lang)]
        if not have:
            continue
        target = guide_url(slug, have[0])  # zh 优先：两版都在时不会走到这里
        for lang, base in (("zh", GUIDES_DIR), ("en", GUIDES_DIR_EN)):
            if lang in have:
                continue
            out = base / slug / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(redirect_stub(target, lang), encoding="utf-8")
    # 本次发布的指南清单：下次构建 guard_published_guides() 的基线（见 published_guide_pages）
    GUIDES_PUBLISHED.write_text(json.dumps(
        {slug: [lang for lang in ("zh", "en") if guide_in(slug, lang)]
         for slug in GUIDE_SLUGS if slug in GUIDES and any(guide_in(slug, lang) for lang in ("zh", "en"))},
        ensure_ascii=False, indent=1, sort_keys=True,
    ) + "\n", encoding="utf-8")
    # 指南汇总页：/guides/ 与 /en/guides/（各一份，最后写，保证子页已在）
    for lang, base in (("zh", GUIDES_DIR), ("en", GUIDES_DIR_EN)):
        emit_page(base / "index.html", finalize_model(render_guides_index_page(today, lang, deals_by_id)))
        # 第 2 页起：guides/page/<n>/（2026-12-05 每页 8 条）
        for n in range(2, gi_total_pages(lang) + 1):
            out = base / "page" / str(n) / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            emit_page(out, finalize_model(render_guides_index_page(today, lang, deals_by_id, page=n)))
    return count


# ------------------------------------------------- 归档列表页 /archive/ 与 /en/archive/
# 全部已结束条目一页列完（按截止时间倒序），给首页归档区、分类页「查看归档」
# 以及「已结束活动档案」这类搜索一个真正的落地页，而不是只回首页锚点。
# 版式与分类页完全一致：同一个 .dp/.cat 壳、同一套 style.min.css + detail.min.css、
# 同一种不可展开的 cat-list / cat-card（点卡片直接进 /d/<id>/ 详情页）。
def render_archive_page(archived: list[dict], en_map: dict, today, lang: str,
                        live_slugs: set[str] | None = None) -> str:
    """归档列表页（单语）：面包屑 + 标题导语 + 全量 cat-card 列表 + 分类导航。"""
    set_lang(lang)
    is_en = lang == "en"
    pick = 1 if is_en else 0
    n = len(archived)
    seo_title = list_title(U["archive_title"][pick], is_en, add_suffix=True)
    h1 = U["archive_h1"][pick]
    lead = U["archive_lead"][pick].format(n=n)
    desc = fit_description(U["archive_desc"][pick])

    site_name = "CLMOW" if is_en else "CLMOW"
    home = "/en/" if is_en else "/"
    canon = archive_url(lang)
    other_lang = "zh" if is_en else "en"
    switch_href = "/" + archive_path(other_lang)
    switch_lang = "zh-CN" if is_en else "en"
    switch_aria = ui("archive_switch_aria_zh") if is_en else ui("archive_switch_aria")
    og_image = OG_IMAGE_EN if is_en else OG_IMAGE
    og_locale = "en_US" if is_en else "zh_CN"
    og_locale_alt = "zh_CN" if is_en else "en_US"

    lastmod = max(
        (lastmod_of(d, today.isoformat()) for d in archived),
        default=today.isoformat(),
    )

    # 与 /category/<slug>/ 同一种列表：不可展开的 cat-card，整张卡片是直达详情页的链接。
    rows = "".join(
        cat_row(d, en_map.get(d["id"], {}), lang, today, ended_label=True) for d in archived
    )
    if not rows:
        rows = f'<li class="cat-empty">{ui("cat_empty")}</li>'

    chips = []
    for slug, meta in CAT_META.items():
        if slug not in CAT_PAGE_SLUGS:  # crypto 分类页 2026-12-13 已删，别再链过去
            continue
        if live_slugs is not None and slug not in live_slugs:
            continue
        label = CAT_EN.get(slug, (meta["label"], ""))[0] if is_en else meta["label"]
        chips.append(
            f'<a class="cat-chip" href="/{e(cat_path(slug, lang))}">'
            f'{icon(CAT_ICON.get(slug, "software"), "cat-chip-i")}<span>{e(label)}</span></a>'
        )

    items = []
    for i, deal in enumerate(archived, start=1):
        en = en_map.get(deal["id"], {})
        name = (en.get("title") or deal.get("title", "")) if is_en else deal.get("title", "")
        _, name = title_parts(name)
        items.append(
            {"@type": "ListItem", "position": i, "name": name, "url": deal_url(deal["id"], lang)}
        )

    ld = ld_json(
        [
            {
                "@context": "https://schema.org",
                "@type": "CollectionPage",
                "@id": canon + "#webpage",
                "url": canon,
                "name": seo_title,
                "description": desc,
                "inLanguage": "en" if is_en else "zh-CN",
                "isPartOf": {"@type": "WebSite", "@id": SITE_WEB_ID},
                "breadcrumb": {"@id": canon + "#breadcrumb"},
                "mainEntity": {"@id": canon + "#itemlist"},
                "dateModified": lastmod,
            },
            {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "@id": canon + "#breadcrumb",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": ui("dp_crumb_home"),
                        "item": SITE_URL + ("en/" if is_en else ""),
                    },
                    {"@type": "ListItem", "position": 2, "name": h1, "item": canon},
                ],
            },
            {
                "@context": "https://schema.org",
                "@type": "ItemList",
                "@id": canon + "#itemlist",
                "name": h1,
                "numberOfItems": n,
                "itemListElement": items,
            },
        ],
        indent=2,
    )

    return f"""<!DOCTYPE html>
<html lang="{'en' if is_en else 'zh-CN'}" data-lang="{'en' if is_en else 'zh'}" data-today="{today.isoformat()}" data-consent-required="{CONSENT_REQUIRED}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content">
{security_meta()}
<title>{e(seo_title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="{site_name}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#FAF4EC">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="{HREFLANG_ZH}" href="{archive_url('zh')}">
<link rel="alternate" hreflang="en" href="{archive_url('en')}">
<link rel="alternate" hreflang="x-default" href="{archive_url('en')}">

<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_WEB_NAME}">
<meta property="og:locale" content="{og_locale}">
<meta property="og:locale:alternate" content="{og_locale_alt}">
<meta property="og:title" content="{e(seo_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og_image}?v={OG_IMAGE_VER}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:alt" content="{e(h1)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(seo_title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{og_image}?v={OG_IMAGE_VER}">
<meta name="twitter:image:alt" content="{e(seo_title)}">

<link rel="icon" href="/favicon.ico?v=2" sizes="any">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16x16.png?v=2">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32x32.png?v=2">
<link rel="icon" type="image/png" sizes="48x48" href="/assets/favicon-48x48.png?v=2">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png?v=2">
<link rel="manifest" href="/manifest.webmanifest?v=2">
<link rel="stylesheet" href="/assets/css/style.min.css?v={asset_ver('assets/css/style.min.css')}">
<link rel="stylesheet" href="/assets/css/detail.min.css?v={asset_ver('assets/css/detail.min.css')}">
{consent_css_link()}
<meta name="dh-votes-base" content="{SUBMIT_ENDPOINT}">

<script type="application/ld+json">
{ld}
</script>
{adsense_head()}
</head>
<body class="dp cat">

{sprite_svg(CAT_PAGE_ICONS)}

<header class="topbar">
  <div class="shell topbar-in">
    <a class="brand" href="{home}" {al(*U['brand_aria'])}>
      <picture class="brand-pic">
        <source srcset="/assets/brand/wordmark-8544e783.webp" type="image/webp">
        <img class="brand-logo" src="/assets/brand/wordmark-2fb5d7b5.png" alt="CLMOW"
             width="333" height="156" decoding="async">
      </picture>
    </a>
    <div class="dp-top">
      {top_tg_html()}{dp_guides_pill()}
    </div>
  </div>
</header>
{dp_float_html(switch_href, switch_lang, switch_aria)}

<main id="top">
  <div class="shell dp-wrap">
    <nav class="dp-crumbs" {al(*U['dp_crumb_aria'])}>
      <a href="{home}">{ui('dp_crumb_home')}</a>
      <span class="dp-sep" aria-hidden="true">/</span>
      <span class="dp-cur">{e(h1)}</span>
    </nav>

    <header class="cat-head">
      <h1 class="cat-h1"><span class="cat-h1-i" aria-hidden="true">{icon('archive')}</span>{e(h1)}</h1>
      <p class="cat-meta"><span class="cat-count">{ui('archive_count', n=n)}</span>
        <span class="cat-dot" aria-hidden="true">·</span>
        <span class="cat-sortnote">{ui('archive_sort_note')}</span></p>
      <p class="cat-lead">{e(lead)}</p>
    </header>

    <ul class="cat-list">
      {rows}
    </ul>

    <nav class="cat-switch" aria-label="{e(ui('cat_aria'))}">
      <h2>{ui('cat_other')}</h2>
      <div class="cat-chips">{''.join(chips)}</div>
      <a class="cat-home" href="{home}">{ui('archive_home_link')}<span class="cta-arr" aria-hidden="true">→</span></a>
    </nav>
  </div>
</main>

<footer>
  <div class="shell foot-line">
    <span class="foot-brand">{ui('foot_brand', y=today.year)}</span>
    {legal_footer(lang)}
    {icp_footer()}
  </div>
</footer>

{DP_FAV_JS}
{consent_js()}
<script src="/assets/js/votes.min.js?v={asset_ver('assets/js/votes.min.js')}" defer></script>
</body>
</html>
"""


def write_archive_pages(deals: list[dict], en_map: dict, today) -> int:
    """重建 archive/ 与 en/archive/：全部已结束条目，按截止时间倒序（无截止日用收录时间）。"""
    archived = [d for d in deals if d.get("status") == "expired"]
    archived.sort(key=lambda d: (d.get("end") or d.get("added_at") or d.get("added") or ""), reverse=True)
    live_zh = {str(d.get("category") or "") for d in deals if d.get("status") != "expired"}
    count = 0
    for lang, base in (("zh", ARCHIVE_DIR), ("en", ARCHIVE_DIR_EN)):
        out = base / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(
            compact_html(render_archive_page(archived, en_map, today, lang, live_slugs=live_zh)),
            encoding="utf-8",
        )
        count += 1
    return count


# 英文页里的中文兜底扫描：CJK 汉字 + 日文假名 + 全角标点（英文页里一律不许出现）
_EN_CJK_RE = re.compile(
    r"[\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff"
    r"\uac00-\ud7af\u1100-\u11ff\u3130-\u318f\ua960-\ua97f\ud7b0-\ud7ff]"
)
_EN_FW_RE = re.compile(r"[\uff00-\uffef\u3000-\u303f]")


def _json_strings(node: object, path: str = "") -> list[tuple[str, str]]:
    """把一段 JSON-LD 里的所有字符串连同它的路径摊平，方便定位到具体字段。"""
    out: list[tuple[str, str]] = []
    if isinstance(node, dict):
        for key, value in node.items():
            out += _json_strings(value, f"{path}.{key}" if path else key)
    elif isinstance(node, list):
        for i, value in enumerate(node):
            out += _json_strings(value, f"{path}[{i}]")
    elif isinstance(node, str):
        out.append((path, node))
    return out


def check_en_pages(paths: list[Path]) -> None:
    """英文产物里不能再留中日文或全角标点：命中就列出位置并拒绝发布。

    deals_en.json 漏翻一个字段、或某条只写了中文的 risk / steps，/en/d/<id>/ 就会
    把中文原文直接漏到英文页上（上一轮 Hark 复查点名了 8 页）。JSON-LD 里的机构名
    （seller.name）和英文页里的「（ ）」这类全角标点也是同一类漏网，所以这里连
    ld+json 一起解析、按字段路径报错。
    唯一的白名单是语言切换徽标「中文」：那是给英文用户回中文站的入口，必须保留。
    """
    hits: list[str] = []
    for path in paths:
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")

        # 0) 搜索索引等 JSON 产物：按字段扫一遍（索引里的标题会直接出现在首页搜索弹窗）
        if path.suffix == ".json":
            try:
                parsed_json = json.loads(text)
            except json.JSONDecodeError:
                hits.append(f"{rel}：JSON 解析失败，无法检查语言残留")
                continue
            for field, value in _json_strings(parsed_json):
                for needle, kind in ((_EN_CJK_RE, "中文 / 日文 / 韩文"), (_EN_FW_RE, "全角标点")):
                    m = needle.search(value)
                    if m:
                        hits.append(f"{rel}：{field} 里有{kind}「{value[max(0, m.start() - 12): m.start() + 12]}」")
            continue

        # 1) JSON-LD：解析后逐字段扫（不可见，但结构化数据里出现中文同样算漏翻）
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, re.S):
            try:
                parsed = json.loads(block.replace("<\\/", "</"))
            except json.JSONDecodeError:
                continue
            for field, value in _json_strings(parsed):
                for needle, kind in ((_EN_CJK_RE, "中文 / 日文 / 韩文"), (_EN_FW_RE, "全角标点")):
                    m = needle.search(value)
                    if m:
                        hits.append(f"{rel}：JSON-LD {field} 里有{kind}「{value[max(0, m.start() - 12): m.start() + 12]}」")

        # 2) 可见正文：去掉注释 / script / svg / data-* 之后扫描
        body = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
        body = re.sub(r"<script\b.*?</script>|<svg\b.*?</svg>", " ", body, flags=re.S)
        body = re.sub(r"\sdata-[a-zA-Z0-9-]+=\"[^\"]*\"", " ", body)
        body = body.replace("中文", "")
        # 「官方活动链接」按钮里的网址不是待翻译文案：工行那类中文页面地址，按 Jun 的要求
        # 解码后显示成原字（不再是 %E7%89%A1… 乱码），网址里带汉字是链接本身的事实。
        # 只摘掉这一个按钮的文本，其余可见正文仍是零容忍。
        body = re.sub(r'<button class="[^"]*url-copy[^"]*"[^>]*>.*?</button>', " ", body, flags=re.S)
        # 页脚备案号是登记机关给定的专有名称（「萌ICP备20260970号」），中英页共用同一串，
        # 不能翻译也不能省略：和语言切换徽标一样按白名单剔掉，其余正文仍零容忍。
        body = body.replace(ICP_BEIAN_TEXT, "")
        for needle, kind in ((_EN_CJK_RE, "中文 / 日文 / 韩文"), (_EN_FW_RE, "全角标点")):
            last = -1
            for m in needle.finditer(body):
                if last >= 0 and m.start() < last + 30:  # 同一段连续命中只报一次
                    continue
                last = m.start()
                snippet = re.sub(r"\s+", " ", body[max(0, m.start() - 30): m.start() + 30]).strip()
                hits.append(f"{rel}：可见文字里有{kind}…{snippet}…")
    # 按（文件, 片段）去重：同一句在一页里出现多次只列一次（2026-12-06 第三轮复检 1.3）
    hits = list(dict.fromkeys(hits))
    if hits:
        print("英文页里还有中文 / 全角标点残留，已停止构建：", file=sys.stderr)
        for line in hits[:20]:
            print("  · " + line, file=sys.stderr)
        raise SystemExit(1)


def check_banned_words() -> None:
    """全部生成页（中英 HTML）与搜索索引里不能出现违禁词（BANNED_WORDS，现为「站长」）：命中即停站。"""
    skip = {".git", "build", "reports", "docs", "scripts", "content", "node_modules"}
    files = [
        p for p in ROOT.rglob("*.html")
        if not (set(p.relative_to(ROOT).parts[:-1]) & skip)
    ] + sorted((ROOT / "data").glob("search-index.*.json")) + sorted(DETAILS_DIR.glob("*.json")) \
        + sorted((ROOT / "data").glob("guides.*.json"))
    hits: list[str] = []
    for path in files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        for word in BANNED_WORDS:
            i = text.find(word)
            if i >= 0:
                snippet = re.sub(r"\s+", " ", text[max(0, i - 20): i + 20])
                hits.append(f"{path.relative_to(ROOT)}：「{word}」…{snippet}…")
    if hits:
        print("页面里出现违禁词，已停止构建：", file=sys.stderr)
        for line in hits[:20]:
            print("  · " + line, file=sys.stderr)
        raise SystemExit(1)


# ------------------------------------------- 中英数值 / 优惠码一致性（警告级）
_FX_CUR_PRE = r"(?:US\$|HK\$|NT\$|A\$|C\$|S\$|NZ\$|R\$|\$|£|€|¥|￥|₹|₩|₱|฿|(?:USD|GBP|EUR|JPY|CNY|RMB|AED|PLN|SGD|HKD|AUD|CAD|CHF|SEK|NOK|DKK|INR|KRW|TWD|THB|MYR|IDR|PHP|VND|BRL|MXN|TRY|ZAR|NZD|SAR|CZK|HUF|RON)\s?)"
_FX_NUM = r"(\d[\d,]*(?:\.\d+)?)\s?(万|千|亿|[kKmMB](?![A-Za-z]))?"
_FX_CUR_POST = r"\s?(?:円|日元|韩元|元|美元|英镑|欧元|港币|港元|新元|铢|兹罗提|比索|卢比|yen|yuan|baht|won|zł|€|dollars?|USD|GBP|EUR|JPY|CNY|AED|PLN|SGD|HKD|AUD|CAD|CHF|KRW|THB|PHP)(?![A-Za-z])"
_FX_AMT_PRE = re.compile(_FX_CUR_PRE + _FX_NUM + r"(?:\s?[-–~～至]\s?" + _FX_CUR_PRE + r"?" + _FX_NUM + r")?")
_FX_AMT_POST = re.compile(r"(?<![\d.,$£€¥])" + _FX_NUM + r"(?:\s?[-–~～]\s?" + _FX_NUM + r")?" + _FX_CUR_POST)
_FX_PCT_RE = re.compile(r"(\d+(?:\.\d+)?)\s?(?:%|percent)")
_FX_CN = {"一": 1, "二": 2, "两": 2, "三": 3, "四": 4, "五": 5, "六": 6, "七": 7, "八": 8, "九": 9}
_FX_ZHE_RE = re.compile(r"([1-9][0-9]?|[一二三四五六七八九]{1,2})(?:\.(\d))?折")
# 「4G」「2T」这种省略 B 的写法（中文 VPS 标题常见）也算流量 / 容量
_FX_DATA_RE = re.compile(r"(\d+(?:\.\d+)?)\s?(GB|MB|TB|G|T)(?![A-Za-z])", re.I)
_FX_CODE_ZH = re.compile(r"(?:优惠码|兑换码|邀请码|折扣码|推荐码|券码|码)\s?[:：「“\"'（(]?\s?([A-Za-z0-9][A-Za-z0-9_-]{3,})")
_FX_CODE_EN = re.compile(r"\b(?:promo code|coupon code|discount code|voucher code|invite code|referral code|code|coupon)\s?[:\"“'(]?\s?([A-Za-z0-9][A-Za-z0-9_-]{3,})")
_FX_MULT = {"万": 1e4, "千": 1e3, "亿": 1e8, "k": 1e3, "K": 1e3, "m": 1e6, "M": 1e6, "B": 1e9}


def _fx_num(raw: str | None, mult: str | None) -> str | None:
    if not raw:
        return None
    try:
        value = float(raw.replace(",", "")) * _FX_MULT.get(mult or "", 1)
    except ValueError:
        return None
    return "%g" % value


def _fx_zhe(m: re.Match) -> str:
    """「8折」「六五折」→ 折扣百分比（20、35），与英文的「20% off」对得上。"""
    whole, frac = m.group(1), m.group(2)
    if whole.isdigit():
        v = float(whole + ("." + frac if frac else "")) if len(whole) == 1 else float(whole) / 10
    else:
        v = _FX_CN[whole[0]] + (_FX_CN[whole[1]] / 10 if len(whole) > 1 else 0)
    return "%g" % round(100 - v * 10, 2)


def fact_tokens(text: object) -> tuple[set[str], set[str], set[str]]:
    """一段文字里的 (金额数值, 百分比, 流量)，都归一成可比较的字符串。"""
    text = str(text or "")
    amounts: set[str] = set()
    for rx in (_FX_AMT_PRE, _FX_AMT_POST):
        for m in rx.finditer(text):
            g = m.groups()
            for i in range(0, len(g), 2):
                v = _fx_num(g[i], g[i + 1])
                if v is not None:
                    amounts.add(v)
    pcts = {"%g" % float(m.group(1)) for m in _FX_PCT_RE.finditer(text)}
    pcts |= {_fx_zhe(m) for m in _FX_ZHE_RE.finditer(text)}
    data = {
        ("%g" % float(m.group(1))) + {"G": "GB", "T": "TB"}.get(m.group(2).upper(), m.group(2).upper())
        for m in _FX_DATA_RE.finditer(text)
    }
    return amounts, pcts, data


def promo_codes(text: object, lang: str) -> set[str]:
    """紧跟在「码 / code / coupon」后面的优惠码（英文只认带数字或全大写的，免得把普通词当码）。"""
    out: set[str] = set()
    for m in (_FX_CODE_ZH if lang == "zh" else _FX_CODE_EN).finditer(str(text or "")):
        code = m.group(1)
        if lang == "zh" or any(ch.isdigit() for ch in code) or (code.isupper() and len(code) >= 4):
            out.add(code)
    return out


def check_zh_en_facts(deals: list[dict], en_map: dict) -> list[str]:
    """中英数据一致性（警告级，不阻断构建）：标题 / 价值 / 亮点里的金额、百分比、流量与全条目的优惠码。

    规则（2026-12-03 审计 B-H1 起）：
      · 同一字段里中英两边各有对方没有的数（如中文邀请人 $200、英文 $100）；
      · 英文出现了中文整条（含正文 / 条件 / 步骤 / 风险）都找不到的数；
      · 中文写的优惠码英文没有，或英文写的优惠码中文没有。
    中文常把「≈$」折算、「8折」写法放进标题，英文常省略，所以只看上面三种「冲突」形态，
    单纯一边多写一个折算值不报。命中的条目要人工对照官方页面后改 deals_en.json。
    """
    fields = ("title", "value", "highlight", "content", "conditions", "steps", "risk")

    def joined(src: dict, fallback: dict) -> str:
        parts = []
        for key in fields:
            val = src.get(key) or fallback.get(key)
            parts.append(" ".join(map(str, val)) if isinstance(val, list) else str(val or ""))
        return " ".join(parts)

    out: list[str] = []
    for deal in deals:
        en = en_map.get(deal["id"]) or {}
        if not en:
            continue
        zh_all = joined(deal, {})
        en_all = joined(en, deal)
        zh_all_facts = fact_tokens(zh_all)
        for key in ("title", "value", "highlight"):
            if not en.get(key):
                continue
            zf, ef = fact_tokens(deal.get(key)), fact_tokens(en[key])
            for kind, a, b, whole in zip(("金额", "百分比", "流量"), zf, ef, zh_all_facts):
                en_only, zh_only = b - a, a - b
                if (en_only and zh_only) or {x for x in en_only if x not in whole}:
                    out.append(
                        f"{deal['id']} {key} {kind}：中文独有 {sorted(zh_only)} / 英文独有 {sorted(en_only)}"
                    )
        zc = {c for c in promo_codes(zh_all, "zh") if c.lower() not in en_all.lower()}
        ec = {c for c in promo_codes(en_all, "en") if c.lower() not in zh_all.lower()}
        if zc or ec:
            out.append(f"{deal['id']} 优惠码：中文独有 {sorted(zc)} / 英文独有 {sorted(ec)}")
    return out


_REQUIRED_FIELDS = ("id", "title", "url", "category", "cost", "regions", "content", "conditions", "risk", "source")


def deal_item_problems(deal: dict) -> list[str]:
    """单条数据的硬伤清单（hold_back_broken 与 validate 共用一套规则，2026-12-07 停站护栏批 #2/#14）。

    返回空列表＝这条没有会让渲染出错 / 输出坏页的问题。每一类都会被 hold_back_broken
    变成「本次暂停这一条」；validate 保留同样的规则做最后一道闸（幂等，不该再触发）。

    category 不在枚举里不能「写个好名字继续渲」：渲染处 CAT_EN.get(cat, (CAT_META[cat]["label"], …))
    的默认参数会被提前求值，CAT_META["notacat"] 直接 KeyError，所以只能整条暂停。
    """
    problems: list[str] = []
    for key in _REQUIRED_FIELDS:
        if not str(deal.get(key) or "").strip():
            problems.append(f"缺字段 {key}")
    for key in ("url", "source_url", "aff_url"):
        raw = str(deal.get(key) or "").strip()
        if raw and not safe_url(raw):
            problems.append(f"{key} 不是 http(s) 链接（{raw[:40]}）")
    if problem := date_range_problem(deal.get("start", ""), deal.get("end", "")):
        problems.append(problem)
    if deal.get("category") not in CAT_META:
        problems.append(f"category 不在枚举内（{deal.get('category')}）")
    if deal.get("cost") not in COST_CLASS:
        problems.append(f"cost 不在枚举内（{deal.get('cost')}）")
    plats = deal.get("platform_requirement")
    if plats is not None and not isinstance(plats, list):
        problems.append(f"platform_requirement 必须是数组（{plats!r}）")
    elif unknown := unknown_platforms(plats):
        problems.append(
            f"platform_requirement 含未定义平台 {unknown}（见 scripts/eligibility.py 的 PLATFORMS）"
        )
    # steps 必须是字符串数组：字符串会被逐字拆成一步一步（「第 / 一 / 步」），2026-12-07 #14
    steps = deal.get("steps")
    if steps not in (None, "", []) and not (
        isinstance(steps, list) and all(isinstance(x, str) for x in steps)
    ):
        problems.append(
            f"steps 必须是字符串数组（现在是 {type(steps).__name__}，字符串会被逐字拆成一步一步）"
        )
    return problems


def validate(deals: list[dict], en_map: dict) -> None:
    """构建前的数据体检：有硬伤就直接报错退出，宁愿不发布。

    2026-12-07 起单条数据问题先由 hold_back_broken 暂停这一条（不再一条坏数据停全站），
    这里保留同一套单条规则做「最后一道闸」：分流漏掉的问题仍然停站，宁可红也不发坏页。

    重点是把可注入 / 可跺页面的值挡在渲染之前：
      · url / source_url 必须是 http(s)（javascript: / data: 一律拒绝）
      · id 唯一、必填字段齐全
      · end / start 是 YYYY-MM-DD，且 end 不早于 start
      · category / cost 在枚举范围内、steps 是字符串数组
      · deals_en 里的 id 能在 deals 里找到（单向：允许英文翻译暂缺）
    """
    errors: list[str] = []
    seen: set[str] = set()
    for i, deal in enumerate(deals):
        tag = deal.get("id") or f"#{i}"
        for problem in deal_item_problems(deal):
            errors.append(f"{tag}: {problem}")
        if tag in seen:
            errors.append(f"{tag}: id 重复")
        seen.add(tag)
    all_ids = {str(x.get("id", "")) for x in json.loads(DATA.read_text(encoding="utf-8"))}
    for key in en_map:
        if key not in seen and key not in all_ids:  # 被 hold_back_broken 跳过的不算多出
            errors.append(f"deals_en: 多出未对应的 id {key}")
    # SECT_PIN 是手写的「这条归哪个小节」点名表。条目被删 / 并回旧 slug 后，点名会变成
    # 孤儿 key：那条优惠悄悄落回关键词判定的小节（2026-12-12 Hark 全审 blocker，TAROM 的
    # 新 slug 删了、点名还钉在它身上，站长点名的「免费流量」跑去了「会员与折扣」）。
    # 只提示不阻断：点名表是脚手架，少钉一条不该停全站。
    stale_pins = sorted(key for key in SECT_PIN if key not in all_ids)
    if stale_pins:
        print(
            f"  ! SECT_PIN 点名表里 {len(stale_pins)} 个 id 在 data/deals.json 里不存在"
            "（删 slug / 并回旧 slug 后没跟着改）："
            + ", ".join(stale_pins[:8]) + ("…" if len(stale_pins) > 8 else ""),
            file=sys.stderr,
        )
        for key in stale_pins[:10]:
            print(
                f"::warning file=scripts/build_site.py::SECT_PIN 点名的小节没人用：{key}"
                "（该 id 不在 data/deals.json 里，该条会按关键词自动归小节）",
                file=sys.stderr,
            )
    # 英文卡片的价值胶囊：手机端只有 109px，超过 18 个字符就被省略号截断。
    # 2026-12-08 #4：胶囊早就下线了，这两条不再停建——只提示（warning），免得一个长徽标把整站停更。
    warn: list[str] = []
    for deal in deals:
        if deal["id"] in _EN_HELD:  # 英文侧暂停的条目不出英文卡片
            continue
        # 已过期的条目不出首页卡片，且过期后卡面不再带「≈$」折算、胶囊回到原文长度——
        # 不跳过的话，到期那天的每日重建会因此整站停更（2026-12-08 zcode-weekend-glm54-100m）。
        if deal.get("status") == "expired":
            continue
        badge = value_badge(value_pair(deal, en_map.get(deal["id"], {}))[1], "en")
        if len(badge) > _EN_BADGE_BUDGET and deal.get("origin") != "phone":
            warn.append(
                f"{deal['id']}: 英文价值徽标 {len(badge)} 字符，超出手机端 {_EN_BADGE_BUDGET} 字符预算（{badge}）"
            )
    # 中英卡面「≈$」折算值必须同源一致（2026-12-06 H1：英文曾自己折算，同一条差出 20 倍）
    # 2026-12-08 #4：同样降为提示——差异需要人工核对，不该让每日重建整站停更。
    en_deals = [d for d in deals if d["id"] not in _EN_HELD]
    for line in check_value_estimates(en_deals, en_map):
        warn.append(f"中英 ≈$ 估值不一致 {line}")
    if warn:
        print(f"  ! 价值胶囊 / 中英估值提示 {len(warn)} 条（只提示，不停构建）：", file=sys.stderr)
        for line in warn[:12]:
            print("    · " + line, file=sys.stderr)
        for line in warn[:10]:
            print(f"::warning file=data/deals_en.json::价值胶囊 / 估值提示：{line}", file=sys.stderr)
        if len(warn) > 12:
            print(f"    · …其余 {len(warn) - 12} 条同类", file=sys.stderr)
    # 参与资格：Bank / eSIM 必填 geo_restriction（标定脚本每次都写），漏填不阻断构建，
    # 但要报出来——否则新条目会悄悄少掉详情页的「参与资格」区块（见 docs/eligibility-fields.md）
    missing_elig = [
        d["id"] for d in deals
        if d.get("category") in ("bank", "esim") and not d.get("geo_restriction")
    ]
    if missing_elig:
        print(
            f"  ! 参与资格字段未填 {len(missing_elig)} 条（Bank/eSIM 应全量标定）："
            + ", ".join(missing_elig[:8]) + ("…" if len(missing_elig) > 8 else ""),
            file=sys.stderr,
        )

    # 中英数值 / 优惠码一致性：启发式比对，误报难免，只警告不阻断（见 check_zh_en_facts）
    fact_warn = check_zh_en_facts(en_deals, en_map)
    if fact_warn:
        print(
            f"  ! 中英数值 / 优惠码可能不一致 {len(fact_warn)} 处（启发式，多为写法差异；请人工核对）：",
            file=sys.stderr,
        )
        for line in fact_warn[:12]:
            print("    · " + line, file=sys.stderr)
        if len(fact_warn) > 12:
            print(f"    · …其余 {len(fact_warn) - 12} 处用 --facts 打印全部", file=sys.stderr)
        if "--facts" in sys.argv:
            for line in fact_warn[12:]:
                print("    · " + line, file=sys.stderr)

    if errors:
        print("数据体检未通过，已停止构建：", file=sys.stderr)
        for line in errors[:40]:
            print("  · " + line, file=sys.stderr)
        raise SystemExit(1)


def check_descriptions(deals: list[dict], en_map: dict) -> tuple[list[str], list[str]]:
    """详情页 meta description 体检：按语言预算（中文 60–85、英文 120–156）、
    不以省略号收尾、括号引号成对。

    返回（中文不合格的 id, 只有英文不合格的 id），**不再停站**（2026-12-07 #6）：
    中文描述不合格的整条暂停；只有英文不合格的只暂停英文侧（走 zh_only 通道）。
    手机录入的条目（origin: phone）仍只提示——薄内容不该让整站停更（原口径保留）。

    描述是按数据拼出来的，新条目一多就可能又拼出半句；Hark 复查的那 303 条硬切
    就是靠这道体检钉住的，所以不合格的条目不发布，只是不再拖住其余 700 多条。
    """
    bad: list[tuple[str, str, str]] = []   # (lang, id, 说明)
    soft: list[str] = []
    _DESC_STATS.update({"sentence": 0, "clause": 0, "word": 0})
    for lang in ("zh", "en"):
        dmin, dmax = _DESC_LIMITS[lang]
        set_lang(lang)
        for deal in deals:
            if lang == "en" and deal["id"] in _EN_HELD:  # 英文侧暂停：不出英文详情页
                continue
            en = en_map.get(deal["id"], {}) if lang == "en" else {}
            pick = (
                (lambda key: en.get(key) or deal.get(key) or "")
                if lang == "en"
                else (lambda key: deal.get(key) or "")
            )
            desc = deal_meta_desc(deal, en, lang == "en")
            problems = []
            if not (dmin <= len(desc) <= dmax):
                problems.append(f"{len(desc)} 字（预算 {dmin}–{dmax}）")
            if desc.endswith("…"):
                problems.append("以省略号结尾")
            if desc[-1:] in "；：;:，,":
                problems.append("以分隔标点结尾")
            if not _desc_balanced(desc):
                problems.append("括号引号不成对")
            if problems:
                line = f"{lang} {deal['id']}：{'、'.join(problems)} → …{desc[-24:]}"
                # 手机录入的条目（content/deals，md_deals.py 标 origin: phone）只提示不阻断：
                # 一条写短了不该让整站停更，事后人工补长
                if deal.get("origin") == "phone":
                    soft.append(line)
                else:
                    bad.append((lang, deal["id"], line))
    set_lang("zh")
    _DESC_STATS.update({"sentence": 0, "clause": 0, "word": 0})
    if soft:
        print(f"  ! 手机录入条目的 meta description 不达标 {len(soft)} 页（不阻断，请补长内容 / 英文）：", file=sys.stderr)
        for line in soft[:20]:
            print("    · " + line, file=sys.stderr)
    if bad:
        print(
            f"  ! meta description 不达标 {len(bad)} 页：合格条目照常发布，不达标的那几条本次暂停不发布：",
            file=sys.stderr,
        )
        for _, _, line in bad[:20]:
            print("    · " + line, file=sys.stderr)
        if len(bad) > 20:
            print(f"    · …其余 {len(bad) - 20} 页同样本次暂停", file=sys.stderr)
    bad_zh = list(dict.fromkeys(did for lang, did, _ in bad if lang == "zh"))
    bad_en = [did for lang, did, _ in bad if lang == "en" and did not in bad_zh]
    return bad_zh, list(dict.fromkeys(bad_en))


_META_DESC_RE = re.compile(r'<meta name="description" content="([^"]*)"')


def check_page_descriptions() -> None:
    """详情页以外的页面也过一遍 meta description 体检（2026-12-03 起）。

    详情页由 check_descriptions() 在渲染前按数据全量校验（中文 60–85 字、英文 120–156 字）；这里扫产物里的
    首页、分类页、指南页、指南汇总页、归档页与合规页：不超过 156 字、不以省略号或分隔标点收尾、
    括号引号成对。这些页面的文案是手写的，下限不强求（短于 120 字只提示，不阻断；
    中文指南描述实际约 65–85 字，所以中文指南页每次都会出这条提示，属预期，不是错误）。
    """
    pages = [OUT, EN_OUT, ARCHIVE_DIR / "index.html", ARCHIVE_DIR_EN / "index.html",
             GUIDES_DIR / "index.html", GUIDES_DIR_EN / "index.html"]
    pages += sorted(CATEGORY_DIR.glob("*/index.html")) + sorted(CATEGORY_DIR_EN.glob("*/index.html"))
    pages += [GUIDES_DIR / s / "index.html" for s in GUIDE_SLUGS if guide_has_zh(s)]
    pages += [GUIDES_DIR_EN / s / "index.html" for s in GUIDE_SLUGS if guide_has_en(s)]
    pages += [ROOT / k / "index.html" for k in LEGAL_PAGES]
    pages += [ROOT / "en" / k / "index.html" for k in LEGAL_PAGES]
    pages += [ROOT / "links" / "index.html", ROOT / "en" / "links" / "index.html"]
    bad: list[str] = []
    short: list[str] = []
    for page in pages:
        if not page.exists():
            continue
        m = _META_DESC_RE.search(page.read_text(encoding="utf-8"))
        rel = page.relative_to(ROOT).as_posix()
        if not m:
            bad.append(f"{rel}：缺 meta description")
            continue
        desc = html.unescape(m.group(1))
        problems = []
        if len(desc) > _DESC_MAX:
            problems.append(f"{len(desc)} 字（上限 {_DESC_MAX}）")
        if desc.endswith("…"):
            problems.append("以省略号结尾")
        if desc[-1:] in "；：;:，,":
            problems.append("以分隔标点结尾")
        if not _desc_balanced(desc):
            problems.append("括号引号不成对")
        if problems:
            bad.append(f"{rel}：{'、'.join(problems)}")
        elif len(desc) < _DESC_MIN:
            short.append(f"{rel}（{len(desc)}）")
    if short:
        print(f"  ! meta description 短于 {_DESC_MIN} 字（手写文案，仅提示）：" + "、".join(short), file=sys.stderr)
    if bad:
        print(f"页面 meta description 体检未通过（{len(bad)} 页），已停止构建：", file=sys.stderr)
        for line in bad[:20]:
            print("  · " + line, file=sys.stderr)
        raise SystemExit(1)


# ------------------------------------------------ 原子构建（staging → 全量校验 → 换入）
# 2026-12-06：以前直接往站点根目录写，校验（英文冒烟 / JSON-LD / sitemap）在页面写完之后才跑，
# 一旦某一步失败就留下「一半新、一半旧」的产物。现在先把整棵树复制到 build/stage/ 里构建，
# 子进程退出码为 0（全部校验通过）才把生成的产物换回根目录；失败时线上产物一个字节都不动。
_STAGE_DIR = ROOT / "build" / "stage"
_STAGE_DIRS = (
    "d", "en", "category", "archive", "guides",
    "about", "privacy", "disclosure", "links", "i", "data/details", "assets/fav",
)
_STAGE_FILES = (
    "index.html", "404.html",
    "assets/css/style.min.css", "assets/css/detail.min.css", "assets/css/consent.min.css",
    "assets/css/esim-qr.min.css", "assets/css/gd-toc.min.css",
    "assets/js/app.min.js", "assets/js/copy.min.js", "assets/js/votes.min.js",
    "assets/js/jump.min.js", "assets/js/consent.min.js",
    "assets/js/qrcode.min.js", "assets/js/esim-qr.min.js",
    "data/search-index.zh.json", "data/search-index.en.json",
    "data/deal-ids.json", "data/meta.json",
    "data/guides.zh.json", "data/guides.en.json", "data/deals.json", "data/guides-published.json",
)


def _swap_outputs(stage: Path) -> None:
    """把 staging 里的生成产物换到站点根目录（逐路径 rename，同盘原子）。"""
    backup = ROOT / "build" / "swap-backup"
    if backup.exists():
        shutil.rmtree(backup)
    backup.mkdir(parents=True, exist_ok=True)

    def replace_dir(rel: str) -> None:
        src, dst = stage / rel, ROOT / rel
        if not src.is_dir():
            return
        if dst.exists():
            held = backup / rel
            held.parent.mkdir(parents=True, exist_ok=True)
            os.replace(dst, held)
        dst.parent.mkdir(parents=True, exist_ok=True)
        os.replace(src, dst)

    def replace_file(rel: str) -> None:
        src, dst = stage / rel, ROOT / rel
        if not src.is_file():
            return
        dst.parent.mkdir(parents=True, exist_ok=True)
        os.replace(src, dst)

    for rel in _STAGE_DIRS:
        replace_dir(rel)
    for rel in _STAGE_FILES:
        replace_file(rel)

    # sitemap：索引 + 分片；staging 里没再写的旧分片一并删掉
    new_maps = {p.name for p in stage.glob("sitemap*.xml") if p.is_file()}
    for name in sorted(new_maps):
        replace_file(name)
    for old in ROOT.glob("sitemap-*.xml"):
        if old.name not in new_maps:
            old.unlink()

    shutil.rmtree(backup, ignore_errors=True)


def staged_build() -> int:
    """在 ROOT/build/stage 里跑一次完整构建；全部通过才换入，否则原样保留线上产物。

    同一目录同时跑两次构建会互删 stage / 备份，用 build/build.lock 互斥（2026-12-06 审计）。"""
    import fcntl
    (ROOT / "build").mkdir(parents=True, exist_ok=True)
    lock = open(ROOT / "build" / "build.lock", "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        print("另一个构建正在这个目录里跑，请等它结束再构建", file=sys.stderr)
        return 1
    try:
        return _staged_build_locked()
    finally:
        fcntl.flock(lock, fcntl.LOCK_UN)
        lock.close()


def _staged_build_locked() -> int:
    if _STAGE_DIR.exists():
        shutil.rmtree(_STAGE_DIR)
    _STAGE_DIR.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(
        ROOT, _STAGE_DIR,
        ignore=shutil.ignore_patterns(".git", "build", "reports", "__pycache__", "*.pyc", "tmp",
                                      "node_modules", "dist", ".astro"),
    )
    # node_modules 不拷进 staging：render_astro_pages() 从 CLMOW_SRC_ROOT 软链过去
    env = dict(os.environ, BRICKSUB_BUILD_STAGE="1", CLMOW_SRC_ROOT=str(ROOT))
    proc = subprocess.run(
        [sys.executable, str(_STAGE_DIR / "scripts" / "build_site.py"), *sys.argv[1:]],
        cwd=_STAGE_DIR, env=env,
    )
    if proc.returncode != 0:
        print("构建失败：站点产物保持原样（staging 未换入，可用 build/stage 排查）", file=sys.stderr)
        return proc.returncode or 1
    _swap_outputs(_STAGE_DIR)
    shutil.rmtree(_STAGE_DIR, ignore_errors=True)
    print("构建通过：staging 产物已换入站点根目录")
    return 0


_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{2,63}$")  # 与 md_deals.py 同一规则（2026-12-06 第三轮复检 3.4）
# value（卡面价值徽标）与 brand_en（英文品牌名）同样会渲染进英文产物：value_pair 缺值回退中文 value，
# brand_name / search_brand_en 直接把 brand_en 写进英文页与英文搜索索引，所以一并纳入检查名单
# （2026-12-07 第四轮复检：漏了这两个字段，英文 value / brand_en 写中文仍然整站停构建）。
# brand_en 只存在于 deals_en.json（中文数据无同名字段），因此只参与下面的「混了中文」检查。
_EN_KEYS = ("title", "brand_en", "highlight", "content", "conditions", "risk", "regions", "source", "steps", "value")

# 只暂停英文侧的条目 id（hold_back_broken 填）：中文详情页照出、英文 /en/d/<id>/ 只写跳转占位，
# 英文首页 / 分类 / 归档 / 搜索索引 / 投票清单 / sitemap 英文 URL 都不列；英文指南跳过这一行。
_EN_HELD: set[str] = set()

# 整条暂停的条目 id（数据硬伤 / 描述不合格，hold_back_broken 填）：中英都不出，
# 首页 / 分类 / 归档 / 搜索索引 / 投票清单 / sitemap 都不列，指南里引用到也跳过（2026-12-07 #2/#6）。
_HELD_IDS: set[str] = set()


def _deal_paused(deal_id: str, is_en: bool) -> bool:
    """这条在本次构建里是否不渲染：整条暂停（_HELD_IDS）中英都跳，英文侧暂停（_EN_HELD）只跳英文。"""
    return deal_id in _HELD_IDS or (is_en and deal_id in _EN_HELD)


def _en_text(value: object) -> str:
    if isinstance(value, (list, tuple)):
        return " ".join(_en_text(v) for v in value)
    if isinstance(value, dict):
        return " ".join(_en_text(v) for v in value.values())
    return str(value or "")


def hold_back_broken(deals: list[dict], en_map: dict) -> tuple[list[dict], list[dict], list[tuple[dict, str]]]:
    """返回（可完整发布的条目, 只发布中文侧的条目, 本次整条暂停的条目及原因）；数据文件不动。

    单条数据有问题就只暂停这一条，不再让整站停更（2026-12-07 停站护栏批 #2）：
    · id 不合规（会被当目录名 / URL）→ 整条暂停，中英都不出；
    · id 重复 → 只暂停后出现的那一条（先入库的留着，每天谁留谁走不会漂移）；
    · 缺必填字段 / url 非 http(s) / 日期格式错或 end 早于 start / category、cost 不在枚举 / steps 不是数组
      → 整条暂停（category 错会在渲染时 KeyError，hold 是唯一安全解）；
    · 缺英文翻译 / 英文缺字段（只在中文同字段有内容时才要求）/ 英文字段里混了中文或全角标点 /
      deals_en 这条不是对象 → 只暂停英文侧：中文详情页与中文 sitemap URL 照出，英文侧不出
      （2026-12-06 第三轮复检 1.2 / 1.3；2026-12-07 #5）。"""
    keep, zh_only, held, en_held = [], [], [], []
    _EN_HELD.clear()
    _HELD_IDS.clear()
    seen_ids: set[str] = set()
    for deal in deals:
        did = str(deal.get("id", ""))
        if not _ID_RE.match(did):
            held.append((deal, "id 只能用小写字母、数字、连字符，3–64 个字符"))
            _HELD_IDS.add(did)
            continue
        if did in seen_ids:
            # 同一个 id 已经有一条能发布的了：不能再把这个 id 放进 _HELD_IDS，否则保留的那条也会被藏起来
            held.append((deal, "id 重复（保留先出现的那一条，这一条本次暂停）"))
            continue
        seen_ids.add(did)
        problems = deal_item_problems(deal)
        if problems:
            held.append((deal, "；".join(problems)))
            _HELD_IDS.add(did)
            continue
        if deal.get("lang") == "zh":
            # 发布语言选了「只中文」（content/deals 表单，2026-12-07）：只出中文详情页，英文侧不出、不进英文列表 / sitemap
            _EN_HELD.add(did)
            zh_only.append(deal)
            continue
        en = en_map.get(did)
        reason = ""
        if en is None:
            reason = "缺英文翻译（deals_en.json）"
        elif not isinstance(en, dict):
            # 写成字符串 / 数组的翻译（2026-12-07 #5）：当缺翻译处理，不让 .get 裸 AttributeError 停站
            reason = f"deals_en.json 里这条不是 {{字段: 值}} 对象（{type(en).__name__}）"
        else:
            gaps = [k for k in _EN_KEYS if deal.get(k) and not en.get(k)]
            mixed = [
                k for k in _EN_KEYS
                if en.get(k) and (_EN_CJK_RE.search(_en_text(en[k])) or _EN_FW_RE.search(_en_text(en[k])))
            ]
            if gaps:
                reason = f"英文缺 {', '.join(gaps)}"
            elif mixed:
                reason = f"英文 {', '.join(mixed)} 里有中文 / 全角标点"
        if reason:
            en_held.append(f"{did}：{reason}")
            _EN_HELD.add(did)
            zh_only.append(deal)
            continue
        keep.append(deal)
    if held:
        print(f"  ! 本次整条暂停 {len(held)} 条（中英都不出，修好后下次构建自动恢复）：", file=sys.stderr)
        for deal, reason in held:
            did = str(deal.get("id") or "（无 id）")
            print(f"    · {did}：{reason}", file=sys.stderr)
            # Actions 注解：暂停以前只打普通日志，CI 全绿、没人看得见（2026-12-07 审计 N-P1-B）
            # 措辞要说实话：「页面不下线更新」是旧的错口径——整条暂停的条目这次不生成详情页，
            # 线上原来的 /d/<id>/ 会在本次发布的产物里消失变成 404（2026-12-07 低危批 #3）。
            print(f"::warning file=data/deals.json::条目 {did} 本次暂停（中英都不出，详情页不再生成）：{reason}",
                  file=sys.stderr)
    if en_held:
        print(f"  ! 本次只发布中文详情页、暂停英文侧 {len(en_held)} 条（补齐英文后下次构建自动恢复）：", file=sys.stderr)
        for line in en_held:
            print("    · " + line, file=sys.stderr)
            did, _, reason = line.partition("：")
            print(f"::warning file=data/deals_en.json::条目 {did} 英文侧本次暂停（中文页照常在架）：{reason}",
                  file=sys.stderr)
    return keep, zh_only, held


def check_hold_limit(held: list, total: int) -> None:
    """熔断：一次构建要整条暂停的条目 >20 条或 >10% 就停站（2026-12-07 #2）。

    单条坏数据可以只暂停这一条，但一类系统性坏数据（比如某次同步把 category 全写坏）
    如果也按「暂停」处理，站点会以 EXIT=0 发一个几乎空的首页——比停站更隐蔽。
    阈值很小（当前 798 条里 20 条），正常零星的录入错误远远碰不到。
    """
    if len(held) > 20 or len(held) > 0.10 * total:
        print(
            f"数据体检未通过：本次要暂停 {len(held)} 条 / 共 {total} 条（阈值：>20 条或 >10%），"
            "疑似系统性坏数据，已停止构建（不发布残缺站）。暂停清单见上，修好后重新构建。",
            file=sys.stderr,
        )
        raise SystemExit(1)


def _write_hold_summary(held: list, en_held: set[str], published: int) -> None:
    """把本次暂停清单写进 Actions 的 Job Summary。

    一个 step 的 ::warning 注解只显示前 10 条，暂停多起来（熔断阈值是 20 条）就会看不全；
    Summary 没有条数限制，也留下一份当次构建的持久记录（2026-12-07 审计 N-P1-B）。
    不在 Actions 里跑（没有 $GITHUB_STEP_SUMMARY）就什么也不做。
    """
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if not path:
        return
    try:
        with open(path, "a", encoding="utf-8") as fh:
            fh.write(f"## 本次构建暂停 {len(held)} 条 · 只暂停英文侧 {len(en_held)} 条\n\n")
            for deal, reason in held:
                fh.write(f"- **{deal.get('id') or '（无 id）'}**（中英都不出）：{reason}\n")
            for did in sorted(en_held):
                fh.write(f"- `{did}`（英文侧暂停，中文页照常在架）\n")
            fh.write(f"\n本次发布 {published} 条；修好数据后下次构建自动恢复。\n")
    except OSError:
        pass


def main() -> None:
    if os.environ.get("BRICKSUB_BUILD_STAGE") != "1":
        raise SystemExit(staged_build())
    # 静态资源先压好再排版页面：模板里的 ?v= 要取到刚写出来的 style.min.css /
    # detail.min.css / app.min.js 的内容哈希，才谈得上「改一处就换一次缓存」。
    build_assets()
    raw_deals = json.loads(DATA.read_text(encoding="utf-8"))
    if not isinstance(raw_deals, list):
        raise SystemExit("data/deals.json 顶层必须是条目数组")
    # 载入就把「不是 {字段: 值} 对象」的条目摘出来（2026-12-07 低危批 #2）：
    # compute_status 在暂停步骤之前跑，一条字符串 / null 混进来就是整站停构建。
    # 摘出来的条目只提示、不进发布流程；回写数据文件时仍按原样带上，不静默删掉数据。
    deals = [item for item in raw_deals if isinstance(item, dict)]
    junk = [item for item in raw_deals if not isinstance(item, dict)]
    if junk:
        print(
            f"  ! data/deals.json 混进 {len(junk)} 条不是 {{字段: 值}} 对象的条目，本次忽略："
            + ", ".join(repr(item)[:40] for item in junk[:8])
            + (" …" if len(junk) > 8 else ""),
            file=sys.stderr,
        )
        for item in junk[:8]:
            print(f"::warning file=data/deals.json::非对象条目本次忽略（请修掉）：{repr(item)[:80]}", file=sys.stderr)
    meta = json.loads(META.read_text(encoding="utf-8")) if META.exists() else {}
    today = today_local()

    for deal in deals:
        deal["status"] = compute_status(deal, today)

    # 单条数据有问题只暂停这一条，不拖停整站（2026-12-07 停站护栏批）：
    # 数据硬伤（枚举 / 必填 / 日期 / 外链协议 / steps 类型）与描述不合格 → 整条暂停（中英都不出）；
    # 英文翻译缺失 / 缺字段 / 混中文 → 只暂停英文侧，中文详情页照出（zh_only）。
    # deals 只放中英都能发布的条目：首页 / 分类 / 归档 / 搜索索引 / 投票清单都只列它们。
    all_deals = raw_deals  # 回写数据文件时用全量（含本次跳过的与非对象条目），跳过的条目不能被删
    # deals_en.json 里没有对应条目的 id（翻译文件里的孤儿键）：剔除 + 警告，不当作停站条件（#2）。
    # 旧口径下它是 validate 的硬错误——一条孤立的键就足以让整站停更。
    en_map = load_en()
    known_ids = {str(d.get("id")) for d in deals}
    extra_en = [str(k) for k in en_map if str(k) not in known_ids]
    if extra_en:
        print(
            f"  ! data/deals_en.json 多出 {len(extra_en)} 个没有对应条目的 id，按无效翻译剔除（不影响发布）："
            + ", ".join(extra_en[:8]) + (" …" if len(extra_en) > 8 else ""),
            file=sys.stderr,
        )
        for key in extra_en:
            en_map.pop(key, None)
    deals, zh_only, held = hold_back_broken(deals, en_map)

    # 描述体检：不达标的那几条本次暂停（中文不合格整条停；只有英文不合格只停英文侧），不再停站
    bad_desc_zh, bad_desc_en = check_descriptions(deals + zh_only, en_map)
    if bad_desc_en:
        moved = [d for d in deals if d["id"] in bad_desc_en]
        deals = [d for d in deals if d["id"] not in bad_desc_en]
        for deal in moved:
            zh_only.append(deal)
            _EN_HELD.add(deal["id"])
            print(f"::warning file=data/deals_en.json::条目 {deal['id']} 英文侧本次暂停（中文页照常在架）：英文 meta description 不合格",
                  file=sys.stderr)
    if bad_desc_zh:
        moved = [d for d in deals + zh_only if d["id"] in bad_desc_zh]
        deals = [d for d in deals if d["id"] not in bad_desc_zh]
        zh_only = [d for d in zh_only if d["id"] not in bad_desc_zh]
        for deal in moved:
            held.append((deal, "meta description 不合格（见上）"))
            _HELD_IDS.add(deal["id"])
            print(f"::warning file=data/deals.json::条目 {deal['id']} 本次暂停（中英都不出）：中文 meta description 不合格",
                  file=sys.stderr)

    # 熔断：一次构建暂停太多条（>20 条或 >10%）多半是系统性坏数据，
    # 宁可停站让人看见，也不要以 EXIT=0 发布一个几乎空的首页（比停站更隐蔽）
    check_hold_limit(held, len(raw_deals))
    if held:
        print(f"  · 本次整条暂停 {len(held)} 条：" + ", ".join(str(d.get("id") or "?") for d, _ in held[:12])
              + (" …" if len(held) > 12 else ""))
    _write_hold_summary(held, _EN_HELD, len(deals) + len(zh_only))
    print(f"  发布 {len(deals) + len(zh_only)} 条（其中只中文 {len(zh_only)}）· 整条暂停 {len(held)} 条")

    # 数据体检（最后一道闸）：分流后仍存在的硬伤直接拒绝构建；单条问题在 hold_back_broken 里已经暂停
    validate(deals + zh_only, en_map)

    # 图标：构建时落地到 assets/fav/，页面不再请求 google.com
    # 同一域名只试一次：原来按条目循环，下载失败的域名（如 ahamo.com 有 2 条）每条都重新
    # 走一遍全部候选地址，报告里也会重复列出。
    missing = []
    fav_tried: set[str] = set()
    for deal in deals + zh_only:
        dom = deal.get("domain", "")
        if dom in fav_tried:
            continue
        fav_tried.add(dom)
        if not ensure_favicon(dom):
            missing.append(dom or "?")

    load_votes_snapshot()
    active = [d for d in deals if d["status"] != "expired"]
    expired = [d for d in deals if d["status"] == "expired"]
    # 四个聚合看板只从「首页有落地模块」的分类里挑（见 HOME_MODULE_CATS）：看板里的卡是跳转卡，
    # 点了要滚到 #deal-<id> 那张真卡；crypto 条目在首页没有真卡，进榜就是死卡（2026-12-12 P1）。
    # 只影响这四个看板；分类页、搜索、归档仍收全部分类。
    board_pool = [d for d in active if (d.get("category") or "") in HOME_MODULE_CATS]
    # 顶栏状态胶囊按「已发布」计（2026-12-07 暂停可见批）：
    #   · 整条暂停的条目中英都不出，deals 里已经剔掉，不该再算进行中；
    #   · 只暂停英文侧的条目（zh_only）中文详情页仍在架，仍算进行中；
    #   · 三个胶囊相加仍等于在这个站上能打开的条目数。
    published = deals + zh_only
    # 入库时在 deals.json 里的位置（仅用作同一时刻入库的条目之间的稳定次序）
    idx_of = {d["id"]: i for i, d in enumerate(deals)}

    # 手动追加条目、只跑 build_site 的路径也要有入库时间：缺的补上并回写数据文件
    if ensure_added_at(deals + zh_only):
        # 与 maintain_deals.py / label_*.py 保持一致用 indent=1：否则一旦补写 added_at，
        # 整个数据文件会从头格式化一遍，diff 里全是无关的空格改动。
        DATA.write_text(json.dumps(all_deals, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"已为缺入库时间的条目补写 added_at 并回写 {DATA.name}")

    # 新收录：最近 48 小时按「入库先后」倒序。
    # 不能用 value_expected / 文件下标当次序：added 只精确到日期，同一天上百条并列，
    # 一加价值键就会退化成第二个「高价值榜」（大额银行奖把当天新条目全压下去）；
    # 而 deals.json 每次维护都按价值重排过，下标本身就是价值序。
    # 真正的入库时间写在 added_at，主次序只认它；只有同一批次（时间戳相同）内
    # 才按价值高低排，让同一批里更值钱的先出现。
    # 筛选与排序都只认入库日期（added_at 的日期部分，与卡片展示的 added 同一天）：
    # 只看 added 会漏掉只有 added_at 的条目，只看 added_at 又会把回填成今天的老条目放进来。
    # 真正的「最近 48 小时」：拿 added_at 的时间戳和当前时刻比，而不是拿日期比。
    # 原来用 added >= today-2（按日期）实际把今天、昨天、前天三个自然日都算了进来
    # （最多 72 小时），与板子上写的「最近 48 小时」对不上。
    now = now_local()
    cutoff = now - timedelta(hours=TODAY_WINDOW_DAYS * 24)

    def added_stamp(deal: dict) -> datetime | None:
        """入库时刻（带时区）；只有日期时按北京零点算。"""
        raw = str(deal.get("added_at") or "")
        try:
            stamp = datetime.fromisoformat(raw)
            if stamp.tzinfo is None:
                stamp = stamp.replace(tzinfo=TZ)
            return stamp
        except ValueError:
            day = parse_date(added_date(deal))
            return datetime(day.year, day.month, day.day, tzinfo=TZ) if day else None

    fresh_pool = [d for d in board_pool if (stamp := added_stamp(d)) and stamp >= cutoff]
    fresh_pool.sort(key=lambda d: (-value_expected(d), idx_of.get(d["id"], 0)))
    fresh_pool.sort(key=lambda d: d.get("added_at") or d.get("added") or "", reverse=True)

    # 「最新收录」10 格的来源去重：同一个论坛 / 站点在里面最多出现两次。
    # 很多条目是从社区原帖收录的，首页反复出现同一家论坛，对方会以为被盯着抓、
    # 转头屏蔽我们的抓取；分类分区仍是全量收录，这里只约束首页这 10 格。
    def fresh_source_domain(deal: dict) -> str:
        """条目来源域名：优先 source_url（社区原帖），否则 url；归一化常见前缀与社交站。"""
        from urllib.parse import urlsplit

        raw = (deal.get("source_url") or deal.get("url") or "").strip()
        host = ""
        try:
            host = (urlsplit(raw).hostname or "").lower()
        except ValueError:
            host = ""
        for prefix in ("www.", "m.", "old.", "amp.", "mobile."):
            if host.startswith(prefix):
                host = host[len(prefix):]
        if host in ("twitter.com", "x.com"):
            host = "x.com"
        if host == "reddit.com" or host.endswith(".reddit.com"):
            host = "reddit.com"
        return host or f"unknown:{deal.get('id', '')}"

    def pick_fresh(pool: list[dict], filler: list[dict], slots: int = FRESH_SLOTS) -> list[dict]:
        """两轮挑选：先每域名 1 条，再从剩余里补，同一域名最多 2 条，最后才兜底。

        同时硬性约束同一分类在 10 格里最多 FRESH_PER_CATEGORY 条。原来只限域名，
        同一天批量收录一批免费面板（全是 cloud）就能把「最新收录」整板占满，
        读者看不到其他类的新条目；分类分区仍是全量收录，这里只约束首页这 10 格。
        挑选次序仍是入库时间倒序：够格的条目先到先得，被拦住的是超配额的那几条。
        """
        chosen: list[dict] = []
        picked: set[str] = set()
        counts: dict[str, int] = {}
        cat_counts: dict[str, int] = {}

        def category_of(deal: dict) -> str:
            return deal.get("category") or "other"

        def has_room(deal: dict) -> bool:
            return cat_counts.get(category_of(deal), 0) < FRESH_PER_CATEGORY

        def take(deal: dict) -> None:
            domain = fresh_source_domain(deal)
            chosen.append(deal)
            picked.add(deal["id"])
            counts[domain] = counts.get(domain, 0) + 1
            cat = category_of(deal)
            cat_counts[cat] = cat_counts.get(cat, 0) + 1

        for deal in pool:
            if len(chosen) >= slots:
                break
            domain = fresh_source_domain(deal)
            if counts.get(domain) or not has_room(deal):
                continue
            take(deal)

        for deal in pool:
            if len(chosen) >= slots:
                break
            if deal["id"] in picked or not has_room(deal):
                continue
            domain = fresh_source_domain(deal)
            if counts.get(domain, 0) >= 2:
                continue
            take(deal)

        # 兜底：48 小时内条目不够凑满时，从全量在效条目里按时间倒序补，
        # 分类上限同样生效，域名上限同样生效。
        for deal in filler:
            if len(chosen) >= slots:
                break
            if deal["id"] in picked or not has_room(deal):
                continue
            domain = fresh_source_domain(deal)
            if counts.get(domain, 0) >= 2:
                continue
            take(deal)

        # 再兜底：只放开域名上限（分类仍是硬约束），保证板子凑满 10 格。
        for deal in filler:
            if len(chosen) >= slots:
                break
            if deal["id"] in picked or not has_room(deal):
                continue
            take(deal)

        chosen.sort(key=lambda d: d.get("added_at") or d.get("added") or "", reverse=True)
        return chosen

    active_by_time = sorted(
        board_pool, key=lambda d: d.get("added_at") or d.get("added") or "", reverse=True
    )
    fresh = pick_fresh(fresh_pool, active_by_time)
    if len(fresh) < FRESH_SLOTS:
        cats = {d.get("category") or "other" for d in board_pool}
        print(
            f"注意：在效条目只覆盖 {len(cats)} 个分类，最新收录仅凑到 {len(fresh)} 条"
            f"（分类上限 {FRESH_PER_CATEGORY} 条/类）",
            file=sys.stderr,
        )
    # 今天没有新条目时也保证板子不空（同样走两轮去重）
    if not fresh:
        fresh = pick_fresh(active_by_time, active_by_time)

    # 高价值榜：按可预期到手金额（不是上限）排
    # 第二排序键也走 value_num_live：数据里 value_num 写成「约100」这类字符串时
    # 原值直接参与 tuple 比较会 TypeError 停全站（2026-12-07 补漏）。
    leaderboard_ranked = sorted(
        board_pool, key=lambda d: (value_expected(d), value_num_live(d)), reverse=True
    )
    leaderboard = leaderboard_ranked[:10]

    # 「即将截止」分两层，两个口径各管各的，别混：
    #   · closing_pool —— EXPIRING_DAYS（7 天）内到期。顶栏胶囊的计数与 meta.json
    #     的 expiring_soon 仍旧只认它，口径不变。
    #   · closing —— 热榜面板实际展示的 CLOSING_SLOTS 条：7 天内的按到期日升序排在前面，
    #     不足 10 条时用 8～30 天（CLOSING_WINDOW_DAYS）内到期的按到期日升序补足。
    #     这样桌面右侧板不会只剩三四行留白，同时排在前面的永远是最该先处理的。
    closing_pool = sorted(
        [
            d
            for d in board_pool
            if parse_date(d.get("end", "")) and 0 <= (parse_date(d["end"]) - today).days <= EXPIRING_DAYS
        ],
        key=lambda d: parse_date(d["end"]),
    )
    closing_fill = sorted(
        [
            d
            for d in board_pool
            if parse_date(d.get("end", ""))
            and EXPIRING_DAYS < (parse_date(d["end"]) - today).days <= CLOSING_WINDOW_DAYS
        ],
        key=lambda d: parse_date(d["end"]),
    )
    closing_ranked = closing_pool + closing_fill
    closing = closing_ranked[:CLOSING_SLOTS]

    # 抽奖 / 随机 / 阶梯：上限很高但到手看运气，按上限金额排
    lottery_ranked = sorted(
        [d for d in board_pool if is_high_cap(d)],
        key=lambda d: (value_num_live(d), value_expected(d)),
        reverse=True,
    )
    lottery = lottery_ranked[:8]

    # 英文首页四个看板各出一份：同一套口径，只是先把 EN_HOME_BOARD_EXCLUDE 剔掉、再从同一个
    # 池子里补位，板子仍是满格（不是删卡留空）。中文那批就是上面原样算出来的，一个字节不动。
    _excl = set(EN_HOME_BOARD_EXCLUDE)
    fresh_en = pick_fresh(
        [d for d in fresh_pool if d["id"] not in _excl],
        [d for d in active_by_time if d["id"] not in _excl],
    ) or [d for d in fresh if d["id"] not in _excl]
    boards_l: dict[str, tuple[list[dict], list[dict], list[dict], list[dict]]] = {
        "zh": (fresh, leaderboard, closing, lottery),
        "en": (
            fresh_en,
            [d for d in leaderboard_ranked if d["id"] not in _excl][:10],
            [d for d in closing_ranked if d["id"] not in _excl][:CLOSING_SLOTS],
            [d for d in lottery_ranked if d["id"] not in _excl][:8],
        ),
    }

    # 中英两站各排一份（英文站实名档中性，见 score_deal）；首页分区与搜索索引按语言取
    by_cat_l: dict[str, dict[str, list[dict]]] = {}
    home_by_cat_l: dict[str, dict[str, list[dict]]] = {}
    inline_ids_l: dict[str, set[str]] = {}
    for _lang in ("zh", "en"):
        by_cat = {
            k: order_category_deals([d for d in active if d["category"] == k], k, today, _lang)
            for k in CAT_META
        }
        # 首页只内联「四个聚合分区用到的卡 + 每个分类按 S 前 HOME_CAT_CARDS 条」：
        #   · 聚合分区用的是跳转卡，点下去要滚到 #deal-<id>，所以它用到的条目必须有一张真卡在页上；
        #   · 其余按 S 分排好序，取前 HOME_CAT_CARDS 条，剩下的全部交给分类目录页。
        # 并入的聚合条目按它原本的 S 名次插回去，不堆到末尾，分类内仍是「好条目在前」。
        # agg_ids 只会有 HOME_MODULE_CATS 里的分类（四个看板都从 board_pool 挑），与下面
        # modules 里真正渲染的分区一一对应——多一种分类进来看板就会出现没有落地目标的死卡。
        # 看板按语言取：英文首页那一套已剔掉 EN_HOME_BOARD_EXCLUDE，跳转卡的落地卡也跟着它算。
        agg_ids = {
            d["id"] for board_deals in boards_l[_lang] for d in board_deals
        }
        home_by_cat: dict[str, list[dict]] = {}
        for slug, ordered in by_cat.items():
            pos = {d["id"]: i for i, d in enumerate(ordered)}
            keep = ordered[:HOME_CAT_CARDS]
            keep_ids = {d["id"] for d in keep}
            merged = keep + [d for d in ordered if d["id"] in agg_ids and d["id"] not in keep_ids]
            if len(merged) > len(keep):
                merged.sort(key=lambda d: pos[d["id"]])
            home_by_cat[slug] = merged
        # 内联条目的 id：搜索索引只给「没内联的」条目出轻量结果行，避免同一张卡两处出现。
        # 只算真渲染出来的分区（HOME_MODULE_CATS）：crypto 没有首页模块，它的条目虽然算进了
        # home_by_cat，页上没有卡；若一并算作「已内联」，搜索索引就不给它出结果行，成了搜不到
        # （2026-12-12 Hark 复审：quote-trade / gnoland 两条只有 h、没有 t/p）。
        inline_ids = {
            d["id"]
            for slug, lst in home_by_cat.items()
            if slug in HOME_MODULE_CATS
            for d in lst
        }
        by_cat_l[_lang], home_by_cat_l[_lang], inline_ids_l[_lang] = by_cat, home_by_cat, inline_ids

    # 归档区没有独立页面，超过上限就只列最近的 24 条（当前全站只有 4 条过期条目）
    archive_all = sorted(expired, key=lambda d: d.get("end") or "", reverse=True)
    archive_inline = archive_all[:HOME_ARCHIVE_CARDS]

    last_updated = meta.get("last_updated_human") or now_local().strftime("%Y-%m-%d %H:%M")
    beijing_time = last_updated if re.match(r"^\d{4}-\d{2}-\d{2}", last_updated) else now_local().strftime("%Y-%m-%d %H:%M")
    # 手机首屏只放一行：更新时间的短写法（11-19 03:20）免得挤占卡片宽度
    beijing_short = beijing_time[5:] if re.match(r"^\d{4}-\d{2}-\d{2}", beijing_time) else beijing_time
    def page_counts(pool: list[dict]) -> dict[str, int]:
        """一组已发布条目的胶囊计数（active 含 7 天内到期、expired 已归档）。"""
        live = [d for d in pool if d["status"] != "expired"]
        return {
            # 三个胶囊对应详情页上的三种状态，相加正好等于这一组条目数：
            #   active（进行中）+ expiring_soon（7 天内到期）+ expired（已归档）。
            # 以前 active 用的是「未过期」全量（含 expiring_soon），219+8+3=228 与 220 对不上。
            # 2026-12-05 审计 M6：顶栏「进行中」与分类页「N 条进行中」同一口径——含 7 天内即将截止的；
            # 「即将截止」胶囊是其中的子集（hint 写明「含」）。
            "active": len(live),
            "expiring": len([
                d for d in live
                if parse_date(d.get("end", "")) and 0 <= (parse_date(d["end"]) - today).days <= EXPIRING_DAYS
            ]),
            "expiring_30d": len([
                d for d in live
                if parse_date(d.get("end", "")) and 0 <= (parse_date(d["end"]) - today).days <= CLOSING_WINDOW_DAYS
            ]),
            "expired": len([d for d in pool if d["status"] == "expired"]),
            "total": len(pool),
        }

    # 英文首页的胶囊不能把「英文侧暂停（zh_only）」的条目算进去（2026-12-07 低危批 #4）：
    # 这些条目在英文站没有任何入口，算进去会让计数与英文分类页的条数对不上。
    # 中文页用 deals + zh_only（两边的中文详情页都在架），英文页只用 deals。
    counts_zh = page_counts(published)
    counts_en = page_counts(deals)

    # data/meta.json 的公开计数按「已发布」写（2026-12-07 低危批 #7）：
    # maintain_deals 在分流前统计，会把本次暂停的条目也算进 total/active（803/646 vs 实际 799/642）。
    # 页面上没有引用这份文件，但它是对外可读的，口径应与站上一致。
    try:
        meta_doc = json.loads(META.read_text(encoding="utf-8")) if META.exists() else {}
    except json.JSONDecodeError:
        meta_doc = {}
    meta_doc["counts"] = {
        "total": counts_zh["total"],
        "active": counts_zh["active"],
        "expiring_soon": counts_zh["expiring"],
        "closing_30d": counts_zh["expiring_30d"],
        "expired": counts_zh["expired"],
    }
    meta_doc["categories"] = {
        key: len([d for d in published if d.get("status") != "expired" and d.get("category") == key])
        for key in CAT_META
    }
    META.write_text(json.dumps(meta_doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # en_map 已在 main 开头读过一次并剔除孤儿键（#2），这里直接用，不再重读第二份
    missing_en = [d["id"] for d in deals if d["id"] not in en_map]
    # 内部回测表：每次构建都落一份，给「改了公式前后前 20 名怎么变」留底
    score_rows = write_score_explain(deals, en_map, today)

    def render_page(lang: str) -> tuple[str, str, bytes]:
        """整页渲染：先定语言，rail / 热榜 / 分区 / 搜索索引 / head 全部只出这一页的语言。
        返回（页面 HTML, 搜索索引文件名, 索引内容）：索引不再内嵌，由调用方写进 data/。"""
        set_lang(lang)
        is_en = lang == "en"
        counts = counts_en if is_en else counts_zh
        fresh_b, leaderboard_b, closing_b, lottery_b = boards_l[lang]
        # tab 上的小徽标按「面板实际展示的这批条目」算，不按池子算：
        # 全部落在 EXPIRING_DAYS 天内 → 7天；只要用到 8～30 天窗口补足 → 30天。
        closing_used_window_b = any(
            (parse_date(d["end"]) - today).days > EXPIRING_DAYS for d in closing_b
        )
        # 2026-12-13 站长点单「1234」：这批实际用到的窗口天数（7 / 30）——tab 徽标、aria、
        # 分区说明与口径吐司全部只认这一个值。原先说明与吐司写死 CLOSING_WINDOW_DAYS（30），
        # 即使这批全落在 7 天内也说「约 30 天」，跟徽标上的 7 自相矛盾。
        window_days = CLOSING_WINDOW_DAYS if closing_used_window_b else EXPIRING_DAYS
        by_cat, home_by_cat, inline_ids = by_cat_l[lang], home_by_cat_l[lang], inline_ids_l[lang]

        rail = "".join(
            f'<a href="#{anchor}" data-target="{anchor}" {al(U[key][0], U[key][1])}>{icon(icon_key)}'
            f"<span>{ui(key)}</span></a>"
            for anchor, key, icon_key in NAV
        )
        # 2026-12-05 Jun：滑轨里不放「顶部」火箭；首页用内页同款右下角 .to-top（叠在 EN 上方，滚过约一屏出现，见 totop_html）
        board = {
            "fresh": module_html(
                "fresh", "today", U["mod_fresh"], upair("mod_fresh_desc", h=TODAY_WINDOW_DAYS * 24),
                fresh_b, en_map, today, jump=True, strip=True,
            ),
            "rank": module_html(
                "rank", "rank", U["mod_rank"], U["mod_rank_desc"],
                leaderboard_b, en_map, today, ranked=True, jump=True, strip=True, hidden=True,
            ),
            "closing": module_html(
                "closing", "clock", U["mod_closing"],
                upair("closing_info", d=EXPIRING_DAYS, w=window_days, n=CLOSING_SLOTS),
                closing_b, en_map, today, jump=True, strip=True,
            ),
            "lottery": module_html(
                "lottery", "gift", U["mod_lottery"], U["mod_lottery_desc"],
                lottery_b, en_map, today, ranked=True, jump=True, strip=True, hidden=True,
            ),
        }

        tab_counts = {
            "fresh": len(fresh_b),
            "rank": len(leaderboard_b),
            "closing": len(closing_b),
            "lottery": len(lottery_b),
        }

        # tab 上的计数：不再占行内宽度，改成贴按钮右上角悬浮的小胶囊（见 CSS .hot-tab b）。
        # 标签文字在前、数字在后，读屏仍是「新收录 10」。
        # 2026-12-05 用户：切换标签是 <button role="tab">，不是锚点链接——点了只在原地换面板，
        # 不写 hash、不滚动、不整页重载（老链接 /#rank 等仍在加载时打开对应标签，见 app.js）。
        def hot_tab(anchor: str, key: str, on: bool, suffix: str = "") -> str:
            cls = "hot-tab on" if on else "hot-tab"
            # id + roving tabindex：面板用 aria-labelledby 指回桌面那一组 tab（2026-12-08 #12）
            return (
                f'<button class="{cls}" type="button" role="tab" id="hot-tab-{anchor}{suffix}" '
                f'aria-selected="{"true" if on else "false"}" tabindex="{"0" if on else "-1"}" '
                f'aria-controls="{anchor}" data-tab="{anchor}">'
                f'{ui(key)}<b data-tabcount="{anchor}">{tab_counts[anchor]}</b></button>'
            )

        # 「即将截止」tab：标签 + 一颗迷你日历小标。
        # 日历里直接印窗口天数（7 / 30，中英文同一个写法，不带「天」也不带 ⓘ）：
        #   这批全部落在 EXPIRING_DAYS 天内 → 「7」暖橙；用到 8～30 天窗口补足 → 「30」薄荷绿。
        # 小标本身是按钮：点一下弹口径吐司；不再额外占一行宽度写「30天 / 30d」或单独 ⓘ。
        # 它必须是独立 <button>——<a> 里不能嵌按钮，否则键盘 / 读屏会把它当成链接的一部分。
        info_btn = (
            '<button class="closing-cal" type="button" aria-expanded="false" '
            'aria-controls="closing-toast" '
            f'{al(*upair("closing_info_aria", n=window_days))}>'
            f'{calendar_badge(window_days, "mint" if closing_used_window_b else "amber")}</button>'
        )

        def closing_tab(key: str, on: bool, suffix: str = "") -> str:
            cls = "hot-tab on" if on else "hot-tab"
            return (
                '<span class="hot-tab-unit">'
                f'<button class="{cls}" type="button" role="tab" id="hot-tab-closing{suffix}" '
                f'aria-selected="{"true" if on else "false"}" tabindex="{"0" if on else "-1"}" '
                f'aria-controls="closing" data-tab="closing">'
                f'{ui(key)}<b data-tabcount="closing">{tab_counts["closing"]}</b></button>'
                f'{info_btn}</span>'
            )

        hot_board = f"""
      <div class="hot-board" id="hot" data-hot-board>
        <div class="hot-tabs-mobile" role="tablist" {al(*U['hot_aria'])}>
          {hot_tab('fresh', 'tab_fresh', True, '-m')}
          {hot_tab('rank', 'tab_rank', False, '-m')}
          {closing_tab('tab_closing', False, '-m')}
          {hot_tab('lottery', 'tab_lottery', False, '-m')}
        </div>
        <div class="hot-panel hot-panel-main">
          <div class="hot-tablist" role="tablist">
            {hot_tab('fresh', 'tab_fresh_long', True)}
            {hot_tab('rank', 'tab_rank_long', False)}
          </div>
          <div class="hot-panel-body" data-panel-body>
            {board["fresh"]}
            {board["rank"]}
          </div>
        </div>
        <div class="hot-panel hot-panel-alt">
          <div class="hot-tablist" role="tablist">
            {closing_tab('tab_closing_long', True)}
            {hot_tab('lottery', 'tab_lottery_long', False)}
          </div>
          <div class="hot-panel-body" data-panel-body>
            {board["closing"]}
            {board["lottery"]}
          </div>
        </div>
      </div>"""

        modules = "".join(
            [
                module_html("ai", "ai", U["mod_ai"], U["mod_ai_desc"], home_by_cat["ai"], en_map, today,
                            cat_slug="ai", total=len(by_cat["ai"])),
                module_html("bank", "bank", U["mod_bank"], U["mod_bank_desc"], home_by_cat["bank"], en_map, today,
                            cat_slug="bank", total=len(by_cat["bank"])),
                module_html("cloud", "cloud", U["mod_cloud"], U["mod_cloud_desc"], home_by_cat["cloud"], en_map, today,
                            cat_slug="cloud", total=len(by_cat["cloud"])),
                module_html("esim", "esim", U["mod_esim"], U["mod_esim_desc"], home_by_cat["esim"], en_map, today,
                            cat_slug="esim", total=len(by_cat["esim"])),
                module_html("software", "software", U["mod_software"], U["mod_software_desc"], home_by_cat["software"], en_map, today,
                            cat_slug="software", total=len(by_cat["software"])),
                module_html(
                    "archive", "archive", U["mod_archive"], U["mod_archive_desc"],
                    archive_inline, en_map, today, total=len(archive_all),
                    per=3, per_lg=4,
                ),
            ]
        )

        # 搜索索引：只存当前页面的语言，四张表越小越好（它占首页 1/4 体积）。
        # 首页只内联每类前 24 条，但搜索必须仍能搜全库，所以：
        #   h 检索词（品牌 / 地区 / 门槛 / 导语头一段）；分类词表 c 按分类存一次
        #   t 标题：只给「首页没内联的在效条目」；内联卡片的标题 app.js 直接从 DOM 的 h3 上取
        #   p 首页没内联的在效条目：搜到时出一行轻量卡，点进它的 /d/<id>/ 独立页
        # 早期版本的索引是 {id: "检索词"}、{zh:…, en:…} 或带 k 的 {t,h,k,c,p}，app.js 都能读。
        def _clean(value: object) -> str:
            return re.sub(r"\s+", " ", str(value or "")).strip()

        search_t: dict[str, str] = {}
        search_h: dict[str, str] = {}
        search_p: dict[str, list] = {}
        # 索引里带上 S 分与入库毫秒时间戳：搜索补出来的 .hit 行按「综合推荐 / 最新」排序时
        # 不再拿字符串凑，也不用再回算打分（口径与 order_category_deals 完全一致）。
        # 中文搜索索引也收「只暂停英文侧」的条目（2026-12-07 #12）：它们的中文详情页在架却搜不到。
        # 英文索引仍只放 deals（英文侧没有任何入口，不能出现中文卡）。
        index_deals = deals if is_en else deals + zh_only
        search_score = {d["id"]: round(score_deal(d, today, lang)["S"], 1) for d in index_deals}
        for deal in index_deals:
            slug = deal.get("category", "")
            en = en_map.get(deal["id"], {})
            if is_en:
                title = en.get("title") or deal.get("title", "")
                words = (
                    search_brand_en(deal, en),
                    en.get("regions") or deal.get("regions", ""),
                    COST_EN.get(deal.get("cost", ""), ""),
                    (en.get("highlight") or "")[:SEARCH_HIGHLIGHT_CHARS],
                )
                cost_label = COST_EN.get(deal.get("cost", ""), deal.get("cost", ""))
            else:
                title = deal.get("title", "")
                words = (
                    deal.get("brand", ""),
                    deal.get("regions", ""),
                    deal.get("cost", ""),
                    (deal.get("highlight") or "")[:SEARCH_HIGHLIGHT_CHARS],
                )
                cost_label = deal.get("cost", "")
            search_h[deal["id"]] = _clean(" ".join(str(w) for w in words))
            # 首页已内联的条目不再出结果行（同一张卡不重复出现）；
            # 已归档条目 2026-12-03 起也进索引：平时归档区仍只列内联切片，
            # 一旦搜索/筛选（isFiltering）由 app.js 把它们补进 #archive 并标「已结束」。
            if deal["id"] in inline_ids:
                continue
            search_t[deal["id"]] = _clean(title)
            v_zh, v_en = value_pair(deal, en)
            fav = fav_name(deal.get("domain", ""))
            search_p[deal["id"]] = [
                slug,
                cost_label,
                1 if deal.get("verified") else 0,
                str(deal.get("added_at") or added_day(deal, today)),
                str(deal.get("end") or ""),
                f"{value_expected(deal):g}",
                fav if (FAV_DIR / f"{fav}.webp").exists() else "",
                monogram_for(deal, en),
                "",  # 2026-12-07 Jun：搜索结果不显示预估金额
                short_deadline(deal, today)[1 if is_en else 0],
                search_score[deal["id"]],
                added_epoch_ms(deal),
                1 if deal.get("status") == "expired" else 0,
                COST_SLUG.get(str(deal.get("cost") or ""), "invite"),
            ]
        search_c = {
            slug: (f"{CAT_EN.get(slug, ('', ''))[0]} {CAT_EN.get(slug, ('', ''))[1]}" if is_en
                   else f"{meta['label']} {meta.get('search', '')}")
            for slug, meta in CAT_META.items()
        }
        search_json = json.dumps(
            {"t": search_t, "h": search_h, "c": search_c, "p": search_p},
            ensure_ascii=False, separators=(",", ":"),
        )
        # 索引不内嵌进首页了：单独写一份静态 JSON（中英各一份），首页只用 data-search-index
        # 挂上它的地址 + 内容哈希。索引一变哈希就变，浏览器缓存立刻失效；没变就一直命中缓存。
        index_name = "search-index.en.json" if is_en else "search-index.zh.json"
        index_bytes = search_json.encode("utf-8")
        index_url = f"/data/{index_name}?v={hashlib.sha1(index_bytes).hexdigest()[:8]}"


        title = EN_TITLE if is_en else "CLMOW - 全球免费资源、AI额度、VPS、eSIM与返现奖励"
        desc = EN_DESC if is_en else ZH_DESC
        og_title = EN_TITLE if is_en else "CLMOW · 全球优惠与免费额度情报"
        og_desc = EN_OG_DESC if is_en else "每日核验的全球优惠导航：AI 工具大全、Crypto 空投与积分、海外银行·U卡·跨境汇款、全球 VPS 与云资源、全球 eSIM 指南、软件与数字服务。价值、门槛、截止时间一眼看清，直达官方链接。"
        site_name = "CLMOW" if is_en else "CLMOW"
        home = "/en/" if is_en else "/"
        canonical = SITE_URL + ("en/" if is_en else "")

        item_list = []
        for i, deal in enumerate(leaderboard_b, start=1):
            en = en_map.get(deal["id"], {})
            name = (en.get("title") or deal.get("title", "")) if is_en else deal.get("title", "")
            desc_text = (
                (en.get("highlight") or deal.get("highlight") or "") if is_en
                else (deal.get("highlight") or "")
            )
            item = {"@type": "ListItem", "position": i, "name": name}
            # 指向站内详情页（/d/<id>/ 与 /en/d/<id>/），官网站外链接留在详情页里，
            # 这样 ItemList 的每条都能落到一个我们控制的、可长期访问的页面。
            item["url"] = deal_url(deal["id"], "en" if is_en else "zh")
            if desc_text:
                item["description"] = desc_text
            item_list.append(item)

        # 站点节点只挂在根首页：Google 每个 hostname（域或子域）只认一个站点名，
        # /en/ 是子目录、不支持独立站点名，如果再在英文首页声明一个别的站名版
        # WebSite，两个名字就互相打架，Google 干脆退回平台名 GitHub。英文名改由
        # alternateName 提供。英文首页因此不带中文：用一个 CollectionPage 说明
        # 「本页属于这个站点」，isPartOf 指向根首页那个唯一的 WebSite 节点。
        ld_nodes: list[dict] = []
        if not is_en:
            ld_nodes.append(
                {
                    "@context": "https://schema.org",
                    "@type": "WebSite",
                    "@id": SITE_WEB_ID,
                    "name": SITE_WEB_NAME,
                    "alternateName": SITE_WEB_ALT,
                    "url": SITE_URL,
                    "inLanguage": ["zh-CN", "en"],
                    "potentialAction": {
                        "@type": "SearchAction",
                        "target": SITE_URL + "?q={search_term_string}",
                        "query-input": "required name=search_term_string",
                    },
                }
            )
        ld_nodes.append(
            {
                "@context": "https://schema.org",
                "@type": "CollectionPage",
                "@id": canonical + "#webpage",
                "url": canonical,
                "name": og_title,
                "description": desc,
                "inLanguage": "en" if is_en else "zh-CN",
                "isPartOf": {"@type": "WebSite", "@id": SITE_WEB_ID},
            }
        )
        ld_nodes.append(
            {
                "@context": "https://schema.org",
                "@type": "ItemList",
                "name": "Top value deals" if is_en else "高价值优惠排行榜",
                "itemListElement": item_list,
            }
        )
        jsonld = ld_json(ld_nodes, indent=2)

        def pht(key: str) -> str:
            """placeholder 只能是一个字符串：按当前页面语言取。"""
            return e(U[key][1] if is_en else U[key][0])

        # 分享图：英文页用英文封面，中文页用中文封面
        og_image = OG_IMAGE_EN if is_en else OG_IMAGE
        og_locale = "en_US" if is_en else "zh_CN"
        og_locale_alt = "zh_CN" if is_en else "en_US"
        # 语言切换链接：带上 hreflang / lang，让读屏与搜索引擎知道目标页语言
        switch_href = "/" if is_en else "/en/"
        switch_hreflang = "zh-CN" if is_en else "en"


        head = _page_model('HomePage', {
            'html_lang': _av(format('en' if is_en else 'zh-CN')),
            'data_lang': _av(format('en' if is_en else 'zh')),
            'today': _av(format(today.isoformat())),
            'consent_required': _av(format(CONSENT_REQUIRED)),
            'security_meta': format(security_meta()),
            'LANG_BOOT': format(LANG_BOOT),
            'title': format(title),
            'description': _av(format(desc)),
            'author': _av(format(site_name)),
            'canonical': _av(format(canonical)),
            'hreflang_zh': _av(format(HREFLANG_ZH)),
            'zh_href': _av(format(SITE_URL)),
            'en_href': _av(format(SITE_URL), 'en/'),
            'og_site_name': _av(format(SITE_WEB_NAME)),
            'og_locale': _av(format(og_locale)),
            'og_locale_alt': _av(format(og_locale_alt)),
            'content_og_title': _av(format(og_title)),
            'content_og_desc': _av(format(og_desc)),
            'og_image': _av(format(og_image), '?v=', format(OG_IMAGE_VER)),
            'og_image_alt': _av(format(site_name), ' · ', format('verified global deals' if is_en else '每日核验的全球优惠情报')),
            'content_e_og_title': _av(format(e(og_title))),
            'style_css': _av('/assets/css/style.min.css?v=', format(asset_ver('assets/css/style.min.css'))),
            'consent_css_link': format(consent_css_link()),
            'votes_base': _av(format(SUBMIT_ENDPOINT)),
            'copy_msgs': _av(format(e(ui('copy_done'))), '|', format(e(ui('copy_manual')))),
            'copy_js': _av('/assets/js/copy.min.js?v=', format(asset_ver('assets/js/copy.min.js'))),
            'jsonld': _html('\n', format(jsonld), '\n'),
            'adsense_head': format(adsense_head()),
            'sprite_svg': format(sprite_svg()),
            'vector_defs': format(vector_defs()),
            'href_home': _av(format(home)),
            'brand_attrs': _attrs(format(al(*U['brand_aria']))),
            'top_tg_html': format(top_tg_html()),
            'attrs_al_U_search_open_aria': _attrs(format(al(*U['search_open_aria']))),
            'icon_search': format(icon('search')),
            'ui_search_open': format(ui('search_open')),
            'dp_guides_pill': format(dp_guides_pill()),
            'ui_hero_h1': format(ui('hero_h1')),
            'stat_active_tip': _attrs(format(tt(*upair('stat_active_hint', d=EXPIRING_DAYS, n=counts['expiring'])))),
            'ui_stat_active': format(ui('stat_active')),
            'counts_active': format(counts['active']),
            'icon3d_hourglass_hg_i': format(icon3d('hourglass', 'hg-i')),
            'ui_stat_expiring': format(ui('stat_expiring')),
            'counts_expiring': format(counts['expiring']),
            'ui_stat_archived': format(ui('stat_archived')),
            'counts_expired': format(counts['expired']),
            'ui_updated': format(ui('updated', t=e(beijing_time))),
            'ui_updated_short': format(ui('updated_short', t=e(beijing_short))),
            'hot_board': format(hot_board),
            'modules': format(modules),
            'href_TG_GROUP_URL': _av(format(TG_GROUP_URL)),
            'attrs_al_U_nav_submit_aria': _attrs(format(al(*U['nav_submit_aria']))),
            'icon_send': format(icon('send')),
            'ui_nav_submit': format(ui('nav_submit')),
            'attrs_al_U_nav_aria': _attrs(format(al(*U['nav_aria']))),
            'rail': format(rail),
            'href_switch_href': _av(format(switch_href)),
            'hreflang_switch_hreflang': _av(format(switch_hreflang)),
            'attrs_al_U_lang_switch_aria': _attrs(format(al(*U['lang_switch_aria']))),
            'ui_lang_switch': format(ui('lang_switch')),
            'totop_html': format(totop_html()),
            'ui_closing_info': format(ui('closing_info', d=EXPIRING_DAYS, n=CLOSING_SLOTS, w=window_days)),
            'search_index_url': _av(format(index_url)),
            'attrs_al_U_modal_aria': _attrs(format(al(*U['modal_aria']))),
            'ui_modal_title': format(ui('modal_title')),
            'attrs_al_Close': _attrs(format(al('关闭', 'Close'))),
            'attrs_al_U_search_field_aria': _attrs(format(al(*U['search_field_aria']))),
            'placeholder_pht_search_ph': _av(format(pht('search_ph'))),
            'ui_idx_fail': format(ui('idx_fail')),
            'ui_idx_retry': format(ui('idx_retry')),
            'ui_f_time': format(ui('f_time')),
            'ui_time_all': format(ui('time_all')),
            'ui_time_24h': format(ui('time_24h')),
            'ui_time_48h': format(ui('time_48h')),
            'ui_time_7d': format(ui('time_7d')),
            'ui_time_past': format(ui('time_past')),
            'ui_f_sort': format(ui('f_sort')),
            'ui_sort_rank': format(ui('sort_rank')),
            'ui_sort_value': format(ui('sort_value')),
            'ui_sort_new': format(ui('sort_new')),
            'ui_sort_end': format(ui('sort_end')),
            'ui_f_cat': format(ui('f_cat')),
            'ui_all': format(ui('all')),
            'ui_cat_ai': format(ui('cat_ai')),
            'ui_cat_bank': format(ui('cat_bank')),
            'ui_cat_cloud': format(ui('cat_cloud')),
            'ui_cat_esim': format(ui('cat_esim')),
            'ui_cat_software': format(ui('cat_software')),
            'ui_f_cost': format(ui('f_cost')),
            'bi_Free': format(bi('免费', 'Free')),
            'bi_Trial': format(bi('试用', 'Trial')),
            'bi_Deposit': format(bi('充值', 'Deposit')),
            'bi_Volume': format(bi('交易量', 'Volume')),
            'bi_Invite': format(bi('邀请', 'Invite')),
            'ui_f_verify': format(ui('f_verify')),
            'icon3d_verified_shield_vs_i': format(icon3d('verified-shield', 'vs-i')),
            'bi_Verified': format(bi('已核验', 'Verified')),
            'bi_Unverified': format(bi('待核实', 'Unverified')),
            'result_count': format('<b data-result>0</b> matching' if is_en else '匹配 <b data-result>0</b> 条'),
            'ui_reset': format(ui('reset')),
            'ui_done': format(ui('done')),
            'data_msg_name_e_U_submit_need_name_1_if_': _av(format(e(U['submit_need_name'][1] if is_en else U['submit_need_name'][0]))),
            'data_msg_link_e_U_submit_need_link_1_if_': _av(format(e(U['submit_need_link'][1] if is_en else U['submit_need_link'][0]))),
            'data_msg_name_report_e_U_submit_need_nam': _av(format(e(U['submit_need_name_report'][1] if is_en else U['submit_need_name_report'][0]))),
            'data_msg_link_report_e_U_submit_need_lin': _av(format(e(U['submit_need_link_report'][1] if is_en else U['submit_need_link_report'][0]))),
            'data_done_submit_e_U_submit_success_1_if': _av(format(e(U['submit_success'][1] if is_en else U['submit_success'][0]))),
            'data_done_report_e_U_submit_success_repo': _av(format(e(U['submit_success_report'][1] if is_en else U['submit_success_report'][0]))),
            'data_msg_failed_e_U_submit_failed_1_if_i': _av(format(e(U['submit_failed'][1] if is_en else U['submit_failed'][0]))),
            'data_msg_wait_e_U_submit_wait_1_if_is_en': _av(format(e(U['submit_wait'][1] if is_en else U['submit_wait'][0]))),
            'attrs_al_U_close': _attrs(format(al(*U['close']))),
            'ui_submit_title': format(ui('submit_title')),
            'attrs_al_U_submit_mode_aria': _attrs(format(al(*U['submit_mode_aria']))),
            'ui_submit_mode_submit': format(ui('submit_mode_submit')),
            'ui_submit_mode_report': format(ui('submit_mode_report')),
            'attrs_al_U_submit_tg_aria': _attrs(format(al(*U['submit_tg_aria']))),
            'telegram_svg_sd_tg_i': format(telegram_svg('sd-tg-i')),
            'ui_submit_tg': format(ui('submit_tg')),
            'attrs_al_U_submit_send': _attrs(format(al(*U['submit_send']))),
            'send_badge': format(send_badge()),
            'ui_submit_name': format(ui('submit_name')),
            'data_ph_submit_pht_submit_ph_name': _av(format(pht('submit_ph_name'))),
            'data_ph_report_pht_submit_ph_name_report': _av(format(pht('submit_ph_name_report'))),
            'ui_submit_link': format(ui('submit_link')),
            'data_ph_submit_pht_submit_ph_link': _av(format(pht('submit_ph_link'))),
            'data_ph_report_pht_submit_ph_link_report': _av(format(pht('submit_ph_link_report'))),
            'ui_submit_region': format(ui('submit_region')),
            'placeholder_pht_submit_ph_region': _av(format(pht('submit_ph_region'))),
            'data_al_submit_e_U_submit_notes_aria_1_i': _av(format(e(U['submit_notes_aria'][1] if is_en else U['submit_notes_aria'][0]))),
            'data_al_report_e_U_submit_notes_aria_rep': _av(format(e(U['submit_notes_aria_report'][1] if is_en else U['submit_notes_aria_report'][0]))),
            'attrs_al_U_submit_notes_aria': _attrs(format(al(*U['submit_notes_aria']))),
            'data_ph_submit_pht_submit_ph_notes': _av(format(pht('submit_ph_notes'))),
            'data_ph_report_pht_submit_ph_notes_repor': _av(format(pht('submit_ph_notes_report'))),
            'ui_submit_success': format(ui('submit_success')),
            'ui_close': format(ui('close')),
            'ui_submit_again': format(ui('submit_again')),
            'ui_foot_brand': format(ui('foot_brand', y=today.year)),
            'ui_foot_updated': format(ui('foot_updated', t=e(last_updated))),
            'legal_footer': format(legal_footer(lang)),
            'icp_footer': format(icp_footer()),
            'app_js': _av('/assets/js/app.min.js?v=', format(asset_ver('assets/js/app.min.js'))),
            'consent_js': format(consent_js()),
            'votes_js': _av('/assets/js/votes.min.js?v=', format(asset_ver('assets/js/votes.min.js'))),
        })
        return finalize_model(head), index_name, index_bytes

    for lang in ("zh", "en"):
        page_model, index_name, index_bytes = render_page(lang)
        page_model = split_home_details(page_model, lang)
        target = OUT if lang == "zh" else EN_OUT
        target.parent.mkdir(parents=True, exist_ok=True)
        emit_page(target, page_model)
        # 搜索索引：首页只留地址，真正的数据落在这里（要提交，GitHub Pages 才发得出去）
        (ROOT / "data" / index_name).write_bytes(index_bytes)

    # 投票白名单清单 /data/deal-ids.json：只列「在售」条目（进行中 + 7 天内即将截止），
    # 给已部署的 vote-guard GAS 当每日清单源（它的 MANIFEST_SOURCES 优先取这份几 KB 的小文件，
    # 拿不到才回退 2.4 MB 的 deals.json）。纯附加数据文件：没有任何页面引用它，也不进 sitemap。
    # 归档条目不进清单——GAS 端对「历史上已有票」的 id 照旧放行，条目到期从清单消失不会让老票作废。
    # 格式对齐 GAS 的 extractIds_（schema 1 的 {schema, ids}）；id 一律小写、排序固定，方便 diff。
    # generated_at 取数据里最新的 last_verified（当天 00:00 北京时间），不用构建时刻：
    # 否则每次重建这份单行文件都会变，每日工作流「只改了时间戳就跳过」永远不成立，天天空提交。
    # GAS 端只读 schema / ids，清单新旧按它自己的 fetched_at 判断（docs/votes-api.md §3）。
    # 中文详情页在架的都算（含只发中文的 zh_only）：投票按钮就在这些页面上，
    # 清单漏了它们投票会被 vote-guard 拒掉（2026-12-07 低危批 #7：642 vs 641）
    manifest_ids = sorted(str(d["id"]).lower() for d in published if d["status"] != "expired")
    data_day = max(
        (str(d.get("last_verified") or "")[:10] for d in deals if parse_date(str(d.get("last_verified") or "")[:10])),
        default="",
    ) or today_local().isoformat()
    manifest = {
        "schema": 1,
        "count": len(manifest_ids),
        "generated_at": f"{data_day}T00:00:00+08:00",
        "ids": manifest_ids,
    }
    (ROOT / "data" / "deal-ids.json").write_text(
        json.dumps(manifest, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )

    # 单条独立页：每条一份中文 /d/<id>/、一份英文 /en/d/<id>/（含已归档条目）
    set_lang("zh")
    pages = write_deal_pages(deals, en_map, today, zh_only)
    # 6 个合规页：/about/ /privacy/ /disclosure/ 与 /en/ 下的三份
    legal_pages = write_legal_pages(today)
    # 2 个友链页：/links/ 与 /en/links/
    links_pages = write_links_pages(today)
    # 2 个链接合集页：/i/ 与 /en/i/（页头「社区」圆钮指向这里）
    linkbio_pages = write_linkbio_pages(today)
    # 分类目录页：CAT_PAGE_SLUGS 里每个分类 × 中英（2026-12-13 起 5 类 = 10 页，crypto 页已删）
    cat_pages = write_category_pages(deals, en_map, today, zh_only)
    # 常青指南页：/guides/ 与 /en/guides/ 汇总页 + /guides/<slug>/ 与 /en/guides/<slug>/ 各篇
    # 指南渲染也要拿到本次整条暂停的条目：指南里引用到它们时按 _HELD_IDS 跳过该行，
    # 不能因为「引用了不存在的条目」把整站停掉（2026-12-07 #2）
    guide_pages = write_guide_pages(deals + zh_only + [d for d, _ in held], en_map, today)    # 归档列表页：/archive/ 与 /en/archive/ 列出全部已结束条目
    arch_pages = write_archive_pages(deals, en_map, today)
    # 自定义 404（GitHub Pages 自动接管未知路径）
    nf_pages = write_404_page(today)
    # 五类页面（首页 / 分类 / 详情 / 指南合集 / 指南文章）交给 Astro 出 HTML，落回原路径后再跑下面的校验
    astro_pages = render_astro_pages()
    print(f"  Astro 渲染：{astro_pages} 页（首页 / 分类 / 详情 / 指南合集 / 指南文章）")
    # 英文首页的卡片详情已切到 data/details/en-*.json：拼成一份临时 HTML（reports/，不上线）一起过英文冒烟
    en_det = ROOT / "reports" / "en-home-details.html"
    en_det.parent.mkdir(parents=True, exist_ok=True)
    en_det.write_text(
        "<body>" + "".join(
            v for f in sorted(DETAILS_DIR.glob("en-*.json"))
            for v in json.loads(f.read_text(encoding="utf-8")).values()
        ) + "</body>",
        encoding="utf-8",
    )
    # 英文产物冒烟：任何中日韩文字残留都要在这里拦住，不带上线
    check_en_pages(
        [EN_OUT, en_det, ROOT / "data" / "search-index.en.json"]
        + sorted(DEALS_DIR_EN.glob("*/index.html"))
        + sorted(CATEGORY_DIR_EN.glob("*/index.html"))
        + [ARCHIVE_DIR_EN / "index.html"]
        + [GUIDES_DIR_EN / slug / "index.html" for slug in GUIDE_SLUGS if guide_has_en(slug)]
        + [GUIDES_DIR_EN / "index.html"]
        + [ROOT / "en" / kind / "index.html" for kind in LEGAL_PAGES]
        + [ROOT / "en" / "links" / "index.html"]
        + [ROOT / "en" / "i" / "index.html"]
    )
    # 英文页 <title> 不许出现旧品牌「Deal Hunter」（2026-12-10 全量查 bug 报告 P1 的防回归断言）。
    # 背景：一次「整文件提交」把 _SITE_NAMES 盖回旧值，323 个英文详情页标题变回
    # 「… · Deal Hunter」，构建 EXIT 0，靠人工数出来。现在命中一个就停构建。
    bad_titles = brand_title_hits(ROOT)
    if bad_titles:
        print(
            f"英文页 <title> 出现旧品牌「Deal Hunter」{len(bad_titles)} 个，已停止构建"
            "（后缀应为「| CLMOW」，由 _SITE_NAMES / _suffix 决定）：",
            file=sys.stderr,
        )
        for rel, title in bad_titles[:20]:
            print(f"  · {rel}：{title}", file=sys.stderr)
            print(f"::error file={rel}::<title> 含旧品牌「Deal Hunter」，应为「| CLMOW」：{title}",
                  file=sys.stderr)
        if len(bad_titles) > 20:
            print(f"  … 另 {len(bad_titles) - 20} 个", file=sys.stderr)
        raise SystemExit(1)
    # 违禁词（「站长」）：全部中英生成页与搜索索引零容忍
    check_banned_words()
    # 描述体检扩到全部页面类型：首页 / 分类 / 指南 / 汇总 / 归档 / 合规页的 meta description
    check_page_descriptions()
    # 结构化数据体检：每一段 ld+json 必须是合法 JSON；详情页 Article 字段齐全、全站无 Product/Offer
    schema_errors = check_jsonld(
        ROOT, expected_article(deals + zh_only, en_map), expected_offer(deals + zh_only)
    )
    if schema_errors:
        print("JSON-LD 体检未通过，已停止构建：", file=sys.stderr)
        for line in schema_errors[:20]:
            print("  · " + line, file=sys.stderr)
        raise SystemExit(1)
    # sitemap 与详情页同时生成，保证「数据里有几条」与「站点上有几页」永远对得上
    write_sitemap(deals + zh_only, today, zh_only={d["id"] for d in zh_only})
    print(f"index.html + en/index.html written · {len(active)} active / {len(expired)} expired / {len(fresh)} fresh")
    if zh_only:
        print(f"  只出中文详情页 {len(zh_only)} 条（英文 /en/d/<id>/ 为 noindex 跳转占位）："
              + ", ".join(d["id"] for d in zh_only[:12]) + (" …" if len(zh_only) > 12 else ""))
    print(f"  单条详情页：{pages} 个（d/ 与 en/d/ 各 {pages // 2} 个）· sitemap.xml 索引 + {len(sitemap_shards())} 分片（sitemap-plain.xml 只写 reports/，不上线）")
    print(f"  分类目录页：{cat_pages} 个（category/ 与 en/category/ 各 {cat_pages // 2} 个）")
    print(f"  常青指南页：{guide_pages} 个（guides/ 与 en/guides/ 各 {guide_pages // 2} 个）"
          f" + 汇总页 2 个（/guides/ 与 /en/guides/，各列 {len(GUIDE_SLUGS)} 篇）")
    print(f"  归档列表页：{arch_pages} 个（/archive/ 与 /en/archive/，共 {len([d for d in deals if d.get('status') == 'expired'])} 条已结束）")
    print(f"  合规页：{legal_pages} 个（about / privacy / disclosure 中英各一份）")
    print(f"  友链页：{links_pages} 个（/links/ 与 /en/links/，列 {len(LINKS_SITES)} 个站）")
    print(f"  链接合集页：{linkbio_pages} 个（/i/ 与 /en/i/，列 {len(LINKBIO_LINKS)} 个按钮）")
    print(f"  404 页：{nf_pages} 个（/404.html，GitHub Pages 自动接管未知路径）")
    print(f"  投票清单：data/deal-ids.json（{len(manifest_ids)} 条在售 id，不含归档）")
    print(
        "  meta description：整句收口 {sentence} 页 · 完整分句收口 {clause} 页 · "
        "英文按词收边补足 {word} 页；零省略号、零半词".format(**_DESC_STATS)
    )
    print(f"  内部回测表：reports/score_explain.csv（{score_rows} 行，不进站点 / sitemap）")
    print(f"  英文条目：{len(deals) - len(missing_en)}/{len(deals)} 条有翻译")
    if missing_en:
        print(f"  ! 缺少英文翻译 {len(missing_en)} 条：{', '.join(missing_en[:12])}{' …' if len(missing_en) > 12 else ''}")
    src_hits = [d for d in deals if main_link_kind(d)[0] == "source"]
    print(
        f"  主按钮：{len(src_hits)} 条指向抓取来源原帖（「原文」），"
        f"{len(deals) - len(src_hits)} 条只有官方活动页（「官网」）"
    )
    if missing:
        print(f"  ! 图标下载失败 {len(missing)} 个（回退字母块）：{', '.join(missing)}")
    else:
        print(f"  图标：{len(deals)} 个域名全部就绪（assets/fav/）")
    if "--explain" in sys.argv:
        explain_scoring(deals, today)



def render_404_page(today) -> str:
    """自定义 404（GitHub Pages 对未知路径会自动返回根目录 404.html）。

    SEO 一期的第 2 项：原来 404 落到 GitHub 默认英文页，没品牌、没导航、没中文。
    这里沿用站内同一套 style.min.css / detail.min.css 与页脚，一页双语（中文为主、
    英文小字），给出首页 / English / 站内搜索 / 怀旧小屋 / 6 个分类的入口。
    搜索走 `/#search`：首页 app.js 认这个 hash 自动打开搜索弹窗（不会污染 ?q=）。
    """
    # 英文路径（/en/…）也只能落到这一份 404：GitHub Pages 全站只认一个 404.html。
    # 页面本身仍是中文为主；末尾一段极短脚本在 /en/ 下把同一批元素的文字与链接换成英文
    # （只换 textContent / href / hidden，不动任何 class 与样式）。
    # 2026-12-03：去掉 canonical 与 hreflang（404 只保留 noindex，避免信号互相矛盾）。
    set_lang("en")
    en_ui = {k: ui(k) for k in ("brand", "brand_sub", "dp_back")}
    en_foot = (
        f'<span class="foot-brand">{ui("foot_brand", y=today.year)}</span>'
        f"{legal_footer('en')}{icp_footer()}"
    )
    en_brand_aria = U["brand_aria"][1]
    set_lang("zh")
    cats = [
        ("ai", "AI 工具大全", "AI Tools"),
        ("bank", "海外银行 · U卡 · 跨境汇款", "Banking"),
        ("cloud", "全球 VPS · 云 · 域名", "Cloud & VPS"),
        ("esim", "全球 eSIM 指南", "eSIM"),
        ("software", "软件与数字服务", "Software"),
    ]
    chips = "".join(
        f'<a class="nf-chip" href="/{e(cat_path(slug, "zh"))}" data-en-href="/{e(cat_path(slug, "en"))}">'
        f'<span data-en="{e(en_lbl)}">{e(zh)}</span>'
        f'<span class="nf-chip-en" lang="en" data-en-hide>{e(en_lbl)}</span></a>'
        for slug, zh, en_lbl in cats
    )
    en_title = "Page not found" + _suffix(True)
    # GitHub Pages 全站只有一个 404.html，服务端拿不到 /en/ 前缀，所以语言只能由 URL 判断；
    # 这段放在 <head> 里，先改 <html lang> / <title> / description，再让页面末尾的脚本换正文，
    # 英文路径的标签页标题与语言不再停到中文。正文按原样保留双语元素，不动布局。
    nf_head_script = (
        "<script>(function(){if(!/^\\/en(\\/|$)/.test(location.pathname))return;"
        "var r=document.documentElement;r.lang='en';r.setAttribute('data-lang','en');"
        f"document.title={json.dumps(en_title)};"
        "var m=document.querySelector('meta[name=\"description\"]');"
        "if(m)m.setAttribute('content','This page is gone. Try the homepage, the search box, a category, or the archive of ended offers.');"
        "})();</script>"
    )
    nf_script = (
        "<script>(function(){if(!/^\\/en(\\/|$)/.test(location.pathname))return;"
        "var d=document,r=d.documentElement;r.lang='en';r.setAttribute('data-lang','en');"
        f"d.title={json.dumps(en_title)};"
        "d.querySelectorAll('[data-en]').forEach(function(n){n.textContent=n.getAttribute('data-en')});"
        "d.querySelectorAll('[data-en-href]').forEach(function(n){n.setAttribute('href',n.getAttribute('data-en-href'))});"
        "d.querySelectorAll('[data-en-aria]').forEach(function(n){n.setAttribute('aria-label',n.getAttribute('data-en-aria'))});"
        "d.querySelectorAll('[data-en-hide]').forEach(function(n){n.hidden=true});"
        "var t=d.getElementById('nf-foot-en'),f=d.querySelector('footer .foot-line');"
        "if(t&&f){f.innerHTML=t.innerHTML}})();</script>"
    )
    return f"""<!DOCTYPE html>
<html lang="zh-CN" data-lang="zh" data-consent-required="{CONSENT_REQUIRED}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{security_meta()}
<title>{e("页面走丢了 · CLMOW")}</title>
<meta name="description" content="{e("这个页面不存在：链接可能已过期或活动已下架。回到CLMOW首页、站内搜索、分类目录或怀旧小屋继续找在架的免费资源与优惠。")}">
{nf_head_script}
<meta name="robots" content="noindex, follow">
<meta name="theme-color" content="#FAF4EC">

<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_WEB_NAME}">
<meta property="og:locale" content="zh_CN">
<meta property="og:locale:alternate" content="en_US">
<meta property="og:title" content="{e("页面走丢了 · CLMOW")}">
<meta property="og:description" content="{e("这个页面不存在：链接可能已过期或活动已下架。回到CLMOW首页、站内搜索、分类目录或怀旧小屋继续找在架的免费资源与优惠。")}">
<meta property="og:url" content="{SITE_URL}">
<meta property="og:image" content="{OG_IMAGE}?v={OG_IMAGE_VER}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:alt" content="CLMOW · 每日核验的全球优惠情报">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e("页面走丢了 · CLMOW")}">
<meta name="twitter:description" content="{e("这个页面不存在：链接可能已过期或活动已下架。回到CLMOW首页、站内搜索、分类目录或怀旧小屋继续找在架的免费资源与优惠。")}">
<meta name="twitter:image" content="{OG_IMAGE}?v={OG_IMAGE_VER}">

<link rel="icon" href="/favicon.ico?v=2" sizes="any">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16x16.png?v=2">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32x32.png?v=2">
<link rel="icon" type="image/png" sizes="48x48" href="/assets/favicon-48x48.png?v=2">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png?v=2">
<link rel="manifest" href="/manifest.webmanifest?v=2">
<link rel="stylesheet" href="/assets/css/style.min.css?v={asset_ver('assets/css/style.min.css')}">
<link rel="stylesheet" href="/assets/css/detail.min.css?v={asset_ver('assets/css/detail.min.css')}">
{consent_css_link()}
<script>{_NOGA_INLINE}</script>
{cf_analytics_head()}
</head>
<body class="dp nf-page">

{sprite_svg(("chevron",))}

<header class="topbar">
  <div class="shell topbar-in">
    <a class="brand" href="/" data-en-href="/en/" data-en-aria="{e(en_brand_aria)}" {al(*U['brand_aria'])}>
      <picture class="brand-pic">
        <source srcset="/assets/brand/wordmark-8544e783.webp" type="image/webp">
        <img class="brand-logo" src="/assets/brand/wordmark-2fb5d7b5.png" alt="CLMOW"
             width="333" height="156" decoding="async">
      </picture>
    </a>
    <div class="dp-top">
      <a class="dp-back" href="/" data-en-href="/en/">{icon('chevron', 'dp-back-i')}<span data-en="{e(en_ui['dp_back'])}">{ui('dp_back')}</span></a>
      <a class="top-guides" href="/guides/" data-en-href="/en/guides/" data-en-aria="{e(U['top_guides_aria'][1])}" aria-label="{e(U['top_guides_aria'][0])}">{guides_icon()}<span class="top-guides-t" data-en="{e(U['top_guides'][1])}">{e(U['top_guides'][0])}</span><span class="top-guides-s" data-en="{e(U['top_guides_short'][1])}">{e(U['top_guides_short'][0])}</span></a>
    </div>
  </div>
</header>
<a class="lang-switch" id="lang-switch" href="/en/" hreflang="en" data-en-href="/" data-en-aria="切换到中文" {al("Switch to English", "Switch to English")}><span lang="en" data-en="中文">EN</span></a>

<main id="top">
  <div class="shell dp-wrap nf-wrap">
    <article class="dp-card nf-card">
      <img src="/assets/404-torn-ticket.webp" alt="" class="nf-emblem" width="400" height="243" decoding="async">
      <span class="nf-code" aria-hidden="true">404 · NOT FOUND</span>
      <h1 class="nf-h1" data-en="This page is gone">这个页面被薅走了</h1>
      <p class="nf-lead" data-en="This page is gone. Try the homepage, the search box, a category, or the archive of ended offers.">链接可能已经过期、改名，或者那条活动已经下架归档。下面几条路都能回到在架的情报。</p>
      <p class="nf-lead-en" lang="en" data-en-hide>This page is gone. Try the homepage, the search box, a category, or the archive of ended offers.</p>
      <ul class="nf-links">
        <li><a class="nf-link nf-primary" href="/" data-en-href="/en/" data-en="Back to home">{e("回到首页")}</a></li>
        <li><a class="nf-link" href="/#search" data-en-href="/en/#search" data-en="Search">{e("站内搜索")}</a></li>
        <li><a class="nf-link" href="/en/" hreflang="en" lang="en" data-en-href="/" data-en="中文">English</a></li>
        <li><a class="nf-link" href="/archive/" data-en-href="/en/archive/" data-en="{e(U["mod_archive"][1])}">{e("怀旧小屋")}</a></li>
      </ul>
      <div class="nf-cats">
        <h2 data-en="Browse by category">按分类逛</h2>
        <div class="nf-chips">{chips}</div>
      </div>
    </article>
  </div>
</main>

<footer>
  <div class="shell foot-line">
    <span class="foot-brand">{ui('foot_brand', y=today.year)}</span>
    {legal_footer("zh")}
    {icp_footer()}
  </div>
</footer>

<template id="nf-foot-en">{en_foot}</template>
{nf_script}
{consent_js()}
</body>
</html>
"""


def write_404_page(today) -> int:
    """写根目录 404.html（只有这一份，英文路径的 404 也由它接住）。"""
    out = ROOT / "404.html"
    out.write_text(compact_html(render_404_page(today)), encoding="utf-8")
    return 1


def write_score_explain(deals: list[dict], en_map: dict, today) -> int:
    """构建时输出内部回测表 `reports/score_explain.csv`（每次构建都重写）。

    列：id、标题、分类、V、U、A、E、G、H、T、L、R_t、Vote、Fresh、S、分类内名次。
    改公式后拿两版的前 20 名直接对比，就是回测；分数本身不在页面上显示。
    只落在 `reports/` 下：不进 sitemap、没有任何页面链接、也不进仓库
    （.gitignore 忽略 + robots.txt 屏蔽，双保险）。
    """
    SCORE_REPORT.parent.mkdir(parents=True, exist_ok=True)
    active = [d for d in deals if d.get("status") != "expired"]
    rows: list[list[str]] = []
    for slug in CAT_META:
        ordered = order_category_deals([d for d in active if d.get("category") == slug], slug, today)
        for rank, deal in enumerate(ordered, 1):
            sc = score_deal(deal, today)
            en = en_map.get(deal["id"], {})
            title = str(deal.get("title") or en.get("title") or "")
            rows.append(
                [deal["id"], title, slug]
                + [str(sc[k]) for k in ("tier", "cost_t", "kyc_t", "far", "stale", "backlog", "VB", "soon", "U", "vote")]
                + [f"{sc['S']:.2f}", str(rank)]
            )
    with SCORE_REPORT.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(
            ["id", "title", "category", "tier", "cost_t", "kyc_t", "far", "stale", "backlog",
             "value_tier", "soon", "utility", "vote", "S", "rank_in_category"]
        )
        writer.writerows(rows)
    return len(rows)


def explain_scoring(deals: list[dict], today) -> None:
    """--explain：按分类打印前 12 名及全部因子，并写 build/score_debug.csv。"""
    out_dir = ROOT / "build"
    out_dir.mkdir(exist_ok=True)
    cols = ["category", "rank", "id", "S", "tier", "cost_t", "kyc_t", "far", "stale", "backlog", "VB", "soon", "U", "vote", "value_expected"]
    rows = [",".join(cols)]
    active = [d for d in deals if d.get("status") != "expired"]
    print(f"\n== 打分解释（Vote 全站 {VOTE_TOTAL} 票，满 100 票才生效）==")
    for slug in CAT_META:
        ordered = order_category_deals([d for d in active if d.get("category") == slug], slug, today)
        print(f"\n-- {slug}（{len(ordered)} 条）")
        for i, deal in enumerate(ordered, 1):
            sc = score_deal(deal, today)
            rows.append(
                ",".join(
                    [slug, str(i), deal["id"]]
                    + [f"{sc['S']:.1f}"] + [str(sc[k]) for k in ("tier", "cost_t", "kyc_t", "far", "stale", "backlog", "VB", "soon", "U", "vote")]
                    + [f"{value_expected(deal):g}"]
                )
            )
            if i <= 12:
                print(
                    f"  {i:2d}. 层{sc['tier']} 档{VALUE_TIERS[sc['VB']]} 临期{sc['soon']} 刚需{sc['U']}"
                    f" | {deal['title'][:66]}"
                )
    (out_dir / "score_debug.csv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"\n  明细已写入 build/score_debug.csv（{len(rows) - 1} 行）")


if __name__ == "__main__":
    main()
