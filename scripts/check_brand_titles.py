#!/usr/bin/env python3
"""英文页 <title> 里不许再出现旧品牌「Deal Hunter」（2026-12-10 全量查 bug 报告 P1 的防回归断言）。

2026-12-10 的事故：页脚那次「整文件提交」把 build_site.py 的 _SITE_NAMES 改回旧值，
323 个英文详情页的 <title> 变回「… · Deal Hunter」，构建 EXIT 0、线上二十多分钟没人发现，
是人工一条条数出来的（en 902 页里 323 页命中）。check_titles.py 只量宽度、又不在 CI 里跑，
拦不住这类「品牌串被整文件提交盖回去」的回归。

现在这条写进构建本身：build_site 收尾时调用本模块的 hits()，有命中就停构建；也能单独跑：

    python3 scripts/check_brand_titles.py           # 命中 0 退出码 0，有命中退出码 1
    python3 scripts/check_brand_titles.py --list    # 把每个命中的页面和它的 <title> 列出来

口径：只看英文产物（en/**/*.html）的 <title>。og:site_name / JSON-LD / 页面可见品牌
本来就是「Deal Hunter」，不在本检查范围内（b655145 就已声明那些不动，见查 bug 报告 P1 #1 遗留）。
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BAD = "Deal Hunter"  # 英文品牌从 2026-12-07 19:28 起统一为 CLMOW
TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.S | re.I)


def title_of(text: str) -> str | None:
    m = TITLE_RE.search(text)
    return re.sub(r"\s+", " ", m.group(1)).strip() if m else None


def hits(root: Path = ROOT) -> list[tuple[str, str]]:
    """英文产物里 <title> 含旧品牌的所有页面：[(相对仓库根的路径, 标题)]。"""
    out: list[tuple[str, str]] = []
    base = root / "en"
    if not base.is_dir():
        return out
    for path in sorted(base.rglob("*.html")):
        title = title_of(path.read_text(encoding="utf-8", errors="replace"))
        if title and BAD in title:
            out.append((path.relative_to(root).as_posix(), title))
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="英文页 <title> 旧品牌「Deal Hunter」断言")
    ap.add_argument("--list", action="store_true", help="列出每个命中的页面与标题")
    ap.add_argument("--root", default=str(ROOT), help="检查哪个目录（默认仓库根）")
    args = ap.parse_args()
    bad = hits(Path(args.root))
    if not bad:
        print("英文页 <title> 旧品牌检查通过：0 个页面含「Deal Hunter」")
        return 0
    for rel, title in bad:
        if args.list:
            print(f"  · {rel}：{title}")
        print(f"::error file={rel}::<title> 含旧品牌「Deal Hunter」（应为「| CLMOW」）：{title}", file=sys.stderr)
    print(
        f"英文页 <title> 有 {len(bad)} 个命中旧品牌「Deal Hunter」"
        "（品牌从 2026-12-07 起统一为 CLMOW，后缀由 build_site._SITE_NAMES / _suffix 决定）",
        file=sys.stderr,
    )
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
