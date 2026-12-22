#!/usr/bin/env python3
"""CLMOW — IndexNow 提交（Bing 等）。

默认只推「有变化」的 URL：拿当前 sitemap 分片里每个 <loc> 的 <lastmod>，与基线比较，
新出现的 URL 或 lastmod 变了的 URL 才提交（IndexNow 只建议推送新增 / 有改动的页面，
每次把全站 1,500 多个 URL 推一遍会被当成滥用）。分批 POST 给
`https://api.indexnow.org/indexnow`，并打印每批的 HTTP 状态码。

    python3 scripts/indexnow_submit.py                # 只推有变化的 URL（基线见下）
    python3 scripts/indexnow_submit.py --dry-run      # 只统计 / 列出前几条，不发请求
    python3 scripts/indexnow_submit.py --since HEAD~1 # 与某个 git 版本的 sitemap 比较
    python3 scripts/indexnow_submit.py --all          # 推全站（按 sitemap 分片，旧行为）
    python3 scripts/indexnow_submit.py --urls u1 u2   # 只推指定 URL（相对或绝对都行）
    python3 scripts/indexnow_submit.py --endpoint https://www.bing.com/indexnow  # 换端点（Bing 自家入口）

基线（比较对象）按优先级：
  1. `--since <git 版本>`：取该版本里提交过的 sitemap 分片；
  2. `reports/indexnow-last.json`：上一次成功提交后写下的「URL → lastmod」快照（本地文件，不进仓库）；
  3. 都没有时取 git `HEAD~1`（上一个提交）。默认口径在 2026-12-07 从 HEAD 改成 HEAD~1：
     站点是「构建产物一提交就上线」，所以推送后跑时 HEAD 里已经是刚生成的新 sitemap，
     拿 HEAD 做基线永远 0 条；HEAD~1 才是「这次提交改了什么」。HEAD~1 不存在时退回 HEAD。
  成功提交（非 --dry-run）后会刷新第 2 项的快照。

规则：
  · `/404.html` 带 noindex，推它只会让搜索引擎多抓一遍无效页，永远排除；
  · 任何以 `indexnow-` 开头的临时 JSON / 非站点路径一律跳过；
  · `www.bricksub.com` 与 `http://` 一律改写成 `https://bricksub.com/`（请求体的 host 只能是
    bricksub.com，混进别的 host 整批都会被拒），其它域名直接丢弃；
  · IndexNow 单次请求上限 10,000 条，这里按 1,000 条一批，稳妥且便于看状态码。
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://clmow.github.io"
KEY = "e4ecde03aa1a475c932d455016e9b95b"
ENDPOINT = "https://api.indexnow.org/indexnow"
BATCH = 1000

STATE = ROOT / "reports" / "indexnow-last.json"

_LOC_RE = re.compile(r"<loc>\s*(.*?)\s*</loc>", re.S)
_URL_RE = re.compile(r"<url>(.*?)</url>", re.S)
_LASTMOD_RE = re.compile(r"<lastmod>\s*(.*?)\s*</lastmod>", re.S)
_SHARD_RE = re.compile(r"^sitemap-\d+\.xml$")


def _shard_entries(xml: str) -> dict[str, str]:
    """一个分片里的 {loc: lastmod}。"""
    out: dict[str, str] = {}
    for block in _URL_RE.findall(xml):
        loc = _LOC_RE.search(block)
        if not loc:
            continue
        mod = _LASTMOD_RE.search(block)
        out[loc.group(1).strip()] = mod.group(1).strip() if mod else ""
    return out


def current_lastmods() -> dict[str, str]:
    """工作区里当前 sitemap 分片的 {loc: lastmod}。"""
    out: dict[str, str] = {}
    for shard in sorted(ROOT.glob("sitemap-[0-9]*.xml")):
        out.update(_shard_entries(shard.read_text(encoding="utf-8")))
    return out


def git_lastmods(ref: str) -> dict[str, str] | None:
    """某个 git 版本里提交过的 sitemap 分片的 {loc: lastmod}；取不到返回 None。"""
    try:
        names = subprocess.run(
            ["git", "ls-tree", "--name-only", ref],
            cwd=ROOT, capture_output=True, text=True, check=True,
        ).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        return None
    out: dict[str, str] = {}
    for name in names:
        if not _SHARD_RE.match(name):
            continue
        try:
            xml = subprocess.run(
                ["git", "show", f"{ref}:{name}"],
                cwd=ROOT, capture_output=True, text=True, check=True,
            ).stdout
        except (OSError, subprocess.CalledProcessError):
            return None
        out.update(_shard_entries(xml))
    return out


def baseline(since: str | None) -> tuple[dict[str, str], str]:
    """比较基线与它的来源说明（见模块说明里的优先级）。"""
    if since:
        got = git_lastmods(since)
        if got is None:
            raise SystemExit(f"--since {since}：取不到这个 git 版本里的 sitemap 分片")
        return got, f"git {since}"
    if STATE.exists():
        try:
            return json.loads(STATE.read_text(encoding="utf-8")), STATE.relative_to(ROOT).as_posix()
        except (OSError, ValueError):
            pass
    got = git_lastmods("HEAD~1")
    if got is None:  # 仓库只有一个提交 / 浅克隆取不到父提交：退回 HEAD
        got = git_lastmods("HEAD")
        return (got or {}), "git HEAD"
    return got, "git HEAD~1（上一个提交）"


def changed_urls(now: dict[str, str], base: dict[str, str]) -> list[str]:
    """新出现的 URL，或 lastmod 与基线不同的 URL（保持 sitemap 里的顺序）。"""
    return [loc for loc, mod in now.items() if base.get(loc) != mod]


def sitemap_urls() -> list[str]:
    """按 sitemap 索引列出的分片读取全部 <loc>（不含索引自身的那几行）。"""
    out: list[str] = []
    index = ROOT / "sitemap.xml"
    shards: list[Path] = []
    if index.exists():
        for loc in _LOC_RE.findall(index.read_text(encoding="utf-8")):
            name = loc.rstrip("/").rsplit("/", 1)[-1]
            p = ROOT / name
            if name.endswith(".xml") and p.exists():
                shards.append(p)
    if not shards:
        shards = sorted(ROOT.glob("sitemap-[0-9]*.xml"))
    for shard in shards:
        out += _LOC_RE.findall(shard.read_text(encoding="utf-8"))
    return out


def clean(urls: list[str]) -> list[str]:
    seen: set[str] = set()
    keep: list[str] = []
    for u in urls:
        u = u.strip()
        if not u:
            continue
        if u.startswith("/"):
            u = SITE + u
        # www 与 http 统一改写成 https://bricksub.com/：请求体的 host 写死为 bricksub.com，
        # 混进别的 host 会让整批被拒；其它域名一律丢弃
        u = re.sub(r"^https?://(?:www\.)?clmow\.github\.io(?=/|$)", SITE, u)
        if not u.startswith(SITE + "/"):
            if u == SITE:
                u = SITE + "/"
            else:
                continue
        path = u[len(SITE):]
        if path.startswith("/404") or "indexnow-" in path:
            continue
        if u in seen:
            continue
        seen.add(u)
        keep.append(u)
    return keep


def submit(urls: list[str], endpoint: str = ENDPOINT) -> int:
    fails = 0
    for i in range(0, len(urls), BATCH):
        chunk = urls[i:i + BATCH]
        body = json.dumps(
            {
                "host": "clmow.github.io",
                "key": KEY,
                "keyLocation": f"{SITE}/{KEY}.txt",
                "urlList": chunk,
            },
            ensure_ascii=False,
        ).encode()
        req = urllib.request.Request(
            endpoint, data=body, method="POST",
            headers={
                "Content-Type": "application/json; charset=utf-8",
                # 2026-12-07 站长口径：别伪装浏览器 UA，用自己的产品署名（IndexNow 不要求 UA）
                "User-Agent": "CLMOWIndexNow/1.0",
            },
        )
        code, retry_after = _post(req)
        attempt = 0
        # 429 = 被限流（IndexNow 对短时间大量提交会拒）：按 Retry-After / 指数退避重试，
        # 最多 3 次（服务器给了 Retry-After 就用它的值，上限 60s；没给就 5s → 15s → 30s）。
        while code == 429 and attempt < 3:
            wait = min(retry_after, 60) if retry_after else (5, 15, 30)[attempt]
            attempt += 1
            print(f"  批次 {i // BATCH + 1}：429 限流，{wait:g}s 后第 {attempt} 次重试")
            time.sleep(wait)
            code, retry_after = _post(req)
        ok = code in (200, 202)
        if not ok:
            fails += 1
        print(f"  批次 {i // BATCH + 1}：{len(chunk)} 条 → HTTP {code}{'' if ok else '（失败）'}")
    return fails


def _post(req: urllib.request.Request) -> tuple[int, float]:
    """发一次，返回 (状态码, Retry-After 秒数)。网络错误也归成状态码：-1。"""
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return resp.status, 0.0
    except urllib.error.HTTPError as exc:  # 200/202 之外都算失败
        try:
            return exc.code, float(exc.headers.get("Retry-After") or 0)
        except (TypeError, ValueError):
            return exc.code, 0.0
    except Exception as exc:  # 网络问题
        print(f"  请求失败 {exc}")
        return -1, 0.0


def parse_args(argv: list[str]) -> argparse.Namespace:
    ap = argparse.ArgumentParser(description="IndexNow 提交：默认只推 sitemap 里有变化的 URL")
    ap.add_argument("--dry-run", action="store_true", help="只统计 / 列出前几条，不发请求")
    ap.add_argument("--endpoint", default=ENDPOINT, metavar="URL", help=f"提交端点（默认 {ENDPOINT}）")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--urls", nargs="+", metavar="URL", help="只推这些 URL（相对或绝对都行）")
    mode.add_argument("--all", action="store_true", help="推 sitemap 里的全部 URL")
    mode.add_argument("--since", metavar="GIT_REF", help="与该 git 版本里的 sitemap 比较，只推有变化的")
    return ap.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    now: dict[str, str] | None = None
    if args.urls:
        raw = args.urls
        note = "指定 URL"
    elif args.all:
        raw = sitemap_urls()
        note = "全站 sitemap"
    else:
        now = current_lastmods()
        base, src = baseline(args.since)
        raw = changed_urls(now, base)
        note = f"相对 {src} 有变化（新增或 lastmod 变动）"
    urls = clean(raw)
    print(f"待提交 {len(urls)} 个 URL（{note}；已排除 /404.html 与临时文件）")
    if args.dry_run:
        for u in urls[:10]:
            print("  " + u)
        return
    if not urls:
        print("没有需要提交的 URL")
        if now is not None:
            write_state(now)
        return
    fails = submit(urls, args.endpoint)
    print("全部提交成功" if not fails else f"{fails} 个批次失败")
    if fails:
        raise SystemExit(1)
    if now is not None or args.all:
        write_state(now if now is not None else current_lastmods())


def write_state(now: dict[str, str]) -> None:
    """记下这次提交时的 {URL: lastmod}，下次只推与它不同的（reports/ 不进仓库）。"""
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(now, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
