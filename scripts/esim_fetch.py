#!/usr/bin/env python3
"""eSIM 比价专区 · 采集班（P1）

把各家官网日本页上的套餐抓成结构化行情，写进：
  data/esim/plans.json          每次运行整份重写（自动源部分）
  data/esim/fetch-report.json   每个品牌的成功/条数/耗时/失败原因 + 汇率，页面「Prices read …」的唯一依据

设计要点（与规格文档一一对应）：
  · 每个品牌一个独立 fetcher，一个挂掉不拖垮整班；
  · 验证门（规格 §7）：单品牌条数掉 >20% / 单价变动 >±30% / usd_per_gb 出 0.05–40 →
    该品牌本次结果不落盘，线上保留上一版（照 quefalta 的「读不到数据就不发新版」）；
  · 价格口径：优先取品牌自己报的币种，非 USD 用当日 ECB 参考汇率换算，并把汇率和日期写进每条；
  · 人工表（data/esim/manual/*.csv）不在这里写，构建时由 esim_pages.py 合并，标 source_kind=manual。

用法：
  python3 scripts/esim_fetch.py                # 抓 countries.json 里所有国家
  python3 scripts/esim_fetch.py --country japan
  python3 scripts/esim_fetch.py --dry          # 只打印，不写文件
"""

from __future__ import annotations

import argparse
import gzip
import json
import os
import re
import sys
import time
import zlib
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

try:  # requests 在 GitHub Actions 的 hosted runner 上自带；没有就退回 urllib
    import requests
except Exception:  # pragma: no cover
    requests = None
    import urllib.request

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "esim"
PLANS = DATA_DIR / "plans.json"
REPORT = DATA_DIR / "fetch-report.json"
COUNTRIES = DATA_DIR / "countries.json"
REGIONS = DATA_DIR / "regions.json"
BRANDS = DATA_DIR / "brands.json"

UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)
HEADERS = {
    "User-Agent": UA,
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}
TIMEOUT = 40

# 每个品牌两次请求之间至少隔多久。Airalo 对同一 IP 限得很紧（2026-12-15 实测：连着要一页就 429，
# 等 45 秒再说就 200），所以它单独排 18 秒；其余品牌 3 秒就够。宁可慢，不要被封。
BRAND_GAP = {"airalo": 18.0, "airalo_region": 18.0, "airalo_global": 18.0}

# 验证门阈值（规格 §7）
MAX_COUNT_DROP = 0.20      # 条数比上次少 >20% → 判抓坏
MAX_PRICE_SWING = 0.30     # 同一 plan_id 的 USD 价变动 >±30% → 判解析错位
PER_GB_MIN, PER_GB_MAX = 0.05, 40.0


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def log(msg: str) -> None:
    print(msg, file=sys.stderr)


# ---------------------------------------------------------------- 抓页面

def fetch_html(url: str, retry_429: bool = False) -> str:
    """取一个页面。retry_429=True 时遇到 429（限流）等 45 秒重试一次，再不行才失败。

    Airalo 会按 IP 限流：一次跑十几页时偶尔回 429。等一分钟再来一次比换 IP、加并发都便宜。
    """
    if requests is not None:
        resp = requests.get(url, headers=HEADERS, timeout=TIMEOUT, allow_redirects=True)
        if resp.status_code == 429 and retry_429:
            log(f"  ~ {url} 429，等 45 秒重试一次")
            time.sleep(45)
            resp = requests.get(url, headers=HEADERS, timeout=TIMEOUT, allow_redirects=True)
        if resp.status_code != 200:
            raise RuntimeError(f"HTTP {resp.status_code}")
        return resp.text
    req = urllib.request.Request(url, headers={**HEADERS, "Accept-Encoding": "gzip, deflate"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:  # noqa: S310 (固定 https 源)
        raw = resp.read()
        enc = (resp.headers.get("Content-Encoding") or "").lower()
    if enc == "gzip":
        raw = gzip.decompress(raw)
    elif enc == "deflate":
        raw = zlib.decompress(raw, -zlib.MAX_WBITS)
    return raw.decode("utf-8", "replace")


def json_blob(html: str, marker: str) -> str:
    """取出 <script id="…"> 里的整段 JSON（不依赖属性顺序）。"""
    i = html.find(f'id="{marker}"')
    if i < 0:
        raise RuntimeError(f"页面里没有 {marker}")
    start = html.find(">", i) + 1
    end = html.find("</script>", start)
    if start <= 0 or end < 0:
        raise RuntimeError(f"{marker} 结构异常")
    return html[start:end]


# ---------------------------------------------------------------- 汇率（ECB）

def ecb_eur_usd() -> tuple[float, str]:
    """当天 ECB 欧元对美元参考汇率。拿不到就报错，不用猜的数字。"""
    url = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml"
    xml = fetch_html(url)
    m = re.search(r"time=['\"](\d{4}-\d{2}-\d{2})['\"]", xml)
    day = m.group(1) if m else ""
    m = re.search(r"currency=['\"]USD['\"]\s+rate=['\"]([\d.]+)['\"]", xml)
    if not m:
        raise RuntimeError("ECB 汇率里找不到 USD")
    return float(m.group(1)), day


# ------------------------------------------------ Airalo（Nuxt 3 payload，devalue 编码）

_AIRALO_TAGS = {"ShallowReactive", "Reactive", "Ref", "ShallowRef"}


def _nuxt_resolve(payload: list, memo: dict):
    def deep(v, depth=0):
        if depth > 30:
            return None
        if isinstance(v, (str, int, float, bool)) or v is None:
            return v
        if isinstance(v, list):
            if v and isinstance(v[0], str):
                if v[0] in _AIRALO_TAGS:
                    return ref(v[1], depth + 1)
                if v[0] == "Set":
                    return [ref(x, depth + 1) for x in v[1:]]
                if v[0] in ("null", "undefined"):
                    return None
                if v[0] == "Date":
                    return v[1]
                if v[0] == "BigInt":
                    return int(v[1])
                return [] if v[0] == "Map" else v
            return [ref(x, depth + 1) for x in v]
        if isinstance(v, dict):
            return {k: ref(x, depth + 1) for k, x in v.items()}
        return v

    def ref(idx, depth=0):
        if isinstance(idx, int) and 0 <= idx < len(payload):
            if idx in memo:
                return memo[idx]
            memo[idx] = None  # 先占位，防环
            out = deep(payload[idx], depth + 1)
            memo[idx] = out
            return out
        return idx

    return ref


def _airalo_rows(target: dict, country: dict, fx: float, fx_date: str,
                 slug_for_url: str, coverage: str | None = None) -> list[dict]:
    """把 Airalo 的 packages 数组转成行；国内页与全球页共用一份。"""
    rows: list[dict] = []
    slug = country["slug"]
    for pkg in target.get("packages") or []:
        if not isinstance(pkg, dict):
            continue
        price = pkg.get("price") or {}
        cur = ((price.get("currency") or {}).get("code") or "").upper()
        try:
            amount = float(price.get("amount"))
        except (TypeError, ValueError):
            continue
        op = pkg.get("operator") or {}
        plan_name = op.get("title") or ""
        networks = [
            str(n.get("network")).strip()
            for n in (op.get("networks") or [])
            if isinstance(n, dict) and n.get("network")
        ]
        data_mb = pkg.get("amount")
        unlimited = bool(pkg.get("is_unlimited"))
        days = pkg.get("day") or pkg.get("day_en")
        try:
            days = int(days or 0)
        except (TypeError, ValueError):
            days = 0
        data_gb = None
        if not unlimited and isinstance(data_mb, (int, float)) and data_mb:
            data_gb = round(float(data_mb) / 1024.0, 3)
        if not data_gb and not unlimited:
            continue
        rows.append(
            {
                "brand": "Airalo",
                "brand_slug": "airalo",
                "plan_id": f"airalo:{slug}:{pkg.get('slug')}",
                "country": slug,
                "country_name": country["name"],
                "country_iso": country["iso"],
                "scope": country.get("scope") or "local",
                "plan_name": plan_name,
                "data_gb": data_gb,
                "unlimited": unlimited,
                "validity_days": days,
                "price": round(amount, 2),
                "currency": cur or "EUR",
                "price_usd": None,  # 下面统一换算
                "full_speed_gb_per_day": None,
                "throttled_kbps": None,
                "fup": (pkg.get("fair_usage_policy") or None),
                "networks": networks,
                "hotspot": None,
                "phone_number": bool(pkg.get("voice") or pkg.get("text")),
                "source_url": f"https://www.airalo.com/{slug_for_url}/{pkg.get('slug')}",
                "source_kind": "html_nuxt",
                "checked_at": now_iso(),
                "status": "live" if pkg.get("is_stock", True) else "out_of_stock",
            }
        )
        if coverage:
            rows[-1]["coverage"] = coverage
    return rows


def fetch_airalo(country: dict, fx: float, fx_date: str) -> list[dict]:
    slug = country["slug"]
    url = f"https://www.airalo.com/{slug}-esim"
    html = fetch_html(url, retry_429=True)
    payload = json.loads(json_blob(html, "__NUXT_DATA__"))
    resolve = _nuxt_resolve(payload, {})
    target = None
    for i, node in enumerate(payload):
        if isinstance(node, dict) and "packages" in node and "slug" in node:
            cand = resolve(i)
            if isinstance(cand, dict) and str(cand.get("slug") or "").lower() == slug:
                target = cand
                break
    if not target:
        raise RuntimeError(f"payload 里没有 {slug} 的国家对象")
    rows = _airalo_rows(target, country, fx, fx_date, slug_for_url=f"{slug}-esim")
    if not rows:
        raise RuntimeError("解析出 0 条套餐")
    return _convert(rows, fx, fx_date)



def fetch_airalo_global(country: dict, fx: float, fx_date: str) -> list[dict]:
    """Airalo 全球包（Discover / Discover+）：同一个 __NUXT_DATA__，slug 是 world。"""
    html = fetch_html("https://www.airalo.com/global-esim")
    payload = json.loads(json_blob(html, "__NUXT_DATA__"))
    resolve = _nuxt_resolve(payload, {})
    target = None
    for i, node in enumerate(payload):
        if isinstance(node, dict) and "packages" in node and "slug" in node:
            cand = resolve(i)
            if isinstance(cand, dict) and str(cand.get("slug") or "").lower() == "world":
                target = cand
                break
    if not target:
        raise RuntimeError("payload 里没有 world（全球包）对象")
    rows = _airalo_rows(target, country, fx, fx_date, slug_for_url="global-esim", coverage="130 countries")
    if not rows:
        raise RuntimeError("解析出 0 条套餐")
    return _convert(rows, fx, fx_date)


def fetch_yesim_global(country: dict, fx: float, fx_date: str) -> list[dict]:
    """Yesim 全球包：/global/global-package-esim/，pageProps 里 standardPlans + unlimitedPlans。"""
    html = fetch_html("https://yesim.app/global/global-package-esim/")
    nd = json.loads(json_blob(html, "__NEXT_DATA__"))
    pp = nd.get("props", {}).get("pageProps", {}) or {}
    cur = pp.get("currency") or {}
    code = str(cur.get("code") or "").upper()
    rate = cur.get("rate")
    if code != "USD" or not rate:
        raise RuntimeError(f"Yesim 全球包本次币种 {code or '未知'}（rate={rate}），不是 USD，跳过")
    rate = float(rate)
    rows = _yesim_rows(pp, country, rate, coverage="83 countries")
    if not rows:
        raise RuntimeError("解析出 0 条套餐")
    return _convert(rows, fx, fx_date)


def fetch_maya_global(country: dict, fx: float, fx_date: str) -> list[dict]:
    """Maya 全球包：SSR 的 JSON-LD AggregateOffer 就有 4 档（无限量），不需要 JS。"""
    html = fetch_html("https://maya.net/esim/global")
    offers = []
    for block in re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', html, re.S):
        try:
            data = json.loads(block)
        except json.JSONDecodeError:
            continue
        for node in data.get("@graph") or []:
            off = node.get("offers") if isinstance(node, dict) else None
            if isinstance(off, dict) and off.get("offers"):
                offers = off["offers"]
                break
    rows = []
    for off in offers:
        name = str(off.get("name") or "")
        m = re.search(r"(\d+)\s*Days?", name, re.I)
        if not m:
            continue
        try:
            price = float(off.get("price"))
        except (TypeError, ValueError):
            continue
        days = int(m.group(1))
        rows.append(
            {
                "brand": "Maya",
                "brand_slug": "maya",
                "plan_id": f"maya:global:{days}d-unlimited",
                "country": country["slug"],
                "country_name": country["name"],
                "country_iso": "",
                "scope": "global",
                "plan_name": "Unlimited Global",
                "data_gb": None,
                "unlimited": True,
                "validity_days": days,
                "price": price,
                "currency": str(off.get("priceCurrency") or "USD").upper(),
                "price_usd": None,
                "full_speed_gb_per_day": None,
                "throttled_kbps": None,
                "fup": None,
                "networks": [],
                "hotspot": None,
                "phone_number": False,
                "coverage": "183 countries",
                "source_url": str(off.get("url") or "https://maya.net/esim/global"),
                "source_kind": "html_ld",
                "checked_at": now_iso(),
                "status": "live",
            }
        )
    if not rows:
        raise RuntimeError("JSON-LD 里没有全球套餐")
    return _convert(rows, fx, fx_date)


# ---------------------------------------------------------------- 区域包（P2）

def _airalo_region_target(html: str, payload_slug: str) -> dict:
    payload = json.loads(json_blob(html, "__NUXT_DATA__"))
    resolve = _nuxt_resolve(payload, {})
    for i, node in enumerate(payload):
        if isinstance(node, dict) and "packages" in node and "slug" in node:
            cand = resolve(i)
            if isinstance(cand, dict) and str(cand.get("slug") or "").lower() == payload_slug:
                return cand
    raise RuntimeError(f"payload 里没有 {payload_slug} 的区域包对象")


def fetch_airalo_region(country: dict, fx: float, fx_date: str) -> list[dict]:
    """Airalo 区域包（Eurolink / Asialink …）：数据在 __NUXT_DATA__ 里，与国内页同构。

    区域包的 URL 与 payload 里的 slug 跟页面的 slug 不一样（asia-pacific 页对的是 asia 包），
    所以这两个值写在 regions.json 的 airalo 字段里，不猜。
    """
    cfg = country.get("airalo") or {}
    url, payload_slug = cfg.get("url"), cfg.get("payload_slug")
    if not url or not payload_slug:
        raise RuntimeError("regions.json 里这个区域没有配 airalo.url / payload_slug")
    html = fetch_html(url, retry_429=True)
    target = _airalo_region_target(html, str(payload_slug).lower())
    slug_for_url = url.rstrip("/").rsplit("/", 1)[-1]
    rows = _airalo_rows(target, country, fx, fx_date, slug_for_url=slug_for_url, coverage=cfg.get("coverage"))
    if not rows:
        raise RuntimeError("解析出 0 条套餐")
    return _convert(rows, fx, fx_date)


def fetch_yesim_region(country: dict, fx: float, fx_date: str) -> list[dict]:
    """Yesim 区域包：/regions/{slug}-esim/，pageProps 里同样是 standardPlans + unlimitedPlans。"""
    cfg = country.get("yesim") or {}
    url = cfg.get("url")
    if not url:
        raise RuntimeError("regions.json 里这个区域没有配 yesim.url")
    html = fetch_html(url)
    nd = json.loads(json_blob(html, "__NEXT_DATA__"))
    pp = nd.get("props", {}).get("pageProps", {}) or {}
    cur = pp.get("currency") or {}
    code = str(cur.get("code") or "").upper()
    rate = cur.get("rate")
    if code != "USD" or not rate:
        raise RuntimeError(f"Yesim 区域包本次币种 {code or '未知'}（rate={rate}），不是 USD，跳过")
    rows = _yesim_rows(pp, country, float(rate), coverage=cfg.get("coverage"))
    if not rows:
        raise RuntimeError("解析出 0 条套餐")
    return _convert(rows, fx, fx_date)


# ---------------------------------------------------------------- Yesim（Next.js pageProps）

def _yesim_gb(amount: dict) -> float | None:
    """Yesim 的 dataAmount：本国页一般是 GB，区域包会有 500 MB 这种小包。

    2026-12-15 区域包实测：unit=MB 时 amount=500，直接当 GB 会算出 500 GB 的假便宜。
    优先用厂商自己的 inGb；其次按 unit 换算（MB 按十进制 ÷1000，厂商就是这么报的）；
    unit 不认识的返回 None，宁可那一行不出现，也不拿一个猜的单位去算价（Hark 12-15 意见）。
    """
    if not isinstance(amount, dict):
        return None
    try:
        in_gb = float(amount.get("inGb"))
        if in_gb > 0:
            return in_gb
    except (TypeError, ValueError):
        pass
    try:
        value = float(amount.get("amount"))
    except (TypeError, ValueError):
        return None
    unit = str(amount.get("unit") or "").upper()
    if unit == "MB":
        return round(value / 1000.0, 3)
    if unit == "GB":
        return value
    return None

def _yesim_rows(pp: dict, country: dict, rate: float, coverage: str | None = None) -> list[dict]:
    """把 pageProps 的 standardPlans / unlimitedPlans 转成行；国内页与全球页共用一份。"""
    slug = country["slug"]
    scope = country.get("scope") or "local"
    rows: list[dict] = []
    for group in ("standardPlans", "unlimitedPlans"):
        for p in pp.get(group) or []:
            if not isinstance(p, dict):
                continue
            try:
                price_eur = float(p["vanillaPrice"]) / 100.0
            except (KeyError, TypeError, ValueError):
                continue
            days = p.get("validityPeriod")
            try:
                days = int(days or 0)
            except (TypeError, ValueError):
                days = 0
            if not days:
                continue
            unlimited = bool(p.get("unlimited"))
            amount = p.get("dataAmount") or {}
            data_gb = None if unlimited else _yesim_gb(amount)
            if not unlimited and not data_gb:
                continue
            desc = {
                str(d.get("title")): str(d.get("text"))
                for d in (p.get("description") or [])
                if isinstance(d, dict)
            }
            networks: list[str] = []
            for dest in p.get("destinations") or []:
                if not isinstance(dest, dict):
                    continue
                for op in dest.get("operators") or []:
                    if isinstance(op, dict) and op.get("name"):
                        networks.append(str(op["name"]).strip())
            list_price = None
            try:
                list_price = round(float(p["priceTheoretical"]) / 100.0 * rate, 2)
            except (KeyError, TypeError, ValueError):
                pass
            rows.append(
                {
                    "brand": "Yesim",
                    "brand_slug": "yesim",
                    "plan_id": f"yesim:{slug}:{p.get('id')}",
                    "country": slug,
                    "country_name": country["name"],
                    "country_iso": country["iso"],
                    "scope": scope,
                    "plan_name": "Unlimited" if unlimited else f"{data_gb:g} GB",
                    "data_gb": data_gb,
                    "unlimited": unlimited,
                    "validity_days": days,
                    "price": round(price_eur * rate, 2),
                    "currency": "USD",
                    "list_price": list_price,
                    "price_usd": None,
                    "full_speed_gb_per_day": None,
                    "throttled_kbps": None,
                    "fup": None,
                    "networks": sorted(set(networks)),
                    "hotspot": (desc.get("Hotspot") or None),
                    "phone_number": False,
                    "source_url": "https://yesim.app" + str(p.get("url") or ""),
                    "source_kind": "html_next",
                    "checked_at": now_iso(),
                    "status": "live",
                }
            )
            if coverage:
                rows[-1]["coverage"] = coverage
    return rows


def fetch_yesim(country: dict, fx: float, fx_date: str) -> list[dict]:
    slug = country["slug"]
    url = f"https://yesim.app/country/{slug}"
    html = fetch_html(url)
    nd = json.loads(json_blob(html, "__NEXT_DATA__"))
    pp = nd.get("props", {}).get("pageProps", {}) or {}
    cur = (pp.get("currency") or {})
    code = str(cur.get("code") or "").upper()
    rate = cur.get("rate")
    if code != "USD" or not rate:
        # Yesim 的 vanillaPrice 是欧元分，rate 是「欧元 → 展示币种」系数；只认 USD 一套口径
        raise RuntimeError(f"Yesim 本次报价币种是 {code or '未知'}（rate={rate}），不是 USD，跳过")
    rows = _yesim_rows(pp, country, float(rate))
    if not rows:
        raise RuntimeError("解析出 0 条套餐")
    return _convert(rows, fx, fx_date)


# ---------------------------------------------------------------- 换币 / 归一化

def _parse_fup(text: str | None) -> tuple[float | None, int | None]:
    """从官方的 fair-usage 文案里读出「每天全速多少 GB」「限速到多少」；读不出就留空，不猜。"""
    if not text:
        return None, None
    full = None
    m = re.search(r"up to\s+([\d.]+)\s*GB\s*(?:/|per\s*)\s*day", text, re.I)
    if m:
        try:
            full = float(m.group(1))
        except ValueError:
            full = None
    kbps = None
    m = re.search(r"([\d.]+)\s*(Mbps|kbps)", text, re.I)
    if m:
        try:
            val = float(m.group(1))
            kbps = int(val * 1000) if m.group(2).lower() == "mbps" else int(val)
        except ValueError:
            kbps = None
    return full, kbps


def _convert(rows: list[dict], fx: float, fx_date: str) -> list[dict]:
    """统一成 USD + $/GB + $/天；只认 USD / EUR 两种币种，别的直接让这个品牌本次失败。"""
    out: list[dict] = []
    for row in rows:
        code = (row.get("currency") or "").upper()
        if code == "USD":
            price_usd, rate = row["price"], 1.0
        elif code == "EUR":
            price_usd, rate = row["price"] * fx, fx
        else:
            raise RuntimeError(f"{row['brand']} 报了 {code} 币种，换算口径未定，跳过该品牌")
        row["price_usd"] = round(price_usd, 2)
        row["fx_rate"] = round(rate, 6)
        row["fx_date"] = fx_date
        if row.get("list_price"):
            row["list_price_usd"] = round(float(row["list_price"]) * (rate if code == "EUR" else 1.0), 2)
        if row.get("data_gb"):
            row["usd_per_gb"] = round(price_usd / float(row["data_gb"]), 2)
        else:
            row["usd_per_gb"] = None
        row["usd_per_day"] = round(price_usd / row["validity_days"], 2) if row.get("validity_days") else None
        if row.get("unlimited"):
            full, kbps = _parse_fup(row.get("fup"))
            row["full_speed_gb_per_day"] = full
            row["throttled_kbps"] = kbps
        out.append(row)
    return out


# ---------------------------------------------------------------- 验证门

def validate_brand(brand: str, country: str, rows: list[dict], previous: list[dict]) -> list[str]:
    """返回该品牌在该国本次不合格的原因；空列表 = 通过。

    previous 必须同时按品牌**和国家**过滤：plans.json 是全站一份，
    只按品牌筛会把别国的条数算进基线，8 国齐开时天天误报。
    """
    problems: list[str] = []
    prev = [r for r in previous if r.get("brand_slug") == brand and r.get("country") == country]
    if prev:
        drop = 1 - len(rows) / len(prev)
        if drop > MAX_COUNT_DROP:
            problems.append(f"条数 {len(prev)} → {len(rows)}（掉 {drop:.0%}，上限 {MAX_COUNT_DROP:.0%}）")
        prev_by_id = {r["plan_id"]: r for r in prev}
        for row in rows:
            old = prev_by_id.get(row["plan_id"])
            if not old or not old.get("price_usd"):
                continue
            swing = abs(row["price_usd"] - old["price_usd"]) / old["price_usd"]
            if swing > MAX_PRICE_SWING:
                problems.append(
                    f"{row['plan_id']} 价格 {old['price_usd']} → {row['price_usd']} USD（变动 {swing:.0%}）"
                )
                break
    for row in rows:
        per_gb = row.get("usd_per_gb")
        if per_gb is not None and not (PER_GB_MIN <= per_gb <= PER_GB_MAX):
            problems.append(f"{row['plan_id']} $/GB={per_gb} 越界（{PER_GB_MIN}–{PER_GB_MAX}）")
            break
    for row in rows:
        if not row.get("checked_at"):
            problems.append(f"{row['plan_id']} 缺 checked_at")
            break
    return problems


# ---------------------------------------------------------------- 主流程

FETCHERS = {
    "airalo": fetch_airalo,
    "yesim": fetch_yesim,
    "airalo_global": fetch_airalo_global,
    "yesim_global": fetch_yesim_global,
    "maya_global": fetch_maya_global,
    "airalo_region": fetch_airalo_region,
    "yesim_region": fetch_yesim_region,
}

# 按页型分派：国内页只跑国家适配器，全球/区域页只跑全球适配器。
# 其余品牌（Saily / Nomad / Holafly / Maya 本地 …）走人工表。
AUTO_BY_SCOPE = {
    "local": ("airalo", "yesim"),
    "global": ("airalo_global", "yesim_global", "maya_global"),
    "regional": ("airalo_region", "yesim_region"),
}


def load_json(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return default
    except json.JSONDecodeError as exc:
        raise SystemExit(f"{path} 不是合法 JSON：{exc}")


def main() -> int:
    ap = argparse.ArgumentParser(description="抓 eSIM 套餐价，写 data/esim/plans.json")
    ap.add_argument("--country", action="append", default=None, help="只抓指定国家（可多次）")
    ap.add_argument("--dry", action="store_true", help="只打印结果，不写文件")
    args = ap.parse_args()

    countries = load_json(COUNTRIES, None)
    if isinstance(countries, dict):
        countries = countries.get("countries")
    if not isinstance(countries, list) or not countries:
        raise SystemExit(f"{COUNTRIES} 里没有国家清单")
    reg = load_json(REGIONS, {})
    regions = reg.get("regions") if isinstance(reg, dict) else reg
    entries = [c for c in countries if isinstance(c, dict)]
    for item in regions or []:
        if isinstance(item, dict):
            entries.append({**item, "scope": item.get("scope") or "regional"})
    countries = entries
    brands = load_json(BRANDS, {})
    brand_list = brands.get("brands") if isinstance(brands, dict) else brands
    known = {b.get("slug") for b in (brand_list or []) if isinstance(b, dict)}
    # 默认只抓要发页的（enabled），别一次把 8 国 × 2 家全打一遍 —— 那是给对方站点的请求洪峰
    selected = [
        c for c in countries
        if isinstance(c, dict) and c.get("slug")
        and (c["slug"] in args.country if args.country else c.get("enabled") is True)
    ]
    if not selected:
        raise SystemExit("没有匹配到要抓的国家")

    previous = load_json(PLANS, [])
    if not isinstance(previous, list):
        previous = []
    old_report = load_json(REPORT, {}) if isinstance(load_json(REPORT, {}), dict) else {}

    fx, fx_date = 1.0, ""
    need_fx = True
    try:
        fx, fx_date = ecb_eur_usd()
        log(f"ECB EUR→USD {fx:.5f}（{fx_date}）")
    except Exception as exc:  # noqa: BLE001
        if any(c["slug"] for c in selected):
            log(f"  ! 取不到 ECB 汇率（{exc}）；本次只能采 USD 报价的品牌")
        fx, fx_date = 0.0, ""

    fresh: list[dict] = []
    report = {"fetched_at": now_iso(), "fx": {"EURUSD": fx, "date": fx_date, "source": "ECB"}, "brands": {}}
    failed = False

    for country in selected:
        slug = country["slug"]
        scope = str(country.get("scope") or "local")
        for bslug in AUTO_BY_SCOPE.get(scope, ()):
            time.sleep(BRAND_GAP.get(bslug, 3.0))
        for bslug in AUTO_BY_SCOPE.get(scope, ()):
            # report 的键用品牌本名（airalo / yesim）：区域包与全球包都写 airalo，
            # 否则下面合并旧行时 r["brand_slug"] 对不上 report 的 airalo_region，旧行会被重复保留。
            bkey = bslug.replace("_global", "").replace("_region", "")
            if known and bkey not in known:
                continue
            # EUR 报价的品牌（Airalo）必须拿到汇率，否则跳过（不拿 1.0 冒充）
            if bslug.startswith("airalo") and not fx:
                report["brands"].setdefault(bkey, {})[slug] = {"ok": False, "error": "没有 ECB 汇率，EUR 报价无法换算"}
                continue
            started = time.time()
            try:
                rows = FETCHERS[bslug](country, fx, fx_date)
            except Exception as exc:  # noqa: BLE001 —— 一个品牌挂了不影响别的
                failed = True
                msg = f"{type(exc).__name__}: {exc}"
                log(f"  ! {bslug}/{slug} 抓取失败：{msg}")
                report["brands"].setdefault(bkey, {})[slug] = {
                    "ok": False, "error": msg, "seconds": round(time.time() - started, 1),
                }
                continue
            problems = validate_brand(bkey, slug, rows, previous)
            if problems:
                failed = True
                log(f"  ! {bslug}/{slug} 没过验证门，本次不采信：" + "；".join(problems))
                report["brands"].setdefault(bkey, {})[slug] = {
                    "ok": False, "error": "验证门：" + "；".join(problems), "count": len(rows),
                    "seconds": round(time.time() - started, 1),
                }
                continue
            fresh.extend(rows)
            log(f"  · {bslug}/{slug} {len(rows)} 条")
            report["brands"].setdefault(bkey, {})[slug] = {
                "ok": True, "count": len(rows), "seconds": round(time.time() - started, 1),
            }

    # 失败品牌保留上一版数据：线上不因为一次抓不到而变空（quefalta 纪律）
    kept = []
    for row in previous:
        bslug = row.get("brand_slug")
        cslug = row.get("country")
        got = report["brands"].get(bslug, {}).get(cslug)
        if got is None:
            kept.append(row)          # 本次没跑这个品牌（人工表 / 未开抓器）
        elif not got.get("ok"):
            kept.append(row)          # 本次失败 → 留旧值，旧值的 checked_at 不动
    merged = sorted(kept + fresh, key=lambda r: (r.get("country", ""), r.get("brand_slug", ""), r.get("plan_id", "")))
    report["plans_total"] = len(merged)
    report["stale"] = sorted(
        {f"{b}/{c}" for b, per in report["brands"].items() for c, got in per.items() if not got.get("ok")}
    )

    print(json.dumps(report, ensure_ascii=False, indent=1))
    if args.dry:
        return 0
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    PLANS.write_text(json.dumps(merged, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    log(f"已写入 {PLANS.relative_to(ROOT)}（{len(merged)} 条）与 {REPORT.relative_to(ROOT)}")
    return 1 if (failed and not fresh) else 0


if __name__ == "__main__":
    raise SystemExit(main())
