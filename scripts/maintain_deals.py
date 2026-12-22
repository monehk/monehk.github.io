#!/usr/bin/env python3
"""CLMOW — 数据维护脚本。

做四件事：
  1. 去重：同一活动（同标题或同链接）只保留信息更全 / 更新更近的一条；
     默认只报告、不删除（2026-12-06）；确认后加 `--dedupe` 才会删，并把旧 id 写进
     data/redirects.json、从 deals_en.json 同步删掉，避免旧链接 404 与构建报「多出 id」；
  2. 状态：按截止时间标记 active / expiring_soon(<=7 天) / expired；
  3. 归档：过期条目全部归入档案并永久保留（供 SEO 长尾收录与查档，不再按天数清理）；
  4. 输出：回写 data/deals.json、更新 data/meta.json 与 sitemap.xml。

用法：python3 scripts/maintain_deals.py [--dry-run] [--verify-urls]

  --verify-urls  顺带做一次官方活动页的 HTTP 状态码排查（定时巡检每轮都跑）：
                 只打印报告，从不改数据、也不自动归档——404/410 是「可能下架」的线索，
                 要不要归档由人看过页面再决定；超时 / 连不上单列，不当成下架。
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

from common import (  # noqa: E402
    ARCHIVE_RETENTION,
    CAT_META,
    CLOSING_WINDOW_DAYS,
    DATA,
    EXPIRING_DAYS,
    META,
    compute_status,
    dedup_key,
    ensure_added_at,
    has_banned,
    scrub_banned,
    now_local,
    parse_date,
    sitemap_shards,
    today_local,
    value_num_live,
    write_sitemap,
)


def norm_title(title: str) -> str:
    """用于判重的标题归一化：去空白、标点与常见后缀词。"""
    text = title.lower()
    text = re.sub(r"[\(\)\[\]【】（）·\-—_/|,:：，。!！?？\"'“”‘’\s]+", "", text)
    return text


def region_signature(deal: dict) -> str:
    """同品牌不同区（美区 / 英区 / EEA 欧区 / 全球站 …）不得视为同一条。

    优先取标题开头的 [区域] 标签；没有标签时退回 regions 字段前段文字，
    保证旧数据与新增条目都不会把两个地区版本合并掉。
    """
    match = re.match(r"^\s*[\[【]([^\]】]{1,24})[\]】]", deal.get("title") or "")
    tag = match.group(1) if match else ""
    tag = re.sub(r"[\s·,，。;；:：/|()（）\-—]+", "", tag.lower())
    body = re.sub(r"[\s·,，。;；:：/|()（）\-—]+", "", (deal.get("regions") or "").lower())[:60]
    return tag or body


def completeness(deal: dict) -> int:
    score = 0
    for key in ("content", "conditions", "regions", "url", "source", "risk", "highlight"):
        if deal.get(key):
            score += 1
    score += len(deal.get("steps") or [])
    if deal.get("verified"):
        score += 2
    return score


def dedupe(deals: list[dict], apply: bool = False) -> tuple[list[dict], list[str], list[tuple[str, str]]]:
    """同标题 + 同区域，或同官方链接 + 同区域才算重复，保留更完整的一条。

    区域参与判重：TopCashback 美区/英区/德区、Sendwave 美区/欧区这类同名活动
    必须各自保留。

    2026-12-06：默认**只报告不删除**。以前这里静默丢掉重复条目，旧 id 的页面直接 404
    （没有 redirects），deals_en.json 里还会留下没有对应中文的 id，下一次构建直接停站。
    现在把「删谁、留谁」列出来；确认后再跑 `--dedupe`，才会同时：
      · 从 deals.json 删掉重复条目；
      · 从 deals_en.json 删掉同一批 id（否则 validate 会报「多出未对应的 id」）；
      · 在 data/redirects.json 给旧 id 写一跳（旧 id → 保留的 id），构建时生成跳转占位页。
    三份文件先写临时文件再 os.replace，避免一半新一半旧。
    """
    kept: list[dict] = []
    dropped: list[str] = []
    pairs: list[tuple[str, str]] = []
    seen_title: dict[str, int] = {}
    seen_url: dict[str, int] = {}

    for deal in deals:
        region = region_signature(deal)
        # 两把键都只在有实际内容时才参与判重：标题归一化后为空、或官方链接为空的条目，
        # 原来会拼出「@@」「|ai|$10|」这种空键，同分类同价值同区域的无链接条目就被误判成重复
        # （url_key 带分隔符，永远不是空串）。
        norm = norm_title(deal.get("title") or "")
        title_key = f"{norm}@@{region}" if norm else ""
        url = (deal.get("url") or "").rstrip("/").lower()
        url_key = "|".join([url, deal.get("category", ""), deal.get("value", ""), region]) if url else ""
        existing_idx = None
        if title_key and title_key in seen_title:
            existing_idx = seen_title[title_key]
        elif url_key and url_key in seen_url:
            existing_idx = seen_url[url_key]

        if existing_idx is None:
            idx = len(kept)
            kept.append(deal)
            if title_key:
                seen_title[title_key] = idx
            if url_key:
                seen_url[url_key] = idx
            continue

        old = kept[existing_idx]
        if completeness(deal) > completeness(old):
            dropped.append(f"{old['id']}（重复；更完整的是 {deal['id']}）")
            pairs.append((old["id"], deal["id"]))
            if apply:
                kept[existing_idx] = deal
                if title_key:
                    seen_title[title_key] = existing_idx
                if url_key:
                    seen_url[url_key] = existing_idx
            else:
                # 报告模式：一条都不删，重复项也原样留在返回列表里
                kept.append(deal)
        else:
            dropped.append(f"{deal['id']}（重复于 {old['id']}）")
            pairs.append((deal["id"], old["id"]))
            if not apply:
                # 同上：不带 --dedupe 时这里只是「报告」，调用方按返回值回写数据，
                # 少了这一行就会在报告模式下照样删掉重复项（2026-12-06 修复）。
                kept.append(deal)
    return kept, dropped, pairs


# ---------------------------------------------------------- 官网活动页状态码排查
URL_CHECK_UA = "Mozilla/5.0 (compatible; YangMaoBot/1.0; +https://bricksub.com/)"
# 这些状态码就单独归类为「需要登录 / 被拦」，不当成下架
URL_CHECK_SOFT_CODES = {401, 403, 405, 429, 501}


def probe_url(url: str, timeout: float = 6.0) -> tuple[int | None, str]:
    """探一个地址的 HTTP 状态：返回 (状态码, 错误类型)；连不上时状态码为 None。

    先发 HEAD（快、不少流量），但 HEAD 的结果不能单独当结论：不少站点对 HEAD 直接回
    404 / 405 / 403（Bank of America 的 promotions 页就是 GET 200、HEAD 404），
    所以只要 HEAD 不是 2xx/3xx（或者连 HEAD 都发不出去），一律用 GET 复核一次，
    以 GET 的状态码为准；两个请求都连不上才算「连不上」。
    """
    headers = {"User-Agent": URL_CHECK_UA, "Accept": "text/html,*/*;q=0.8"}
    # 数据里存的是中文原址（工行那类），URL 里的汉字必须先百分号编码；
    # 不编码时 urllib 直接抛 UnicodeEncodeError，会被误记成「连不上」。
    target = urllib.parse.quote(url, safe=":/?#[]@!$&'()*+,;=%")

    def status(method: str) -> int:
        req = urllib.request.Request(target, method=method, headers=headers)
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return int(getattr(resp, "status", 0) or 0)

    try:
        head = status("HEAD")
        if 200 <= head < 400:
            return head, ""
    except urllib.error.HTTPError:
        pass  # 4xx / 5xx：下面用 GET 复核
    except Exception:  # noqa: BLE001 - 超时 / DNS / TLS：也再试一次 GET
        pass

    try:
        return status("GET"), ""
    except urllib.error.HTTPError as err:
        return int(err.code), ""
    except Exception as err:  # noqa: BLE001
        return None, type(err).__name__


def verify_urls(deals: list[dict], limit: int = 0, timeout: float = 6.0, workers: int = 3) -> dict:
    """官方活动页状态码排查（只出报告）。

    定时巡检每轮跑一次（action 里的 `maintain_deals.py --verify-urls`）：发现 404 / 410
    就说明活动页很可能已经下架，交给人打开页面核实后再决定要不要归档。
    这里刻意不做三件事：不改数据、不自动归档、不把「超时 / 连不上」当成下架——
    出网受限或对方慢的时候，后者会把一整批好条目误判成失效。
    """
    targets = [
        (str(deal.get("id") or ""), str(deal.get("url") or "").strip())
        for deal in deals
        if deal.get("status") != "expired"
    ]
    targets = [(i, u) for i, u in targets if u.lower().startswith(("http://", "https://"))]
    if limit > 0:
        targets = targets[:limit]
    if not targets:
        print("官网活动页体检：没有可检查的地址")
        return {"checked": 0}

    print(f"官网活动页体检：检查 {len(targets)} 条（超时 {timeout:g}s，{workers} 并发）…")

    def check(item: tuple[str, str]) -> tuple[str, str, int | None, str]:
        deal_id, url = item
        code, err = probe_url(url, timeout)
        # 并发下偶尔会撞上出口限流（URLError）：连不上就多试两次再说，
        # 否则一轮报告里会挂出一大串假「连不上」。
        for backoff in (0.6, 1.4):
            if code is not None:
                break
            time.sleep(backoff)
            code, err = probe_url(url, timeout)
        return deal_id, url, code, err

    results = []
    with ThreadPoolExecutor(max_workers=max(1, min(workers, len(targets)))) as pool:
        futures = {pool.submit(check, item): item for item in targets}
        for fut in futures:
            results.append(fut.result())

    dead = [(i, u, c) for i, u, c, _ in results if c in (404, 410)]
    broken = [(i, u, c) for i, u, c, _ in results if c and c >= 500]
    blocked = [(i, u, c) for i, u, c, _ in results if c and c in URL_CHECK_SOFT_CODES]
    unreachable = [(i, u, e) for i, u, c, e in results if c is None]
    ok = [r for r in results if r[2] is not None and r[2] not in URL_CHECK_SOFT_CODES
          and r[2] not in (404, 410) and r[2] < 500]

    print(f"  正常 {len(ok)} · 需要登录/被拦 {len(blocked)} · 可能已下架 {len(dead)} · "
          f"5xx {len(broken)} · 连不上 {len(unreachable)}")
    if dead:
        print("  404 / 410（打开页面核实后再决定是否归档）：")
        for deal_id, url, code in dead:
            print(f"    - {deal_id} [{code}] {url}")
    if broken:
        print("  5xx（站点自己出问题，先别动数据）：")
        for deal_id, url, code in broken:
            print(f"    - {deal_id} [{code}] {url}")
    if blocked:
        print("  401/403/405/429（需要登录或限流，不算下架）：")
        for deal_id, url, code in blocked[:10]:
            print(f"    - {deal_id} [{code}] {url}")
        if len(blocked) > 10:
            print(f"    …另有 {len(blocked) - 10} 条")
    if unreachable:
        print("  连不上 / 超时（网络问题，不算下架）：")
        for deal_id, url, err in unreachable[:10]:
            print(f"    - {deal_id} [{err}] {url}")
        if len(unreachable) > 10:
            print(f"    …另有 {len(unreachable) - 10} 条")
    print("  说明：本次只出报告，数据一个字段都没改；归档请在核实页面后手工决定。")
    return {
        "checked": len(results), "ok": len(ok), "blocked": len(blocked),
        "dead": [i for i, _, _ in dead], "broken": [i for i, _, _ in broken],
        "unreachable": [i for i, _, _ in unreachable],
    }


DATA_EN = ROOT / "data" / "deals_en.json"
REDIRECTS = ROOT / "data" / "redirects.json"


def _write_json_atomic(path: Path, value, indent: int = 1) -> None:
    """先写同目录临时文件再 os.replace：中途失败不会留下写了一半的 JSON。"""
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=indent) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def _dedupe_side_effects(pairs: list[tuple[str, str]]) -> tuple[dict, dict]:
    """--dedupe 的连带清理：英文翻译同步删 id，旧 id 写 redirects；冲突时停手。

    返回 (deals_en, redirects)，两个都要写盘。任何一步不成立就 SystemExit(1)，
    在写 deals.json 之前退出，三份文件不会一半新一半旧。
    """
    en_map = json.loads(DATA_EN.read_text(encoding="utf-8")) if DATA_EN.exists() else {}
    if not isinstance(en_map, dict):
        raise SystemExit(f"{DATA_EN.name} 必须是 {{id: 翻译}} 对象，已停止")
    redirects = json.loads(REDIRECTS.read_text(encoding="utf-8")) if REDIRECTS.exists() else {}
    if not isinstance(redirects, dict):
        raise SystemExit(f"{REDIRECTS.name} 必须是 {{旧 id: 去处}} 对象，已停止")
    # 三条同源条目可能形成 A→B、B→C 的链：跳转必须落到最终保留的那条，
    # 否则占位页会指向一个也刚被删掉的 id（构建会报「去处不存在」）。
    raw_map = {loser: winner for loser, winner in pairs}
    resolved: dict[str, str] = {}
    for loser in raw_map:
        target, seen = raw_map[loser], {loser}
        while target in raw_map and target not in seen:
            seen.add(target)
            target = raw_map[target]
        resolved[loser] = target
    for loser, winner in resolved.items():
        if not loser or not winner or loser == winner:
            raise SystemExit(f"去重结果异常：{loser!r} → {winner!r}")
        en_map.pop(loser, None)
        old_target = redirects.get(loser)
        if old_target and old_target != winner:
            raise SystemExit(
                f"{loser} 已有跳转指向 {old_target}，与本次去重的去处 {winner} 冲突；"
                "请先人工确认 data/redirects.json"
            )
        redirects[loser] = winner
    return en_map, redirects


def _guide_referenced_ids() -> dict[str, list[str]]:
    """指南里引用的条目 id → 引用它的指南 slug 列表（--dedupe 删 id 之前查用，2026-12-07 #8）。

    直接复用 build_site 的 GUIDES 数据（i18n 内置指南 + content/guides/*.md）：
    _guide_deal_ids 会把榜单项、对比表行、近期变动与文章式指南的条目链接都收进来。
    加载失败就停手：查不到引用就删，下次构建会因为「指南引用了不存在的条目」停站。
    """
    try:
        import build_site  # 延迟导入：只有要删 id 时才付这份加载成本
    except Exception as exc:  # pragma: no cover - 仅在仓库结构损坏时发生
        raise SystemExit(f"无法加载指南引用检查（{exc}），已停止去重：避免删掉被指南引用的 id") from exc
    refs: dict[str, list[str]] = {}
    for slug, guide in build_site.GUIDES.items():
        ids: list[str] = []
        build_site._guide_deal_ids(guide.get("sections", []), ids)
        build_site._guide_deal_ids(guide.get("table", []), ids)
        for did in ids:
            refs.setdefault(did, []).append(slug)
    return refs


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="只打印结果，不写文件")
    parser.add_argument(
        "--dedupe", action="store_true",
        help="真正删除重复条目（同时清 deals_en.json 并给旧 id 写 redirects；默认只报告）",
    )
    parser.add_argument(
        "--verify-urls", action="store_true",
        help="顺带排查官方活动页状态码（只出报告，不改数据、不自动归档）",
    )
    parser.add_argument(
        "--verify-limit", type=int, default=0, metavar="N",
        help="--verify-urls 最多检查多少条（0 = 全部在效条目）",
    )
    parser.add_argument(
        "--verify-timeout", type=float, default=6.0, metavar="SEC",
        help="--verify-urls 单条超时秒数（默认 6）",
    )
    args = parser.parse_args()

    if not DATA.exists():
        print(f"missing {DATA}", file=sys.stderr)
        return 1

    today = today_local()
    raw_deals = json.loads(DATA.read_text(encoding="utf-8"))
    before = len(raw_deals)
    # 缺 id 的条目无法生成页面，去重 / 排序里 d["id"] 也会 KeyError（2026-12-07 #4）：
    # 本次维护不处理它们，写回时原样保留在数据文件末尾（不静默删数据）。
    bad_entries = [
        d for d in raw_deals if not isinstance(d, dict) or not str(d.get("id") or "").strip()
    ]
    deals = [d for d in raw_deals if isinstance(d, dict) and str(d.get("id") or "").strip()]
    if bad_entries:
        print(
            f"  ! {len(bad_entries)} 条条目没有 id，本次维护不处理（构建时也会被暂停），请检查数据来源",
            file=sys.stderr,
        )
    by_id = {str(d.get("id")): d for d in deals}  # 去重被拒时把条目放回列表用

    # 违禁词兜底（2026-12-05）：数据被旧快照整份覆盖时，「站长」会跟着回来；这里按固定表改写。
    scrubbed = 0
    for deal in deals:
        for key, val in list(deal.items()):
            if isinstance(val, str) and has_banned(val):
                deal[key] = scrub_banned(val)
                scrubbed += 1
            elif isinstance(val, list) and any(isinstance(x, str) and has_banned(x) for x in val):
                deal[key] = [scrub_banned(x) if isinstance(x, str) else x for x in val]
                scrubbed += 1
    if scrubbed:
        print(f"  ! 违禁词：改写了 {scrubbed} 个字段里的「站长」")

    deals, dropped, dup_pairs = dedupe(deals, apply=args.dedupe)

    # --dedupe 删 id 前的护栏（2026-12-07 #8）：被指南引用 / 已被 redirects 指向的 id 不能删。
    # 删了之后数据已经写盘，之后每次构建都会因为「指南引用了不存在的条目」或「跳转去处不存在」失败。
    refused: list[str] = []
    if dup_pairs and args.dedupe:
        guide_refs = _guide_referenced_ids()
        redirects_now = json.loads(REDIRECTS.read_text(encoding="utf-8")) if REDIRECTS.exists() else {}
        redirect_targets = (
            {str(v) for v in redirects_now.values()} if isinstance(redirects_now, dict) else set()
        )
        kept_pairs = []
        refused_pairs = []
        for loser, winner in dup_pairs:
            why = []
            if loser in guide_refs:
                why.append("指南 " + "、".join(dict.fromkeys(guide_refs[loser])) + " 引用了它")
            if loser in redirect_targets:
                why.append("data/redirects.json 里已有跳转指向它")
            if why:
                refused.append(f"{loser}（重复于 {winner}）：" + "；".join(why) + " —— 保留不删")
                refused_pairs.append((loser, winner))
            else:
                kept_pairs.append((loser, winner))
        if refused_pairs:
            # dedupe(apply=True) 已经把这些条目从列表里拿掉了：放回去（后面统一按状态 / 价值重排，位置不影响）
            kept_ids = {str(d.get("id")) for d in deals}
            for loser, _ in refused_pairs:
                if loser not in kept_ids and loser in by_id:
                    deals.append(by_id[loser])
            refused_ids = {loser for loser, _ in refused_pairs}
            dropped = [line for line in dropped if line.split("（")[0] not in refused_ids]
            dup_pairs = kept_pairs

    archived, pruned = 0, []
    for deal in deals:
        deal["status"] = compute_status(deal, today)
        if deal["status"] == "expired":
            archived += 1
        # 过期条目一律保留：pruned 恒为空，不做任何删除（SEO 长尾需要长期收录）。

    deals = [d for d in deals if d["id"] not in pruned]

    # 入库时间：新条目补 added_at，老条目已回填过，不动
    if ensure_added_at(deals):
        print("  - 入库时间：为新条目补写了 added_at")

    for deal in deals:
        # 去重键每轮重算：手工追加的条目不用记着填，改了品牌 / 分类 / 区域也会自动跟上
        deal["dedup_key"] = dedup_key(deal)
        # 无截止日统一写空串（历史数据里混着 "" 与 null 两种写法，解析结果一样，但口径不一）
        if deal.get("end") is None:
            deal["end"] = ""
        deal.setdefault("last_verified", "待核实")
        # 过期条目的 value_num 不再改写成 0（原值保留）：排序 / 排名 / gold 样式
        # 统一走 common.value_num_live()，按 status 把已结束条目当 0 处理。

    active = [d for d in deals if d["status"] == "active"]
    expiring = [d for d in deals if d["status"] == "expiring_soon"]
    expired = [d for d in deals if d["status"] == "expired"]
    closing_30d = [
        d
        for d in active + expiring
        if parse_date(d.get("end", "")) and 0 <= (parse_date(d["end"]) - today).days <= CLOSING_WINDOW_DAYS
    ]

    # 排序：进行中按价值降序，即将截止紧随其后，过期按结束日期升序（页面上的归档区会自己倒序重排）
    deals.sort(
        key=lambda d: (
            {"active": 0, "expiring_soon": 1, "expired": 2}[d["status"]],
            -value_num_live(d),
            d.get("end") or "9999-12-31",
        )
    )

    now = now_local()
    meta = {
        "last_updated": now.isoformat(timespec="seconds"),
        "last_updated_human": now.strftime("%Y-%m-%d %H:%M"),
        "timezone": "Asia/Shanghai",
        "counts": {
            "total": len(deals),
            "active": len(active) + len(expiring),
            "expiring_soon": len(expiring),
            "closing_30d": len(closing_30d),
            "expired": len(expired),
        },
        "categories": {
            key: len([d for d in active + expiring if d.get("category") == key])
            for key in CAT_META
        },
        "archive_retention_days": ARCHIVE_RETENTION,
        "expiring_threshold_days": EXPIRING_DAYS,
    }

    print(f"载入 {before} 条 → 去重后 {len(deals)} 条")
    for line in dropped:
        print(f"  - 去重：{line}")
    if refused:
        print(f"  ! 拒绝去重 {len(refused)} 条（仍被引用，删了会让下次构建停站）：", file=sys.stderr)
        for line in refused:
            print("    - " + line, file=sys.stderr)
    if dropped and not args.dedupe:
        print(
            f"  ! 发现 {len(dropped)} 条重复，本次未删除（保持数据与英文翻译一致）。"
            "确认后运行 python3 scripts/maintain_deals.py --dedupe 清理："
            "会同时写 redirects 并同步 deals_en.json。",
            file=sys.stderr,
        )
    print(f"  状态：进行中 {meta['counts']['active']}（其中 7 天内截止 {len(expiring)}）· 已归档 {len(expired)}")
    if pruned:
        for pid in pruned:
            print(f"  - 清理：{pid}")
    else:
        print("  - 清理：无（过期条目永久保留，不再删除）")

    if args.dry_run:
        print("dry-run：未写入任何文件")
        if args.verify_urls:
            verify_urls(deals, limit=args.verify_limit, timeout=args.verify_timeout)
        return 0

    en_map = redirects = None
    if dup_pairs and args.dedupe:
        en_map, redirects = _dedupe_side_effects(dup_pairs)
    _write_json_atomic(DATA, deals + bad_entries, 1)
    if en_map is not None and redirects is not None:
        _write_json_atomic(DATA_EN, en_map, 1)
        _write_json_atomic(REDIRECTS, redirects, 1)
    _write_json_atomic(META, meta, 2)
    write_sitemap(deals, today)
    print(f"已写入 {DATA.name}、{META.name}、sitemap.xml（索引 + {len(sitemap_shards())} 个分片 + sitemap-plain.xml）")
    if args.verify_urls:
        verify_urls(deals, limit=args.verify_limit, timeout=args.verify_timeout)
    if refused:
        print(
            f"\n  ! {len(refused)} 条重复因为被引用而没有删除。先处理引用（改指南里的 id / 清 redirects）后再跑 --dedupe。",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
