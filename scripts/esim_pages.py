#!/usr/bin/env python3
"""eSIM 比价专区（P1）· 国家页生成器

把 data/esim/ 里的行情 + 人工表 + 人工内容渲染成 /en/esim/{country}/index.html，
并把新页写进 sitemap（新增 sitemap-esim.xml + 在根 sitemap index 里加一条）。

它不碰任何现有页面：只写 en/esim/** 与 sitemap-esim.xml，根 sitemap.xml 只做「追加一条 <sitemap>」。

用法：
  python3 scripts/esim_pages.py                 # 生成 countries.json 里 enabled 的国家页 + /en/esim/ 入口页
  python3 scripts/esim_pages.py --country japan
  python3 scripts/esim_pages.py --check-only    # 只跑闸门与体检，不写文件

薄页闸门（规格 §6）：某国有可比固定流量套餐的品牌 < min_brands（默认 4）→ 不出这一页，
只留一张 noindex 的「coming soon」；已存在的页面文件会被删掉，避免旧价长期挂着。
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import build_site as B  # noqa: E402  —— 复用站点壳：顶栏 / 页脚 / 广告位 / 图标 / 文案
import common as C      # noqa: E402

ROOT = HERE.parent
DATA = ROOT / "data" / "esim"
PLANS = DATA / "plans.json"
REPORT = DATA / "fetch-report.json"
COUNTRIES = DATA / "countries.json"
REGIONS = DATA / "regions.json"
BRANDS = DATA / "brands.json"
MANUAL_DIR = DATA / "manual"
CONTENT_DIR = DATA / "content"
OUT_DIR = ROOT / "en" / "esim"
SITEMAP_ESIM = ROOT / "sitemap-esim.xml"

E = B.e
SIZE_BUCKETS = (1, 3, 5, 10, 20, 30, 50)
DEFAULT_MIN_BRANDS = 4
STALE_DAYS = 7          # 超过这么多天的价格不再参与「最便宜」挑选，行上标 stale


# ---------------------------------------------------------------- 读数据

def load_json(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return default
    except json.JSONDecodeError as exc:
        raise SystemExit(f"{path} 不是合法 JSON：{exc}")


def _num(value, cast=float):
    text = str(value or "").strip()
    if not text:
        return None
    try:
        return cast(float(text))
    except ValueError:
        return None


def _bool(value) -> bool:
    return str(value or "").strip().lower() in ("1", "true", "yes", "y")


def derive(row: dict) -> dict:
    """补齐 price_usd / usd_per_gb / usd_per_day（人工表与自动源同一套算术）。"""
    price_usd = _num(row.get("price_usd"))
    if price_usd is None:
        price = _num(row.get("price")) or 0.0
        row["price_usd"] = round(price, 2)   # 人工表里 price 已经是 USD
    data_gb = _num(row.get("data_gb"))
    days = _num(row.get("validity_days"), int)
    if data_gb and row.get("price_usd"):
        row["usd_per_gb"] = round(row["price_usd"] / data_gb, 2)
    if days and row.get("price_usd"):
        row["usd_per_day"] = round(row["price_usd"] / days, 2)
    return row


def load_manual(country: str) -> list[dict]:
    rows: list[dict] = []
    if not MANUAL_DIR.is_dir():
        return rows
    for path in sorted(MANUAL_DIR.glob("*.csv")):
        with path.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            expected = len(reader.fieldnames or [])
            for lineno, rec in enumerate(reader, 2):
                # 列数对不上 = 少写/多写一个逗号，DictReader 会把后面整排字段左移，
                # checked_at 会变成备注文字（2026-12-15 真踩过）。宁可整页不出，也不拿错位的价上线。
                if expected and len(rec) != expected or None in rec:
                    raise SystemExit(
                        f"{path.name} 第 {lineno} 行列数不对（表头 {expected} 列）：逗号没转义或空位漏写，先修表再构建"
                    )
                if (rec.get("country") or "").strip() != country:
                    continue
                rows.append(
                    derive(
                        {
                            "brand": (rec.get("brand") or "").strip(),
                            "brand_slug": (rec.get("brand") or "").strip().lower(),
                            "plan_id": (rec.get("plan_id") or "").strip(),
                            "country": country,
                            "country_name": (rec.get("country_name") or "").strip(),
                            "country_iso": (rec.get("country_iso") or "").strip(),
                            "scope": (rec.get("scope") or "local").strip(),
                            "plan_name": (rec.get("plan_name") or "").strip(),
                            "data_gb": _num(rec.get("data_gb")),
                            "unlimited": _bool(rec.get("unlimited")),
                            "validity_days": _num(rec.get("validity_days"), int),
                            "price": _num(rec.get("price")) or 0.0,
                            "currency": (rec.get("currency") or "USD").strip(),
                            "price_usd": None,
                            "list_price_usd": _num(rec.get("list_price")),
                            "full_speed_gb_per_day": _num(rec.get("full_speed_gb_per_day")),
                            "throttled_kbps": _num(rec.get("throttled_kbps"), int),
                            "fup": (rec.get("fup") or "").strip() or None,
                            "networks": [n for n in (rec.get("networks") or "").split(";") if n.strip()],
                            "hotspot": (rec.get("hotspot") or "").strip() or None,
                            "phone_number": _bool(rec.get("phone_number")),
                            "source_url": (rec.get("source_url") or "").strip(),
                            "source_kind": "manual",
                            "checked_at": (rec.get("checked_at") or "").strip(),
                            "status": "live",
                            "coverage": (rec.get("coverage") or "").strip() or None,
                            "note": (rec.get("note") or "").strip(),
                        }
                    )
                )
    return rows


def load_plans(country: str) -> list[dict]:
    auto = [
        r
        for r in load_json(PLANS, [])
        if isinstance(r, dict) and r.get("country") == country and r.get("status") == "live"
    ]
    rows = [derive(r) for r in auto] + load_manual(country)
    seen: set[str] = set()
    out = []
    for row in rows:
        pid = str(row.get("plan_id") or "")
        if not pid or pid in seen:
            continue
        if row.get("usd_per_gb") is None and not row.get("unlimited"):
            continue  # 没有数据量的固定包不成行
        seen.add(pid)
        out.append(row)
    return out


def _today_iso() -> str:
    """今天（北京时间，随 CLMOW_NOW 钉死）。"""
    from common import today_local
    return today_local().isoformat()


def checked_day(rows: list[dict]) -> str:
    stamps = []
    for row in rows:
        raw = str(row.get("checked_at") or "")
        m = re.match(r"^(\d{4})-(\d{2})-(\d{2})", raw)
        if m:
            stamps.append(date(int(m.group(1)), int(m.group(2)), int(m.group(3))))
    return max(stamps).isoformat() if stamps else _today_iso()


def span_days(rows: list[dict]) -> tuple[str, str]:
    """页面那批行的读价日期范围（最早, 最晚）。"""
    days = []
    for row in rows:
        m = re.match(r"^(\d{4})-(\d{2})-(\d{2})", str(row.get("checked_at") or ""))
        if m:
            days.append(date(int(m.group(1)), int(m.group(2)), int(m.group(3))))
    if not days:
        return (_today_iso(), _today_iso())
    return (min(days).isoformat(), max(days).isoformat())


def human_day(iso: str) -> str:
    day = date.fromisoformat(iso)
    return f"{day.day} {B._MONTHS_EN[day.month - 1]} {day.year}"


# ---------------------------------------------------------------- 归组

def build_model(country: dict, rows: list[dict], brand_meta: dict) -> dict:
    today = B.today_local()
    for row in rows:
        m = re.match(r"^(\d{4})-(\d{2})-(\d{2})", str(row.get("checked_at") or ""))
        if m:
            day = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
            row["age_days"] = max(0, (today - day).days)
        else:
            row["age_days"] = None
        row["stale"] = row["age_days"] is None or row["age_days"] > STALE_DAYS

    # 排序与「最便宜」只用新鲜行：旧价可以展示，但不能被当成今天的答案（Hark 12-15 审读 blocker 2）
    fresh = [r for r in rows if not r["stale"]]
    fixed = [r for r in fresh if not r.get("unlimited") and r.get("data_gb")]
    unl = [r for r in fresh if r.get("unlimited")]

    # 每个品牌最便宜的一档（按每 GB），用来排「每 GB 最便宜」
    brand_best: dict[str, dict] = {}
    for row in fixed:
        key = row["brand_slug"]
        cur = brand_best.get(key)
        if cur is None or (row["usd_per_gb"], row["price_usd"]) < (cur["usd_per_gb"], cur["price_usd"]):
            brand_best[key] = row
    ranked = sorted(brand_best.values(), key=lambda r: (r["usd_per_gb"], r["price_usd"]))

    # 每个流量档最便宜的一档 + 亚军
    size_best = []
    for size in SIZE_BUCKETS:
        pool = sorted(
            [r for r in fixed if abs(float(r["data_gb"]) - size) < 1e-6],
            key=lambda r: (r["price_usd"], -int(r["validity_days"] or 0)),
        )
        if not pool:
            continue
        size_best.append({"size": size, "best": pool[0], "next": pool[1] if len(pool) > 1 else None})

    def pick_unlimited(days: int) -> list[dict]:
        """同一有效期的不限量对比（每品牌一档，按每天价排）。"""
        pool = [r for r in unl if int(r["validity_days"] or 0) == days]
        best: dict[str, dict] = {}
        for row in pool:
            key = row["brand_slug"]
            if key not in best or row["usd_per_day"] < best[key]["usd_per_day"]:
                best[key] = row
        return sorted(best.values(), key=lambda r: r["usd_per_day"])

    long_stay: dict[str, dict] = {}
    for row in unl:
        if int(row["validity_days"] or 0) < 15:
            continue
        key = row["brand_slug"]
        if key not in long_stay or row["usd_per_day"] < long_stay[key]["usd_per_day"]:
            long_stay[key] = row

    per_gb_values = sorted(r["usd_per_gb"] for r in ranked)
    if per_gb_values:
        mid = len(per_gb_values) // 2
        median = (
            per_gb_values[mid]
            if len(per_gb_values) % 2
            else round((per_gb_values[mid - 1] + per_gb_values[mid]) / 2, 2)
        )
    else:
        median = None
    unl_any = sorted(unl, key=lambda r: r["usd_per_day"])
    brands_live = sorted({r["brand_slug"] for r in rows})

    return {
        "country": country,
        "rows": rows,
        "fixed": fixed,
        "unlimited": unl,
        "ranked": ranked,
        "size_best": size_best,
        "unl_7": pick_unlimited(7),
        "unl_long": sorted(long_stay.values(), key=lambda r: r["usd_per_day"]),
        "best": ranked[0] if ranked else None,
        "median": median,
        "unl_cheapest": unl_any[0] if unl_any else None,
        "brands_live": brands_live,
        "brand_meta": brand_meta,
        "checked": checked_day(fresh) if fresh else checked_day(rows),
        "checked_oldest": checked_day(fresh) if fresh else checked_day(rows),
        "checked_span": span_days(rows),
        "manual_rows": sum(1 for r in rows if r.get("source_kind") == "manual"),
        "stale_rows": sum(1 for r in rows if r.get("stale")),
        "fresh_rows": len(fresh),
    }


def gate(model: dict, country: dict) -> list[str]:
    """返回不放行的原因；空 = 通过。

    品牌数按「这一页出现的所有品牌」算（全球包里 Maya / Holafly 只有无限量，也是可选项），
    但另外要求至少 2 家能按每 GB 比——否则这一页没有「比价」可言。
    """
    reasons = []
    min_brands = int(country.get("min_brands") or DEFAULT_MIN_BRANDS)
    brands_here = len({brand_slug_of(r) for r in model["rows"]})
    if brands_here < min_brands:
        reasons.append(f"该页品牌 {brands_here} 家 < 闸门 {min_brands} 家")
    if len(model["ranked"]) < 2:
        reasons.append(f"能按每 GB 比的只有 {len(model['ranked'])} 家（至少 2 家）")
    if not model["size_best"]:
        reasons.append("没有任何固定流量档可比")
    if model["manual_rows"] and model["manual_rows"] == len(model["rows"]):
        reasons.append("全部价格都来自人工表，自动源一条没有")
    if not model["fresh_rows"]:
        reasons.append(f"没有一条价格在 {STALE_DAYS} 天内读过，整页都是旧价")
    return reasons


# ---------------------------------------------------------------- 渲染小件

def money(value, digits: int = 2) -> str:
    try:
        return f"${float(value):,.{digits}f}"
    except (TypeError, ValueError):
        return "—"


def per_gb(value) -> str:
    return f"{money(value)}<small>/GB</small>"


def per_day(value) -> str:
    return f"{money(value)}<small>/day</small>"


def fav(slug: str, meta: dict) -> str:
    domain = (meta.get(slug) or {}).get("domain") or ""
    path = ROOT / "assets" / "fav" / f"{domain}.webp"
    name = (meta.get(slug) or {}).get("name") or slug
    if domain and path.exists():
        return (
            f'<img class="fav" src="/assets/fav/{E(domain)}.webp" width="22" height="22" '
            f'alt="{E(name)}" loading="lazy" decoding="async">'
        )
    return ""


def brand_slug_of(row: dict) -> str:
    return str(row.get("brand_slug") or row.get("brand") or "").lower()


def src_tag(row: dict) -> str:
    kind = str(row.get("source_kind") or "")
    label = "auto" if kind.startswith("html") else "by hand"
    return f'<span class="cmp-src">{label}</span>'


def net_note(row: dict) -> str:
    nets = [n for n in (row.get("networks") or []) if n]
    return " · ".join(nets[:3])


def prov_cell(row: dict, meta: dict, sub: str = "") -> str:
    slug = brand_slug_of(row)
    name = (meta.get(slug) or {}).get("name") or row.get("brand") or slug
    small = sub or row.get("coverage") or net_note(row)
    return (
        f'<span class="cmp-prov">{fav(slug, meta)}'
        f'<span><b>{E(name)}</b>{src_tag(row)}{stale_tag(row)}'
        f'{f"<small>{E(small)}</small>" if small else ""}</span></span>'
    )


def plan_cell(row: dict) -> str:
    if row.get("unlimited"):
        data = "<b>Unlimited</b>"
    else:
        data = f"<b>{float(row['data_gb']):g} GB</b>"
    days = int(row.get("validity_days") or 0)
    tail = f" · {days} days" if days else ""
    note = ""
    if row.get("phone_number"):
        note += ' <span class="cmp-src">+calls</span>'
    if row.get("list_price_usd") and float(row["list_price_usd"]) > float(row["price_usd"]):
        note += f' <span class="cmp-src">was {money(row["list_price_usd"])}</span>'
    return f'<span class="cmp-plan">{data}{E(tail)}{note}</span>'


def stale_tag(row: dict) -> str:
    """超过 STALE_DAYS 没读到的行：保留展示但写清几天前的价，不参与「最便宜」。"""
    if not row.get("stale"):
        return ""
    age = row.get("age_days")
    label = f"stale · {age} days old" if age else "stale · date unknown"
    return f'<span class="cmp-src is-stale">{label}</span>'


def row_html(row: dict, meta: dict, *, rank: int | None, is_best: bool, unit: str, sub: str = "") -> str:
    cls = "cmp-row"
    cols = ""
    if rank is not None:
        cols += f'<span class="cmp-rank">{rank}</span>'
    else:
        cls += " is-4"
    if is_best:
        cls += " is-best"
    unit_html = per_gb(row.get("usd_per_gb")) if unit == "gb" else per_day(row.get("usd_per_day"))
    return (
        f'<div class="{cls}">{cols}'
        f'{prov_cell(row, meta, sub)}'
        f'{plan_cell(row)}'
        f'<span class="cmp-price">{money(row.get("price_usd"))}</span>'
        f'<span class="cmp-unit">{unit_html}</span></div>'
    )


def brands_n(model: dict) -> int:
    return len({brand_slug_of(r) for r in model["rows"]})


def brand_dates(model: dict) -> str:
    """页头那行「Airalo prices checked 15 Dec · Yesim prices checked 15 Dec …」，
    照 roamingscanner 的写法：哪个品牌的价是什么时候读的，一行说清（取该品牌最新一条）。"""
    latest: dict[str, date] = {}
    for row in model["rows"]:
        m = re.match(r"^(\d{4})-(\d{2})-(\d{2})", str(row.get("checked_at") or ""))
        if not m:
            continue
        day = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        slug = brand_slug_of(row)
        if slug not in latest or day > latest[slug]:
            latest[slug] = day
    items = []
    for slug, day in sorted(latest.items(), key=lambda kv: -kv[1].toordinal()):
        name = (model["brand_meta"].get(slug) or {}).get("name", slug.title())
        items.append(f"{E(name)} prices checked {day.day} {B._MONTHS_EN[day.month - 1]}")
    return f'<p class="cmp-note cmp-fresh">{" · ".join(items)}</p>' if items else ""


def head_note(model: dict) -> str:
    brands = brands_n(model)
    plans = len(model["rows"])
    first, last = model["checked_span"]
    if first == last:
        day = human_day(last)
    else:
        a, b = date.fromisoformat(first), date.fromisoformat(last)
        day = (
            f"{a.day}–{human_day(last)}" if a.month == b.month
            else f"{human_day(first)} – {human_day(last)}"
        )
    stale = model["stale_rows"]
    return (
        f'<span class="cat-count">{brands} providers · {plans} plans</span>'
        f'<span class="cat-dot" aria-hidden="true">·</span>'
        f'<span>Prices read {day}</span>'
        f'<span class="cat-dot" aria-hidden="true">·</span><span>USD per plan</span>'
        + (
            f'<span class="cat-dot" aria-hidden="true">·</span>'
            f'<span>{stale} row{"s" if stale != 1 else ""} older than {STALE_DAYS} days, not used for the picks</span>'
            if stale else ""
        )
    )


# ---------------------------------------------------------------- Live deals

def deal_cards(country: str, content: dict, today: date) -> tuple[str, int]:
    """从 bricksub 现有 eSIM 条目里挑与这个国家相关的在架条目，用分类页同一套卡片。"""
    deals = load_json(ROOT / "data" / "deals.json", [])
    en = load_json(ROOT / "data" / "deals_en.json", {})
    if not isinstance(deals, list):
        return "", 0
    words = [str(w).lower() for w in (content.get("deals_keywords") or []) if str(w).strip()]
    limit = int(content.get("deals_limit") or 4)
    picked = []
    for deal in deals:
        if not isinstance(deal, dict) or deal.get("category") != "esim":
            continue
        if deal.get("status") == "expired":
            continue
        blob = " ".join(
            str(deal.get(k) or "") for k in ("title", "regions", "highlight", "conditions")
        ).lower()
        blob += " " + str((en.get(deal.get("id")) or {}).get("title") or "").lower()
        if words and not any(w in blob for w in words):
            continue
        picked.append(deal)

    def specific(deal: dict) -> int:
        """本国/本区专属条目排前面，全球兜底条目排后面。

        哪些词算「本国专属」写在 content 的 deals_own_words 里（国名词在前）。
        没写就沿用 P1 的日本默认值——这样 P1 已上线的日本页与全球页重渲后一个字节不变，
        而新国家页各用自己的词（否则土耳其页会把日本情报排第一）。
        """
        blob = " ".join(str(deal.get(k) or "") for k in ("title", "regions")).lower()
        own = [str(w).lower() for w in (content.get("deals_own_words") or [country, "japan", "日本"]) if str(w).strip()]
        return 0 if any(w in blob for w in own) else 1

    # 本国专属条目排前面，全球/区域条目兜底；同类里按入库时间倒序（两次稳定排序）
    picked.sort(key=lambda d: d.get("added_at") or d.get("added") or "", reverse=True)
    picked.sort(key=specific)
    picked = picked[:limit]
    if not picked:
        return "", 0
    rows = "".join(B.cat_row(deal, en.get(deal.get("id")) or {}, "en", today) for deal in picked)
    return f'<ul class="cat-list">{rows}</ul>', len(picked)


# ---------------------------------------------------------------- 页面

def page_url(country_slug: str) -> str:
    return C.SITE_URL + f"en/esim/{country_slug}/"


def render_country(country: dict, model: dict, content: dict, today: date,
                   peers: list[dict] | None = None) -> str:
    B.set_lang("en")
    slug = country["slug"]
    meta = model["brand_meta"]
    url = page_url(slug)
    seo_title = B.titled(content["title_body"], True)
    desc = content["description"].strip()
    checked_human = human_day(model["checked"])
    best = model["best"]
    unl = model["unl_cheapest"]

    stats = [
        (
            "Cheapest per GB",
            per_gb(best["usd_per_gb"]) if best else "—",
            f'{(meta.get(brand_slug_of(best)) or {}).get("name", best["brand"]) if best else ""} · '
            f'{float(best["data_gb"]):g} GB for {int(best["validity_days"])} days' if best else "",
            True,
        ),
        (
            "Median of the field",
            per_gb(model["median"]) if model["median"] else "—",
            f"{len(model['ranked'])} providers with fixed-data plans",
            False,
        ),
        (
            "Unlimited, from",
            per_day(unl["usd_per_day"]) if unl else "—",
            f'{(meta.get(brand_slug_of(unl)) or {}).get("name", unl["brand"]) if unl else ""} · '
            f'{money(unl["price_usd"])} for {int(unl["validity_days"])} days' if unl else "",
            False,
        ),
    ]
    stats_html = "".join(
        f'<div class="cmp-stat{" is-best" if is_best else ""}"><span>{E(label)}</span><b>{value}</b>'
        f'<em>{note}</em></div>'
        for label, value, note, is_best in stats
    )

    # 结论句由数据现算（价格会漂，写死在文案里迟早变假）
    # 5 GB / 30 天这一句取「最便宜的那张」：原来取的是列表里第一张，
    # 会在同一页上跟「每个流量档最便宜」的表抳（日本页曾出现文案说 Yesim $9.68、表里 Nomad $9.00）。
    five_pool = [r for r in model["fixed"] if abs(float(r["data_gb"]) - 5) < 1e-6 and int(r["validity_days"] or 0) >= 30]
    five = min(five_pool, key=lambda r: r["price_usd"], default=None)
    verdict_bits = []
    if best:
        verdict_bits.append(
            f'The cheapest plan on this page is '
            f'{(meta.get(brand_slug_of(best)) or {}).get("name", best["brand"])}\u2019s '
            f'{float(best["data_gb"]):g} GB for {money(best["price_usd"])} '
            f'({money(best["usd_per_gb"])} a GB)'
        )
    if five:
        verdict_bits.append(
            f'the cheapest 5 GB over 30 days is '
            f'{(meta.get(brand_slug_of(five)) or {}).get("name", five["brand"])} at {money(five["price_usd"])}'
        )
    if unl:
        verdict_bits.append(f'unlimited starts at {money(unl["usd_per_day"])} a day')
    verdict = ""
    if verdict_bits:
        verdict = "<strong>" + verdict_bits[0][0].upper() + verdict_bits[0][1:] + "</strong>"
        if len(verdict_bits) > 1:
            verdict += "; " + "; ".join(verdict_bits[1:]) + "."

    # 1) 每档最便宜
    size_rows = []
    for item in model["size_best"]:
        best_row = item["best"]
        sub = ""
        if item["next"]:
            nxt = item["next"]
            nxt_name = (meta.get(brand_slug_of(nxt)) or {}).get("name", nxt["brand"])
            sub = f'next: {nxt_name} {money(nxt["price_usd"])}'
        size_rows.append(row_html(best_row, meta, rank=None, is_best=item["size"] == model["size_best"][0]["size"], unit="gb", sub=sub))
    size_block = (
        '<div class="cmp-head is-4" aria-hidden="true"><span>Provider</span><span>Plan</span>'
        "<span>Price</span><span>Per GB</span></div>" + "".join(size_rows)
    )

    # 2) 全量固定流量，按每 GB 排
    rank_rows = []
    fresh_fixed = sorted(
        [r for r in model["fixed"] if r["usd_per_gb"] is not None],
        key=lambda r: (r["usd_per_gb"], r["price_usd"]),
    )
    stale_fixed = sorted(
        [r for r in model["rows"] if r.get("stale") and not r.get("unlimited") and r.get("usd_per_gb") is not None],
        key=lambda r: (r["usd_per_gb"], r["price_usd"]),
    )
    for i, row in enumerate(fresh_fixed, 1):
        rank_rows.append(row_html(row, meta, rank=i, is_best=(row is best), unit="gb"))
    for row in stale_fixed:
        rank_rows.append(row_html(row, meta, rank=None, is_best=False, unit="gb", sub="not used for the cheapest picks"))
    rank_block = (
        '<div class="cmp-head" aria-hidden="true"><span>#</span><span>Provider</span><span>Plan</span>'
        "<span>Price</span><span>Per GB</span></div>" + "".join(rank_rows)
    )

    def unl_block(rows: list[dict], unit_label: str) -> str:
        if not rows:
            return '<p class="cmp-note">No plan at this duration on the providers we track.</p>'
        out = []
        for row in rows:
            cap = ""
            full = row.get("full_speed_gb_per_day")
            throttled = row.get("throttled_kbps")
            if full and throttled:
                cap = f"{float(full):g} GB/day at full speed, then ~{int(throttled) / 1000:g} Mbps"
            elif full:
                cap = f"{float(full):g} GB/day at full speed, then slower"
            elif throttled:
                cap = f"throttled to ~{int(throttled) / 1000:g} Mbps"
            else:
                cap = "full-speed cap not published"
            out.append(row_html(row, meta, rank=None, is_best=row is rows[0], unit="day", sub=cap))
        return (
            '<div class="cmp-head is-4" aria-hidden="true"><span>Provider</span><span>Plan · speed cap</span>'
            f"<span>Price</span><span>{E(unit_label)}</span></div>" + "".join(out)
        )

    fresh_line = brand_dates(model)
    deals_html, deals_n = deal_cards(slug, content, today)
    ads_html = B.detail_ads_html("esim", "en")

    faq_html = "".join(f"<dt>{E(q['q'])}</dt><dd>{E(q['a'])}</dd>" for q in content.get("faq") or [])
    notes_html = "".join(f"<li>{E(n)}</li>" for n in content.get("notes") or [])

    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebPage",
                "@id": url + "#page",
                "url": url,
                "name": seo_title,
                "description": desc,
                "inLanguage": "en",
                "dateModified": model["checked"],
                "isPartOf": {"@type": "WebSite", "@id": B.SITE_WEB_ID},
                "publisher": {"@type": "Organization", "name": B.SITE_WEB_NAME, "url": C.SITE_URL},
            },
            {
                "@type": "BreadcrumbList",
                "@id": url + "#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Home", "item": C.SITE_URL + "en/"},
                    {"@type": "ListItem", "position": 2, "name": "eSIM price guide", "item": C.SITE_URL + "en/esim/"},
                    {"@type": "ListItem", "position": 3, "name": country["name"], "item": url},
                ],
            },
            {
                "@type": "FAQPage",
                "@id": url + "#faq",
                "url": url,
                "inLanguage": "en",
                "isPartOf": {"@id": url + "#page"},
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q["q"],
                        "acceptedAnswer": {"@type": "Answer", "text": q["a"]},
                    }
                    for q in content.get("faq") or []
                ],
            },
        ],
    }

    manual_note = (
        "Machine-read rows were read from the provider's own page on "
        f"{checked_human}; hand-checked rows were copied from the provider's page on the same day. "
        if model["manual_rows"]
        else f"All rows were read from the providers' own pages on {checked_human}. "
    )

    # 同族内链（2026-12-16 SEO 结构三条之三）：国家页 ↔ 自己的天数页 ↔ 全球页。
    # 改之前国家页到自己的天数页是 0 条（天数页单向指回国家页）。只加链接：用天数页
    # 「Other trip lengths」那套 dp-sec + cat-list，不新增样式、不挪现有块。
    multi = [c for c in (peers or []) if str(c.get("scope")) in ("global", "regional")]
    local = [c for c in (peers or []) if str(c.get("scope")) not in ("global", "regional")]
    is_multi = any(c is country for c in multi)
    slug_e = E(country["slug"])
    name_e = E(country["name"])
    hub_note = '<p class="cmp-note"><a href="/en/esim/">All eSIM price pages, by country and region ›</a></p>'
    peer_links = ""
    if not is_multi:
        # 单国页 → 自己的天数页（国家×天数页目前只有日本开通，其余国家不出这一段）
        trip_items = "".join(
            f'<li><a href="/en/esim/{slug_e}/{int(d)}-days/">{int(d)} days in {name_e}</a></li>'
            for d in (country.get("durations") or [])
        )
        if trip_items:
            peer_links += (
                '<section class="dp-sec">'
                '<h2>By trip length</h2>'
                '<p>The same prices, cut to the length of the stay: each page works out how much data '
                'that many days needs and which plan covers it without paying for gigabytes you will not use.</p>'
                f'<ul class="cat-list">{trip_items}</ul>'
                '</section>'
            )
        globals_ = [c for c in multi if str(c.get("scope")) == "global"]
        if globals_:
            g_items = "".join(
                f'<li><a href="/en/esim/{E(c["slug"])}/">{E(c["name"])} plans</a></li>' for c in globals_
            )
            peer_links += (
                '<section class="dp-sec">'
                '<h2>Crossing borders on the same trip?</h2>'
                f'<p>A plan bought for {name_e} stops working at the border, and you pay again at every stop. '
                'These pages price one eSIM for a whole route, read on the same day as this one.</p>'
                f'<ul class="cat-list">{g_items}</ul>'
                f'{hub_note}'
                '</section>'
            )
    elif str(country.get("scope")) == "global":
        # 全球页 → 各单国页 + 区域包，双向闭环（单国页只链全球页，链区域包会跑题）
        c_items = "".join(
            f'<li><a href="/en/esim/{E(c["slug"])}/">{E(c["name"])} eSIM prices</a></li>' for c in local
        )
        r_items = "".join(
            f'<li><a href="/en/esim/{E(c["slug"])}/">{E(c["name"])} plans</a></li>'
            for c in multi if str(c.get("scope")) == "regional"
        )
        peer_links += (
            '<section class="dp-sec">'
            '<h2>Country plans, if the trip stays in one place</h2>'
            '<p>A global pack is only worth it when the route crosses borders: per gigabyte it costs more '
            'than a country plan, and a country page usually has a cheaper fit for one destination.</p>'
            f'<ul class="cat-list">{c_items}</ul>'
            + (f'<p class="cmp-note">Packs for one region:</p><ul class="cat-list">{r_items}</ul>' if r_items else '')
            + f'{hub_note}'
            '</section>'
        )
    else:
        # 区域包页 → 全球页 + 索引（没有可靠的「这个国家属哪个区」映射，就不乱挂单国页）
        globals_ = [c for c in multi if str(c.get("scope")) == "global"]
        g_items = "".join(
            f'<li><a href="/en/esim/{E(c["slug"])}/">{E(c["name"])} plans</a></li>' for c in globals_
        )
        peer_links += (
            '<section class="dp-sec">'
            '<h2>Longer than one region?</h2>'
            '<p>A regional pack stops at its own border. If the route crosses continents as well, the global '
            'pages price one eSIM for the whole way.</p>'
            f'<ul class="cat-list">{g_items}</ul>'
            f'{hub_note}'
            '</section>'
        )

    return f"""<!DOCTYPE html>
<html lang="en" data-lang="en" data-today="{today.isoformat()}" data-consent-required="{B.CONSENT_REQUIRED}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content">
{B.security_meta()}
<title>{E(seo_title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="author" content="CLMOW">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#FAF4EC">
<link rel="canonical" href="{url}">

<meta property="og:type" content="website">
<meta property="og:site_name" content="{B.SITE_WEB_NAME}">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{E(seo_title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{C.OG_IMAGE_EN}?v={B.OG_IMAGE_VER}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:alt" content="{E(seo_title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(seo_title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{C.OG_IMAGE_EN}?v={B.OG_IMAGE_VER}">

<link rel="icon" href="/favicon.ico?v=2" sizes="any">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16x16.png?v=2">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32x32.png?v=2">
<link rel="icon" type="image/png" sizes="48x48" href="/assets/favicon-48x48.png?v=2">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png?v=2">
<link rel="manifest" href="/manifest.webmanifest?v=2">
<link rel="stylesheet" href="/assets/css/style.min.css?v={B.asset_ver('assets/css/style.min.css')}">
<link rel="stylesheet" href="/assets/css/detail.min.css?v={B.asset_ver('assets/css/detail.min.css')}">
<link rel="stylesheet" href="/assets/css/esim-cmp.css?v={B.asset_ver('assets/css/esim-cmp.css')}">
{B.consent_css_link()}

<script type="application/ld+json">
{B.ld_json(ld)}
</script>
{B.adsense_head()}
</head>
<body class="dp esim-cmp">

{B.sprite_svg()}
{B.vector_defs()}

<header class="topbar">
  <div class="shell topbar-in">
    <a class="brand" href="/en/" aria-label="CLMOW home">
      <picture class="brand-pic">
        <source srcset="/assets/brand/wordmark-8544e783.webp" type="image/webp">
        <img class="brand-logo" src="/assets/brand/wordmark-2fb5d7b5.png" alt="CLMOW"
             width="333" height="156" decoding="async">
      </picture>
    </a>
    <div class="dp-top">
      {B.dp_guides_pill()}
    </div>
  </div>
</header>
{B.totop_html()}

<main id="top">
<div class="shell dp-wrap">
<nav class="dp-crumbs" aria-label="Breadcrumb">
<a href="/en/">Home</a>
<span class="dp-sep" aria-hidden="true">/</span>
<a href="/en/esim/">eSIM price guide</a>
<span class="dp-sep" aria-hidden="true">/</span>
<span class="dp-cur">{E(country["name"])}</span>
</nav>
<header class="cat-head">
<h1 class="cat-h1"><span class="cat-h1-i" aria-hidden="true">{B.icon("esim")}</span>{E(content["h1"])}</h1>
<p class="cat-meta">{head_note(model)}</p>
{fresh_line}
</header>
<p class="cat-lead">{verdict} {content["lead"]}</p>
<div class="cmp-stats">{stats_html}</div>

<section class="dp-sec">
<h2>The cheapest plan at each data size</h2>
<p>Most people buy too little or too much. These are the cheapest plans on the page at each size, with the runner-up underneath, so you can stop at the size you need.</p>
{size_block}
<p class="cmp-note">Tie-break: cheaper total first, then the longer validity. Per GB is our arithmetic, not the provider's figure.</p>
</section>

{ads_html}

<section class="dp-sec">
<h2>Every fixed-data plan, cheapest per GB first</h2>
<p>The same list the providers publish, in one order. Short validity usually costs more per GB than a 30-day pack, so a 7-day plan can look expensive here even when it is the right buy for a short trip.</p>
{rank_block}
<p class="cmp-note">Per GB = price ÷ data. A row marked <span class="cmp-src">auto</span> is machine-read from the provider's page; <span class="cmp-src">by hand</span> means a person copied it from the provider's page ({model["manual_rows"]} of {len(model["rows"])} rows on this page). A row marked <span class="cmp-src is-stale">stale</span> is older than {STALE_DAYS} days: it stays visible, but it is not used for the cheapest picks above.</p>
</section>

<section class="dp-sec">
<h2>Unlimited, 7 days</h2>
<p>Unlimited plans have no per-GB price because the bill does not change with use. What changes is where each one slows down, which is the part plan lists leave out.</p>
{unl_block(model["unl_7"], "Per day")}
<p class="cmp-note">“Full-speed cap not published” means the provider's own {E(country["name"])} page does not state a daily high-speed allowance — not that there is none.</p>
</section>

<section class="dp-sec">
<h2>Unlimited for a longer stay</h2>
<p>Per-day cost falls with length, so the cheapest daily rate almost always belongs to the longest plan. Compare the same duration when you compare brands.</p>
{unl_block(model["unl_long"], "Per day")}
</section>

{f'<section class="dp-sec"><h2>Live eSIM deals that stack</h2><p>Codes and free trials we track elsewhere on the site, checked today — these are what the price lists above do not show. We do not apply them to the prices above, because a code can stop working at any time.</p><div class="cmp-deals">{deals_html}</div><p class="cmp-note"><a href="/en/category/esim/">All eSIM deals on CLMOW ›</a></p></section>' if deals_n else ''}

<section class="dp-sec">
<h2>How we priced this</h2>
<p>{manual_note}Non-dollar prices were converted at the ECB reference rate of the same day, and the rate is stored with the row. Tax and checkout surcharges are not included.</p>
<ul class="cmp-note">{notes_html}</ul>
<p class="cmp-note">{E(country.get("networks_note") or "")} {E(country.get("esim_devices_note") or "")}</p>
<p class="cmp-note">Spotted a price that no longer matches the provider's page? Tell us and we will re-read it.</p>
</section>

{peer_links}

<section class="cat-faq">
<h2>Questions people ask about {E(country["name"])} eSIMs</h2>
<dl>{faq_html}</dl>
</section>
</div>
</main>

<footer>
  <div class="shell foot-line">
    <span class="foot-brand">{B.ui('foot_brand', y=today.year)}</span>
    {B.legal_footer("en")}
    {B.icp_footer()}
  </div>
</footer>

{B.consent_js()}
</body>
</html>
"""


def pick_for(model: dict, days: int, gb_per_day: float = 1.0, cap_mult: float = 2.0) -> dict | None:
    """N 天、按 gb_per_day 的用法规格挑一张「合适」的：够用、且不买超过 2 倍的量。

    为什么要 cap：「最便宜」在 10 天的行程里会给出 1 GB / 30 天的 $4 套餐——技术上够 10 天，
    实际上没数据可用；而纯按每 GB 排又会推荐 50 GB。这一层就是给「推荐」用的中间解。
    """
    need = gb_per_day * days
    pool = [r for r in model["fixed"] if int(r["validity_days"] or 0) >= days and float(r["data_gb"]) >= need]
    if not pool:
        return None
    near = [r for r in pool if float(r["data_gb"]) <= cap_mult * need] or pool
    return min(near, key=lambda r: (r["price_usd"], r["usd_per_gb"]))


def duration_model(model: dict, days: int) -> dict:
    """某个天数下的「买哪张」：只用有效期够长的行，按需要的数据量算。

    这一页之所以值得单独出：同一批套餐在 5 天和 30 天里排序完全不同，
    而每个数字都是这一页自己算出来的（没有第二页有同一组结果）。
    """
    fixed = [r for r in model["fixed"] if int(r["validity_days"] or 0) >= days]
    # 无限量只取「正好这个天数」的档：30 天的无限量不是 7 天的选项，混进来会误导
    unl = [r for r in model["unlimited"] if int(r["validity_days"] or 0) == days]
    profiles = [(0.5, "Light", "maps, messages, a few photos"), (1.0, "Normal", "plus social and some video"),
                (2.0, "Heavy", "video calls, streaming, hotspot")]
    picks = []
    for gb_per_day, label, note in profiles:
        need = round(gb_per_day * days, 1)
        fit = [r for r in fixed if float(r["data_gb"]) >= need]
        best = min(fit, key=lambda r: (r["price_usd"], -float(r["data_gb"]))) if fit else None
        cheapest_tight = min([r for r in fixed if float(r["data_gb"]) >= need], key=lambda r: r["usd_per_gb"], default=None)
        picks.append({"label": label, "note": note, "need": need, "best": best, "tight": cheapest_tight})
    cheapest_any = min(fixed, key=lambda r: r["price_usd"], default=None)
    # 「最便宜总额」也要能用：下限取 Light 档（0.5 GB/天）的需求，否则 10 天行程会给出 1 GB 的 $4 套餐
    light_need = picks[0]["need"]
    usable = [r for r in fixed if float(r["data_gb"]) >= light_need]
    cheapest_usable = min(usable, key=lambda r: r["price_usd"], default=cheapest_any)
    cheapest_day = min(unl, key=lambda r: r["usd_per_day"], default=None)
    # 矩阵：只留这个天数这一行 —— 每品牌在这一档里最便宜的那张
    per_brand: dict[str, dict] = {}
    for r in fixed:
        b = brand_slug_of(r)
        if b not in per_brand or (r["price_usd"], r["usd_per_gb"]) < (per_brand[b]["price_usd"], per_brand[b]["usd_per_gb"]):
            per_brand[b] = r
    matrix = sorted(per_brand.values(), key=lambda r: r["price_usd"])
    return {
        "days": days,
        "fixed": sorted(fixed, key=lambda r: r["price_usd"]),
        "unlimited": sorted(unl, key=lambda r: r["usd_per_day"]),
        "picks": picks,
        "cheapest_any": cheapest_any,
        "cheapest_usable": cheapest_usable,
        "cheapest_day": cheapest_day,
        "matrix": matrix,
        "recommended": pick_for(model, days) or cheapest_any,
    }


def typical_trip_lines(model: dict) -> list[tuple[int, dict | None]]:
    """页顶三行：一周 / 两周 / 一个月各买哪张最便宜（roamingscanner 那个最省笔墨的块）。"""
    out = []
    for days in (7, 14, 30):
        out.append((days, pick_for(model, days)))
    return out


def render_duration(country: dict, model: dict, days: int, today: date) -> tuple[str, str] | None:
    """一页「去 {国} {N} 天买哪张」。数据不够（≥3 档覆盖）就不出。"""
    dm = duration_model(model, days)
    if len(dm["fixed"]) < 3:
        return None
    meta = model["brand_meta"]
    url = C.SITE_URL + f"en/esim/{country['slug']}/{days}-days/"
    need_note = dm["picks"][1]["need"]
    rec = dm["recommended"] or dm["cheapest_any"]
    brand_name = lambda r: (meta.get(brand_slug_of(r)) or {}).get("name", r["brand"]) if r else ""
    light = dm["picks"][0]
    heavy = dm["picks"][2]
    body_rows = []
    labelled = [
        ("Recommended", rec, "best value at normal use"),
        ("Cheapest total", dm["cheapest_usable"], f"lowest price for a usable amount over {days} days"),
        ("Light use", light["best"], f'{light["need"]:g} GB needed · {light["note"]}'),
        ("Heavy use", heavy["best"], f'{heavy["need"]:g} GB needed · {heavy["note"]}'),
    ]
    seen_rows = set()
    for label, row, note in labelled:
        if not row or row["plan_id"] in seen_rows:
            continue
        seen_rows.add(row["plan_id"])
        body_rows.append(row_html(row, meta, rank=None, is_best=(row is rec), unit="gb", sub=f"{label} · {note}"))
    profiles_html = (
        '<div class="cmp-head is-4" aria-hidden="true"><span>Verdict</span><span>Plan</span>'
        "<span>Price</span><span>Per GB</span></div>" + "".join(body_rows)
    )
    typical = "".join(
        f'<li>Cheapest for {label}: <b>{money(row["price_usd"])}</b> — '
        f'{E((meta.get(brand_slug_of(row)) or {}).get("name", row["brand"]))} '
        f'{float(row["data_gb"]):g} GB / {int(row["validity_days"])} days</li>'
        if row else f'<li>Cheapest for {label}: no plan covers it</li>'
        for label, row in (("a week (7 days)", t[1]) if t[0] == 7 else ("two weeks (14 days)", t[1]) if t[0] == 14 else ("a month (30 days)", t[1]) for t in typical_trip_lines(model))
    )
    typical_html = f'<ul class="cmp-note cmp-typical">{typical}</ul>'
    matrix_html = "".join(row_html(r, meta, rank=None, is_best=(r is dm["matrix"][0]), unit="gb") for r in dm["matrix"])

    def simple_rows(rows: list[dict], unit: str, best: dict | None) -> str:
        out = []
        for r in rows[:6]:
            out.append(row_html(r, meta, rank=None, is_best=(r is best), unit=unit))
        return "".join(out)

    cheapest = dm["cheapest_any"]
    unl = dm["cheapest_day"]
    month = B._MONTHS_EN[today.month - 1]
    # 标题写这一页自己算出来的那个数（Hark 12-15：别 6 页都写同一个品牌名，也不跟人工价漂）
    seo_title = B.titled(
        f"{country['name']} eSIM for {days} days: {float(rec['data_gb']):g} GB from {money(rec['price_usd'])}"
        if rec else f"{country['name']} eSIM for {days} days",
        True,
    )
    desc = (
        f"Going to {country['name']} for {days} days? The {len(dm['fixed'])} plans whose validity covers "
        f"{days} days, sorted, plus what {need_note:g} GB of normal use costs on each one."
    )
    if len(desc) > 156:
        desc = desc[:150].rsplit(" ", 1)[0] + "."
    faq = [
        {
            "q": f"How much data do I need for {days} days in {country['name']}?",
            "a": f"Light use (maps, messages, some photos) is about 0.5 GB a day, so {dm['picks'][0]['need']:g} GB; "
                 f"normal use with social and a little video is about 1 GB a day, so {dm['picks'][1]['need']:g} GB; "
                 f"heavy use with video calls or hotspot is about 2 GB a day, so {dm['picks'][2]['need']:g} GB. "
                 "The table above prices each of those three levels.",
        },
        {
            "q": f"Which is the cheapest plan for {days} days?",
            "a": (f"{rec['brand']} at {money(rec['price_usd'])} for {float(rec['data_gb']):g} GB "
                  f"({int(rec['validity_days'])} days of validity) is what we would buy: it covers normal use for "
                  f"{days} days at the lowest price per gigabyte among the plans that fit. "
                  "If you would rather pay less per gigabyte, the 30-day packs are cheaper per GB but cost more up front."
                  ) if cheapest else "No plan on this page covers that duration.",
        },
        {
            "q": "Can I buy a 30-day plan for a 7-day trip?",
            "a": "Yes, and it is often the cheaper way to get more data: the 30-day packs have a lower price per GB. "
                 "What you lose is nothing — the validity is a maximum, not a minimum, and the clock starts when you connect.",
        },
        {
            "q": "What if I stay longer than planned?",
            "a": "Top-ups are cheaper than a second eSIM on every provider here, and the eSIM stays installed. "
                 "If you are unsure, a plan one size longer than the trip is the safer buy.",
        },
    ]
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebPage", "@id": url + "#page", "url": url, "name": seo_title, "description": desc,
             "inLanguage": "en", "dateModified": model["checked"], "isPartOf": {"@type": "WebSite", "@id": B.SITE_WEB_ID}},
            {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": C.SITE_URL + "en/"},
                {"@type": "ListItem", "position": 2, "name": "eSIM price guide", "item": C.SITE_URL + "en/esim/"},
                {"@type": "ListItem", "position": 3, "name": country["name"], "item": page_url(country["slug"])},
                {"@type": "ListItem", "position": 4, "name": f"{days} days", "item": url},
            ]},
            {"@type": "FAQPage", "@id": url + "#faq", "url": url, "inLanguage": "en",
             "isPartOf": {"@id": url + "#page"},
             "mainEntity": [{"@type": "Question", "name": q["q"],
                             "acceptedAnswer": {"@type": "Answer", "text": q["a"]}} for q in faq]},
        ],
    }
    page = f"""<!DOCTYPE html>
<html lang="en" data-lang="en" data-today="{today.isoformat()}" data-consent-required="{B.CONSENT_REQUIRED}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content">
{B.security_meta()}
<title>{E(seo_title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#FAF4EC">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{B.SITE_WEB_NAME}">
<meta property="og:title" content="{E(seo_title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<link rel="icon" href="/favicon.ico?v=2" sizes="any">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16x16.png?v=2">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32x32.png?v=2">
<link rel="icon" type="image/png" sizes="48x48" href="/assets/favicon-48x48.png?v=2">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png?v=2">
<link rel="manifest" href="/manifest.webmanifest?v=2">
<link rel="stylesheet" href="/assets/css/style.min.css?v={B.asset_ver('assets/css/style.min.css')}">
<link rel="stylesheet" href="/assets/css/detail.min.css?v={B.asset_ver('assets/css/detail.min.css')}">
<link rel="stylesheet" href="/assets/css/esim-cmp.css?v={B.asset_ver('assets/css/esim-cmp.css')}">
{B.consent_css_link()}
<script type="application/ld+json">
{B.ld_json(ld)}
</script>
{B.adsense_head()}
</head>
<body class="dp esim-cmp">
{B.sprite_svg()}
{B.vector_defs()}
<header class="topbar">
  <div class="shell topbar-in">
    <a class="brand" href="/en/" aria-label="CLMOW home">
      <picture class="brand-pic">
        <source srcset="/assets/brand/wordmark-8544e783.webp" type="image/webp">
        <img class="brand-logo" src="/assets/brand/wordmark-2fb5d7b5.png" alt="CLMOW"
             width="333" height="156" decoding="async">
      </picture>
    </a>
    <div class="dp-top">{B.dp_guides_pill()}</div>
  </div>
</header>
{B.totop_html()}
<main id="top">
<div class="shell dp-wrap">
<nav class="dp-crumbs" aria-label="Breadcrumb">
<a href="/en/">Home</a><span class="dp-sep" aria-hidden="true">/</span>
<a href="/en/esim/">eSIM price guide</a><span class="dp-sep" aria-hidden="true">/</span>
<a href="/en/esim/{E(country['slug'])}/">{E(country['name'])}</a><span class="dp-sep" aria-hidden="true">/</span>
<span class="dp-cur">{days} days</span>
</nav>
<header class="cat-head">
<h1 class="cat-h1">{days} days in {E(country['name'])}: which eSIM to buy</h1>
<p class="cat-meta"><span class="cat-count">{len(dm['fixed'])} plans cover {days} days</span>
<span class="cat-dot" aria-hidden="true">·</span><span>Prices read {human_day(model['checked'])}</span>
<span class="cat-dot" aria-hidden="true">·</span><span>USD per plan</span></p>
{brand_dates(model)}
</header>
<p class="cat-lead">{f'<strong>The cheapest {days}-day option here is ' + E(cheapest['brand']) + ' at ' + money(cheapest['price_usd']) + ' for ' + f"{float(cheapest['data_gb']):g}" + ' GB.</strong>' if cheapest else ''}
The table below answers the part a price list cannot: how much data {days} days actually needs, and which plan covers each level without paying for gigabytes you will not use.</p>
{typical_html}

<section class="dp-sec">
<h2>What {days} days of use looks like</h2>
<p>Three honest usage levels, with the cheapest plan that covers each. Prices are plan totals, not per-day rates.</p>
{profiles_html}
<p class="cmp-note">Data need is our arithmetic (per-day estimate × {days} days), not a provider figure. Per GB is price ÷ data.</p>
</section>

<section class="dp-sec">
<h2>Every provider at {days} days</h2>
<p>One row per provider: its cheapest plan whose validity covers {days} days. Longer packs are included, because a 30-day pack is often cheaper than a 7-day one for the same data.</p>
<div class="cmp-head is-4" aria-hidden="true"><span>Provider</span><span>Plan · network</span><span>Price</span><span>Per GB</span></div>
{matrix_html}
</section>

<section class="dp-sec">
<h2>Unlimited for {days} days</h2>
{f'<div class="cmp-head is-4" aria-hidden="true"><span>Provider</span><span>Plan</span><span>Price</span><span>Per day</span></div>' + simple_rows(dm['unlimited'], 'day', unl) if dm['unlimited'] else f'<p class="cmp-note">No provider on this page sells an unlimited plan of exactly {days} days. <a href="/en/esim/{E(country["slug"])}/">The full {E(country["name"])} list</a> has every duration side by side.</p>'}
</section>

<section class="dp-sec">
<h2>Other trip lengths</h2>
<p>Same providers, same day. The ranking changes with the duration, which is why each one has its own page.</p>
<ul class="cat-list">{"".join(f'<li><a href="/en/esim/{E(country["slug"])}/{d}-days/">{d} days in {E(country["name"])}</a></li>' for d in (country.get("durations") or []) if d != days)}</ul>
<p class="cmp-note"><a href="/en/esim/{E(country['slug'])}/">All {E(country['name'])} plans, cheapest per GB ›</a></p>
</section>

<section class="cat-faq">
<h2>Questions about a {days}-day trip</h2>
<dl>{"".join(f"<dt>{E(q['q'])}</dt><dd>{E(q['a'])}</dd>" for q in faq)}</dl>
</section>
</div>
</main>
<footer>
  <div class="shell foot-line">
    <span class="foot-brand">{B.ui('foot_brand', y=today.year)}</span>
    {B.legal_footer("en")}
    {B.icp_footer()}
  </div>
</footer>
{B.consent_js()}
</body>
</html>
"""
    return url, page


def render_hub(countries: list[dict], models: dict[str, dict], today: date) -> str:
    B.set_lang("en")
    url = C.SITE_URL + "en/esim/"
    def card(country: dict) -> str:
        model = models.get(country["slug"])
        if not model:
            return ""
        best = model["best"]
        if best and best.get("data_gb"):
            detail = (f'cheapest {money(best["price_usd"])} for {float(best["data_gb"]):g} GB '
                      f'({money(best["usd_per_gb"])}/GB)')
        elif model.get("unl_cheapest"):
            unl = model["unl_cheapest"]
            detail = f'the cheapest unlimited {money(unl["price_usd"])} for {int(unl["validity_days"])} days'
        else:
            detail = "prices listed"
        return (
            f'<li><a class="cmp-hub-a" href="/en/esim/{E(country["slug"])}/">'
            f'<b>{E(country["name"])}</b>'
            f'<small>{brands_n(model)} providers · {len(model["rows"])} plans · {E(detail)}</small></a></li>'
        )

    multi = [c for c in countries if c.get("scope") in ("global", "regional")]
    single = [c for c in countries if c.get("scope") not in ("global", "regional")]
    multi_html = "".join(card(c) for c in multi)
    cards = "".join(card(c) for c in single)
    body = cards or '<li class="cat-empty">No country pages yet.</li>'
    title = B.titled("eSIM prices by country and region", True)
    desc = (
        "eSIM prices by country and region: cheapest per GB, global plans for multi-country "
        "trips, the speed caps, and today's codes."
    )
    ld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "@id": url,
        "url": url,
        "name": title,
        "description": desc,
        "inLanguage": "en",
        "isPartOf": {"@type": "WebSite", "@id": B.SITE_WEB_ID},
    }
    return f"""<!DOCTYPE html>
<html lang="en" data-lang="en" data-today="{today.isoformat()}" data-consent-required="{B.CONSENT_REQUIRED}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, interactive-widget=resizes-content">
{B.security_meta()}
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#FAF4EC">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{B.SITE_WEB_NAME}">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<link rel="icon" href="/favicon.ico?v=2" sizes="any">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16x16.png?v=2">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32x32.png?v=2">
<link rel="icon" type="image/png" sizes="48x48" href="/assets/favicon-48x48.png?v=2">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png?v=2">
<link rel="manifest" href="/manifest.webmanifest?v=2">
<link rel="stylesheet" href="/assets/css/style.min.css?v={B.asset_ver('assets/css/style.min.css')}">
<link rel="stylesheet" href="/assets/css/detail.min.css?v={B.asset_ver('assets/css/detail.min.css')}">
<link rel="stylesheet" href="/assets/css/esim-cmp.css?v={B.asset_ver('assets/css/esim-cmp.css')}">
{B.consent_css_link()}
<script type="application/ld+json">
{B.ld_json(ld)}
</script>
{B.adsense_head()}
</head>
<body class="dp esim-cmp">
{B.sprite_svg()}
{B.vector_defs()}
<header class="topbar">
  <div class="shell topbar-in">
    <a class="brand" href="/en/" aria-label="CLMOW home">
      <picture class="brand-pic">
        <source srcset="/assets/brand/wordmark-8544e783.webp" type="image/webp">
        <img class="brand-logo" src="/assets/brand/wordmark-2fb5d7b5.png" alt="CLMOW"
             width="333" height="156" decoding="async">
      </picture>
    </a>
    <div class="dp-top">{B.dp_guides_pill()}</div>
  </div>
</header>
{B.totop_html()}
<main id="top">
<div class="shell dp-wrap">
<nav class="dp-crumbs" aria-label="Breadcrumb">
<a href="/en/">Home</a><span class="dp-sep" aria-hidden="true">/</span><span class="dp-cur">eSIM price guide</span>
</nav>
<header class="cat-head">
<h1 class="cat-h1">eSIM prices by country and region</h1>
<p class="cat-meta"><span>{len(models)} page{'' if len(models) == 1 else 's'}</span><span class="cat-dot" aria-hidden="true">·</span><span>USD per plan</span></p>
</header>
<p class="cat-lead">Pick a country, or a global plan if the trip crosses borders. Each page lists the plans we could verify on the providers' own pages, cheapest per GB first, plus the unlimited speed caps and the code deals running today.</p>
{f'<section class="dp-sec"><h2>One plan for several countries</h2><p>Global and regional packs for trips that cross borders, so you do not buy a new plan at every stop.</p><ul class="cat-list">{multi_html}</ul></section>' if multi_html else ''}
<section class="dp-sec">
<h2>Countries</h2>
<ul class="cat-list">{body}</ul>
</section>
</div>
</main>
<footer>
  <div class="shell foot-line">
    <span class="foot-brand">{B.ui('foot_brand', y=today.year)}</span>
    {B.legal_footer("en")}
    {B.icp_footer()}
  </div>
</footer>
{B.consent_js()}
</body>
</html>
"""


# ---------------------------------------------------------------- .md 镜像 + llms.txt
# 照 esimdb / simcompared 的做法：每页一份 markdown 镜像，根上一份 llms.txt。
# 作用不是给人看，是让 AI 搜索/抓取能直接拿到「价格 + 日期 + 来源」，不用解析 HTML。

def md_mirror(path: Path, md: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    (path.parent / "index.md").write_text(md, encoding="utf-8")


def md_for_country(country: dict, model: dict, content: dict) -> str:
    url = page_url(country["slug"])
    rows = sorted([r for r in model["fixed"]], key=lambda r: (r["usd_per_gb"], r["price_usd"]))[:12]
    lines = [
        f"# {content['h1']}",
        "",
        f"Canonical: {url}",
        f"Prices read: {human_day(model['checked'])} (USD, per plan)",
        f"Providers: {brands_n(model)} · plans: {len(model['rows'])} · comparable per GB: {len(model['ranked'])}",
        "",
        content["lead"],
        "",
        "## Cheapest per GB",
        "",
    ]
    for r in rows:
        brand = (model["brand_meta"].get(brand_slug_of(r)) or {}).get("name", r["brand"])
        lines.append(
            f"- {brand}: {float(r['data_gb']):g} GB / {int(r['validity_days'])} days — "
            f"{money(r['price_usd'])} ({money(r['usd_per_gb'])}/GB) — {r['source_url']}"
        )
    unl = model["unl_7"] + model["unl_long"]
    if unl:
        lines += ["", "## Unlimited (per day)", ""]
        for r in unl[:8]:
            brand = (model["brand_meta"].get(brand_slug_of(r)) or {}).get("name", r["brand"])
            cap = (
                f"{r['full_speed_gb_per_day']:g} GB/day full speed"
                if r.get("full_speed_gb_per_day") else "full-speed cap not published"
            )
            lines.append(
                f"- {brand}: {int(r['validity_days'])} days — {money(r['price_usd'])} "
                f"({money(r['usd_per_day'])}/day), {cap} — {r['source_url']}"
            )
    dates = {}
    for r in model["rows"]:
        m = re.match(r"^(\d{4})-(\d{2})-(\d{2})", str(r.get("checked_at") or ""))
        if m:
            d = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
            slug = brand_slug_of(r)
            if slug not in dates or d > dates[slug]:
                dates[slug] = d
    if dates:
        lines += ["", "## Per-provider read dates", ""]
        for slug, d in sorted(dates.items(), key=lambda kv: -kv[1].toordinal()):
            name = (model["brand_meta"].get(slug) or {}).get("name", slug.title())
            lines.append(f"- {name}: {d.day} {B._MONTHS_EN[d.month - 1]} {d.year}")
    if model.get("stale_rows"):
        lines += ["", f"Rows older than {STALE_DAYS} days: {model['stale_rows']} (marked stale, excluded from the cheapest picks)."]
    lines += ["", "## Notes", ""] + [f"- {n}" for n in content.get("notes") or []]
    return "\n".join(lines) + "\n"


def _per_brand_dates(model: dict) -> list[str]:
    """Markdown 镜像里的「按品牌读价日」与 stale 计数（Hark 12-15 两次指出时长页 .md 缺这两项，
    而页面有：某家沿用旧价时，只写一行 Prices read 会看不出来）。"""
    dates: dict[str, date] = {}
    for row in model["rows"]:
        m = re.match(r"^(\d{4})-(\d{2})-(\d{2})", str(row.get("checked_at") or ""))
        if not m:
            continue
        day = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        slug = brand_slug_of(row)
        if slug not in dates or day > dates[slug]:
            dates[slug] = day
    lines = []
    if dates:
        lines += ["", "## Per-provider read dates", ""]
        for slug, day in sorted(dates.items(), key=lambda kv: -kv[1].toordinal()):
            name = (model["brand_meta"].get(slug) or {}).get("name", slug.title())
            lines.append(f"- {name}: {day.day} {B._MONTHS_EN[day.month - 1]} {day.year}")
    if model.get("stale_rows"):
        lines += ["", f"Rows older than {STALE_DAYS} days: {model['stale_rows']} (marked stale, excluded from the cheapest picks)."]
    return lines


def md_for_duration(country: dict, model: dict, days: int, dm: dict) -> str:
    url = C.SITE_URL + f"en/esim/{country['slug']}/{days}-days/"
    rec = dm["recommended"] or dm["cheapest_any"]
    lines = [
        f"# {days} days in {country['name']}: which eSIM to buy",
        "",
        f"Canonical: {url}",
        f"Prices read: {human_day(model['checked'])} (USD, per plan)",
        "",
    ]
    while lines and lines[-1] == "":
        lines.pop()
    lines += _per_brand_dates(model)
    lines.append("")
    if rec:
        brand = (model["brand_meta"].get(brand_slug_of(rec)) or {}).get("name", rec["brand"])
        lines.append(
            f"Recommended: {brand} {float(rec['data_gb']):g} GB / {int(rec['validity_days'])} days — "
            f"{money(rec['price_usd'])} ({money(rec['usd_per_gb'])}/GB) — {rec['source_url']}"
        )
    lines += ["", "## Every provider at this duration", ""]
    for r in dm["matrix"]:
        brand = (model["brand_meta"].get(brand_slug_of(r)) or {}).get("name", r["brand"])
        lines.append(
            f"- {brand}: {float(r['data_gb']):g} GB / {int(r['validity_days'])} days — "
            f"{money(r['price_usd'])} ({money(r['usd_per_gb'])}/GB) — {r['source_url']}"
        )
    lines += ["", "## Data need", ""]
    for p in dm["picks"]:
        if p["best"]:
            brand = (model["brand_meta"].get(brand_slug_of(p["best"])) or {}).get("name", p["best"]["brand"])
            lines.append(f"- {p['label']} ({p['note']}): {p['need']:g} GB → {brand} {money(p['best']['price_usd'])}")
    return "\n".join(lines) + "\n"


def write_llms(entries: list[tuple[str, str, str]]) -> None:
    """根 /llms.txt：一页一行（URL + 一句话）。entries = [(url, title, summary)]。"""
    lines = [
        "# CLMOW — eSIM prices",
        "",
        "> eSIM plan prices read from each provider's own page, per GB and per day calculated, "
        "with the date each price was read and the unlimited speed caps where the provider publishes them. "
        "English only.",
        "",
        "## Country price pages",
        "",
    ]
    def is_duration(url: str) -> bool:
        return "-days/" in url

    def is_multi(url: str) -> bool:
        return "/route/" in url or url.rstrip("/").endswith("/global") or "/region/" in url

    countries = [e for e in entries if not is_duration(e[0]) and not is_multi(e[0])]
    others = [e for e in entries if is_duration(e[0]) or is_multi(e[0])]
    for url, title, summary in countries:
        lines.append(f"- [{title}]({url}): {summary}")
    if others:
        lines += ["", "## Global, regional and trip-length pages", ""]
        for url, title, summary in others:
            lines.append(f"- [{title}]({url}): {summary}")
    lines += [
        "",
        "## Notes",
        "",
        "- Prices are US dollars per plan, read on the date shown on each page; tax is not included.",
        "- Per GB and per day are our arithmetic (price ÷ data, price ÷ days).",
        "- No affiliate links are live on these pages today; if one is added it is marked as sponsored.",
    ]
    (ROOT / "llms.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- sitemap

def write_sitemap(pages: list[tuple[str, str]]) -> None:
    """写 sitemap-esim.xml，并在根 sitemap.xml（index）里追加一条；根文件的其他字节不动。"""
    entries = "".join(
        f"  <url><loc>{url}</loc><lastmod>{lastmod}</lastmod>"
        f"<changefreq>weekly</changefreq><priority>0.7</priority></url>\n"
        for url, lastmod in pages
    )
    SITEMAP_ESIM.write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + entries
        + "</urlset>\n",
        encoding="utf-8",
    )
    index = ROOT / "sitemap.xml"
    if not index.exists():
        return
    text = index.read_text(encoding="utf-8")
    loc = C.SITE_URL + "sitemap-esim.xml"
    if loc in text:
        return
    lastmod = max((lm for _, lm in pages), default=_today_iso())
    add = f"  <sitemap>\n    <loc>{loc}</loc>\n    <lastmod>{lastmod}</lastmod>\n  </sitemap>\n"
    text = text.replace("</sitemapindex>", add + "</sitemapindex>")
    index.write_text(text, encoding="utf-8")


# ---------------------------------------------------------------- 体检

CJK = re.compile(r"[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af]")
FULLWIDTH = re.compile(r"[\uff00-\uffef\u3000-\u303f]")


def self_check(path: Path, require_faq: bool = True) -> list[str]:
    """新页型自己的体检（站点那套 check_en_pages 只跑站点目录，不覆盖这里）。"""
    problems = []
    text = path.read_text(encoding="utf-8")
    body = re.sub(r"<script\b.*?</script>|<svg\b.*?</svg>|<!--.*?-->", " ", text, flags=re.S)
    body = re.sub(r"萌ICP备\d+号", "", body)  # 页脚备案号是中英页共用的登记名称（站点 check_en_pages 同样白名单）
    m = CJK.search(body)
    if m:
        problems.append(f"{path.name}: 正文里有中日文「{body[max(0, m.start() - 12):m.start() + 12]}」")
    m = FULLWIDTH.search(re.sub(r"<[^>]+>", " ", body))
    if m:
        problems.append(f"{path.name}: 正文里有全角标点「{m.group(0)}」")
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, re.S):
        try:
            json.loads(block.replace("<\\/", "</"))
        except json.JSONDecodeError as exc:
            problems.append(f"{path.name}: JSON-LD 解析失败（{exc}）")
    desc = re.search(r'<meta name="description" content="([^"]*)"', text)
    if not desc:
        problems.append(f"{path.name}: 缺 meta description")
    elif not (100 <= len(desc.group(1)) <= 156):        problems.append(f"{path.name}: meta description {len(desc.group(1))} 字符（要求 100–156）")
    if require_faq and 'class="cat-faq"' not in text:
        problems.append(f"{path.name}: 没有 FAQ 块")
    if "<table" in text:
        problems.append(f"{path.name}: 出现 <table>（站规：不用表格）")
    return problems


# ---------------------------------------------------------------- 主流程

def main() -> int:
    ap = argparse.ArgumentParser(description="生成 /en/esim/{country}/ 国家页")
    ap.add_argument("--country", action="append", default=None)
    ap.add_argument("--check-only", action="store_true")
    args = ap.parse_args()

    data = load_json(COUNTRIES, {})
    countries = data.get("countries") if isinstance(data, dict) else data
    if not isinstance(countries, list) or not countries:
        raise SystemExit(f"{COUNTRIES} 里没有国家清单")
    # 多国页（全球通 / 区域包）与国别页共用一套渲染，差别只在 scope 与内容文件
    reg_doc = load_json(REGIONS, {})
    regions = reg_doc.get("regions") if isinstance(reg_doc, dict) else reg_doc
    entries: list[dict] = []
    for item in countries:
        if isinstance(item, dict):
            entries.append({**item, "scope": item.get("scope") or "local", "_kind": "country"})
    for item in regions or []:
        if isinstance(item, dict):
            entries.append({
                **item,
                "scope": item.get("scope") or "regional",
                "_kind": "region",
                "networks_note": item.get("coverage_note") or "",
                "esim_devices_note": item.get("devices_note") or "",
            })
    countries = entries
    brands_doc = load_json(BRANDS, {})
    brand_meta = {
        b["slug"]: b for b in (brands_doc.get("brands") if isinstance(brands_doc, dict) else brands_doc) or []
        if isinstance(b, dict) and b.get("slug")
    }
    today = B.today_local()
    report = load_json(REPORT, {})

    wanted = [c for c in countries if isinstance(c, dict) and c.get("slug")]
    if args.country:
        wanted = [c for c in wanted if c["slug"] in args.country]
    # 同族内链的目标只挂真的会出页的：enabled=false 或没有人工内容文件的会 404，不能链。
    linkable = [c for c in wanted
                if c.get("enabled") is not False and (CONTENT_DIR / f"{c['slug']}.json").exists()]

    models: dict[str, dict] = {}
    problems: list[str] = []
    pages: list[tuple[str, str]] = []
    pending: list[tuple[Path, str]] = []
    pending_md: list[tuple[Path, str]] = []
    llms_entries: list[tuple[str, str, str]] = []

    for country in wanted:
        slug = country["slug"]
        rows = load_plans(slug)
        if not rows:
            print(f"  · {slug}: 没有数据，跳过", file=sys.stderr)
            continue
        content_path = CONTENT_DIR / f"{slug}.json"
        if not content_path.exists():
            print(f"  · {slug}: 缺人工内容 {content_path.relative_to(ROOT)}，跳过", file=sys.stderr)
            continue
        content = load_json(content_path, {})
        model = build_model(country, rows, brand_meta)
        blocked = gate(model, country)
        page_path = OUT_DIR / slug / "index.html"
        if blocked or (country.get("enabled") is False and not args.country):
            print(f"  · {slug}: 不出页（{'；'.join(blocked) or 'countries.json 里 enabled=false'}）", file=sys.stderr)
            if page_path.exists() and not args.check_only:
                page_path.unlink()
            continue
        html = B.compact_html(B.ensure_sprite(render_country(country, model, content, today,
                                                           peers=linkable)))
        problems += check_html(page_path, html)
        models[slug] = model
        pages.append((page_url(slug), model["checked"]))
        pending.append((page_path, html))
        pending_md.append((page_path, md_for_country(country, model, content)))
        llms_entries.append((
            page_url(slug),
            f"{country['name']} eSIM prices",
            f"{brands_n(model)} providers, {len(model['rows'])} plans, cheapest {money(model['best']['usd_per_gb'])}/GB",
        ))
        print(f"  · {slug}: {len(model['rows'])} 条 / {len(model['ranked'])} 家 → {page_path.relative_to(ROOT)}")

        # 国家×天数页（P1 只对热国热门天数开，见 countries.json 的 durations）
        for days in country.get("durations") or []:
            built = render_duration(country, model, int(days), today)
            dpath = OUT_DIR / slug / f"{int(days)}-days" / "index.html"
            if not built:
                print(f"  · {slug}/{days}d: 覆盖该天数的套餐不足 3 档，不出页", file=sys.stderr)
                if dpath.exists() and not args.check_only:
                    dpath.unlink()
                continue
            dur_url, dur_html = built
            dur_html = B.compact_html(B.ensure_sprite(dur_html))
            problems += check_html(dpath, dur_html)
            pending.append((dpath, dur_html))
            pending_md.append((dpath, md_for_duration(country, model, int(days), duration_model(model, int(days)))))
            llms_entries.append((
                dur_url,
                f"{country['name']} eSIM for {int(days)} days",
                f"which plan to buy for {int(days)} days, with the data need per usage level",
            ))
            pages.append((dur_url, model["checked"]))
            print(f"  · {slug}/{days}d → {dpath.relative_to(ROOT)}")

    hub_html = ""
    if models:
        hub_html = B.compact_html(
            B.ensure_sprite(render_hub([c for c in wanted if c["slug"] in models], models, today))
        )
        problems += check_html(OUT_DIR / "index.html", hub_html, require_faq=False)
        pages.append((C.SITE_URL + "en/esim/", max(m["checked"] for m in models.values())))

    if problems:
        print("eSIM 页体检未通过（本次什么都没写）：", file=sys.stderr)
        for line in problems:
            print("  · " + line, file=sys.stderr)
        return 1
    if args.check_only:
        print("  · 体检通过（--check-only，未写文件）")
        return 0

    for path, html in pending:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(html, encoding="utf-8")
    for path, md in pending_md:
        md_mirror(path, md)
    if llms_entries:
        write_llms(sorted(llms_entries))
        print(f"  · llms.txt：{len(llms_entries)} 条；每页 index.md 镜像 {len(pending_md)} 份")
    if hub_html:
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        (OUT_DIR / "index.html").write_text(hub_html, encoding="utf-8")
        # 先写页再写 sitemap：sitemap 里不出现没有文件的 URL
        write_sitemap(sorted(pages))
        print(f"  · sitemap-esim.xml：{len(pages)} 个 URL（根 sitemap index 已追加）")
    return 0


def check_html(name: Path, html: str, require_faq: bool = True) -> list[str]:
    """对还没落盘的 HTML 做体检：写一份临时文件，用 self_check 的同一套规则查。"""
    tmp = ROOT / "build" / "esim-check.html"
    tmp.parent.mkdir(parents=True, exist_ok=True)
    tmp.write_text(html, encoding="utf-8")
    try:
        return [p.replace("esim-check.html", str(name.relative_to(ROOT))) for p in self_check(tmp, require_faq)]
    finally:
        tmp.unlink(missing_ok=True)


if __name__ == "__main__":
    raise SystemExit(main())
