#!/usr/bin/env python3
"""maintain_deals.dedupe 回归测试（2026-12-06 修复报告模式误删）。

用法：python3 scripts/test_dedupe.py

覆盖：
  1. 不带 --dedupe（apply=False）时，重复项一条都不删，连续跑两遍数据也不变；
  2. 同标题不同区服不算重复（美区 / 英区各留一条）；
  3. 带 --dedupe（apply=True）时只留更完整的一条，且返回的去重对是「旧的 → 新的」。
"""
from __future__ import annotations

import copy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from maintain_deals import dedupe  # noqa: E402


def make_deal(**kw):
    base = {
        "id": "demo",
        "title": "[美区]Demo 开户送 $100",
        "category": "bank",
        "value": "$100",
        "regions": "美区",
        "url": "https://example.com/demo",
        "content": "",
        "conditions": "",
        "source": "",
    }
    base.update(kw)
    return base


def fixtures():
    full = make_deal(
        id="demo-full",
        content="完整正文",
        conditions="门槛",
        source="官网",
        risk="风险",
        steps=["1", "2"],
        verified="2026-12-01",
    )
    dup_same_url = make_deal(id="demo-dup")  # 更不完整，同标题同区同链接
    other_region = make_deal(
        id="demo-uk", title="[英区]Demo 开户送 £80", regions="英区",
        url="https://example.com/demo-uk", value="£80",
    )
    return [dup_same_url, full, other_region]


def test_report_mode_keeps_everything() -> None:
    deals = fixtures()
    before = copy.deepcopy(deals)

    kept, dropped, pairs = dedupe(deals, apply=False)
    assert len(kept) == len(deals), f"报告模式删了条目：{len(deals)} → {len(kept)}"
    assert {d["id"] for d in kept} == {d["id"] for d in deals}, "报告模式丢了 id"
    assert len(dropped) == 1, f"应报告 1 条重复，实际 {dropped}"
    assert pairs == [("demo-dup", "demo-full")] or pairs == [("demo-full", "demo-dup")], pairs
    assert deals == before, "报告模式不该改动入参"

    # 连续跑两遍（上一轮结果当输入）仍然零删除
    kept2, dropped2, _ = dedupe(kept, apply=False)
    assert len(kept2) == len(deals), f"第二遍报告模式删了条目：{len(kept)} → {len(kept2)}"
    assert len(dropped2) == 1, dropped2


def test_apply_mode_drops_less_complete() -> None:
    kept, dropped, pairs = dedupe(fixtures(), apply=True)
    ids = [d["id"] for d in kept]
    assert "demo-full" in ids, ids
    assert "demo-dup" not in ids, ids
    assert "demo-uk" in ids, "不同区服被误删"
    assert len(kept) == 2, ids
    assert pairs == [("demo-dup", "demo-full")], pairs


def main() -> int:
    test_report_mode_keeps_everything()
    test_apply_mode_drops_less_complete()
    print("ok：报告模式零删除 / 去重模式只删更不完整的一条 / 不同区服不合并")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
