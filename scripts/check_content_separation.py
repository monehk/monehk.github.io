#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""攻略（guides）与情报条目（deals）不得互相混入。

Jun 2026-12-21：文章和情报不能相互乱写。
  · 合集 / 盘点 / 教程类 → content/guides/
  · 单个 offer → content/deals/
  · 两者关联只用 guides 的 linked_deals 或 deals 的 guide 引用字段，不复制正文

判定：
  deal  必须有 brand + link + value，且不得有 date（date 是 guides 的字段）
  guide 必须有 date，且不得有 brand / link / value（那是 deal 的字段）
退出码：0 通过，1 有混入。
"""
from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEAL_KEYS = ("brand", "link", "value")
GUIDE_KEYS = ("date",)


def front_matter(text: str) -> dict[str, str]:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    out = {}
    for line in m.group(1).split("\n"):
        mm = re.match(r"^([a-z_]+):", line)
        if mm:
            out[mm.group(1)] = line
    return out


def main() -> int:
    problems = []
    for p in sorted((ROOT / "content" / "deals").glob("*.md")):
        if p.name.upper() == "README.MD":
            continue
        fm = front_matter(p.read_text(encoding="utf-8"))
        missing = [k for k in DEAL_KEYS if k not in fm]
        if missing:
            problems.append(f"deals/{p.name}: 缺 {', '.join(missing)}（不像 offer 条目）")
        if "date" in fm:
            problems.append(f"deals/{p.name}: 出现 date 字段（guides 专用）")
    for p in sorted((ROOT / "content" / "guides").glob("*.md")):
        if p.name.upper() == "README.MD":
            continue
        fm = front_matter(p.read_text(encoding="utf-8"))
        if not any(k in fm for k in GUIDE_KEYS):
            problems.append(f"guides/{p.name}: 缺 date（不像攻略）")
        for k in DEAL_KEYS:
            if k in fm:
                problems.append(f"guides/{p.name}: 出现 {k} 字段（deals 专用）")
    if problems:
        print(f"内容分离检查失败：{len(problems)} 处")
        for x in problems[:40]:
            print("  -", x)
        return 1
    nd = len(list((ROOT / "content" / "deals").glob("*.md")))
    ng = len(list((ROOT / "content" / "guides").glob("*.md")))
    print(f"内容分离检查通过：{nd} 条 deals / {ng} 篇 guides，无互相混入")
    return 0


if __name__ == "__main__":
    sys.exit(main())
