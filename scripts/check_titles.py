#!/usr/bin/env python3
"""标题 SERP 宽度复测：按 Google 桌面结果标题（Arial 22px + 全角 22px）量每条详情页 <title>，
看 600px 截断点之后丢了什么。

    python3 scripts/check_titles.py             # 全站体检，打印汇总 + 需要关注的条目
    python3 scripts/check_titles.py --all       # 列出全部超过 600px 的标题
    python3 scripts/check_titles.py --worst 20  # 只看最宽的 20 条
    python3 scripts/check_titles.py --strict    # 金额被切 / 整块丢掉时退出码 1（可进 CI）

口径（2026-12-06 实测，见 downloads/bricksub-title-truncation-review.md）：
Google 桌面结果标题是 Arial 22px，中文回退全角 22px；被截样本正文分别停在 550px / 574px，
未被截的最长到 614px，故取 600px 作截断点。站内 _TITLE_MAX 按「全角宽 34」收口，约 748px，
比 SERP 宽，所以站名后缀常年在 600px 之外——只要金额与关键条件落在 600px 内就算安全。

分档（与上面那份清单同一套口径）：
  · amount_cut   —— 600px 截断点落在金额中间（屏幕上留下「HK$10」「£2,0」这种错价）
  · amount_lost  —— 截断点之后有金额，可见部分一个金额都没有（构建期就丢了，见附录 B）
  · other_lost   —— 丢了金额以外的词（权益 / 条件 / 尾缀）
  · suffix_only  —— 只丢站名后缀，信息没少（安全）

另外还会列出「数据标题里有数字、成品 <title> 里一个数字都没有」的条目——
这是构建阶段 titled() 把金额整块剪掉的那一类。
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

from PIL import ImageFont  # noqa: E402

CUT = 600.0
SIZE = 22
import os as _os

FONT_LAT = _os.environ.get("CHECK_TITLES_FONT_LAT") or "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"  # Arial 等宽替身
# 全角宽度用的中文字体：优先 Noto CJK，其次系统里任意可用的 CJK 回退（2026-12-20：原来只写死一条路径，
# 换台机器就量不了宽度；现在按候选列表取第一个存在的，也可用环境变量覆盖）
FONT_CJK = _os.environ.get("CHECK_TITLES_FONT_CJK") or next(
    (p for p in (
        "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
        "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf",
    ) if _os.path.exists(p)),
    "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf",
)
SUFFIX = {"zh": " · CLMOW", "en": " | CLMOW"}

_CUR = "$€£¥₩₹฿₫₱₪₺₽"
_CUR_CODES = (
    "USD|JPY|KRW|EUR|GBP|HKD|AUD|CAD|SGD|NZD|CHF|CNY|TWD|THB|MYR|INR|AED|SAR|PHP|VND|NTD"
)
AMOUNT = re.compile(
    r"(?:(?:" + _CUR_CODES + r")\s?|[" + _CUR + r"]\s?)\d[\d.,]*"
    r"|\b(?:" + _CUR_CODES + r")\s?\d[\d.,]*"
    r"|\d[\d.,]*\s?(?:万|億|亿|千|百)?\s?(?:日元|円|元|美元|韩元|韓元|积分|積分|点|點|points?|credits?|%|％)"
    r"|\d[\d.,]*\s?(?:万|億|亿)"
)
PERCENT = re.compile(r"\d[\d.,]*\s?(?:%|％|折)")
BENEFIT = re.compile(r"免费|免費|無料|全返|返现|返还|回赠|送|省|礼券|free|save|cashback", re.I)
COND = re.compile(r"至\d|截止|止[）)]$|前登记|前开户|\bby\b|until|ends", re.I)


def load_fonts():
    try:
        return ImageFont.truetype(FONT_LAT, SIZE), ImageFont.truetype(FONT_CJK, SIZE)
    except OSError as exc:  # pragma: no cover - 环境缺字体时给出一条能懂的提示
        raise SystemExit(
            f"缺字体，量不了宽度：{exc}\n"
            "需要 LiberationSans-Regular.ttf（Arial 替身）与 NotoSansCJKkr-Regular.otf，"
            "路径见本脚本顶部 FONT_LAT / FONT_CJK。"
        )


class Measurer:
    def __init__(self):
        self.lat, self.cjk = load_fonts()

    def char_px(self, ch: str) -> float:
        return (self.cjk if unicodedata.east_asian_width(ch) in "WF" else self.lat).getlength(ch)

    def text_px(self, s: str) -> float:
        return round(sum(self.char_px(c) for c in s), 1)

    def cut_index(self, s: str, limit: float = CUT) -> int:
        acc = 0.0
        for i, c in enumerate(s):
            w = self.char_px(c)
            if acc + w > limit:
                return i
            acc += w
        return len(s)


def read_title(path: Path) -> str | None:
    m = re.search(r"<title>(.*?)</title>", path.read_text(encoding="utf-8"), re.S)
    return html.unescape(m.group(1)) if m else None


def amount_spans(title: str) -> list[tuple[int, int]]:
    """标题里所有「金额 / 百分比」的字符区间（切片判定用）。"""
    spans = [(m.start(), m.end()) for m in AMOUNT.finditer(title)]
    spans += [(m.start(), m.end()) for m in PERCENT.finditer(title)]
    spans.sort()
    merged: list[tuple[int, int]] = []
    for s, e in spans:
        if merged and s < merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], e))
        else:
            merged.append((s, e))
    return merged


def classify(meas: Measurer, title: str, lang: str) -> dict:
    cut = meas.cut_index(title)
    visible, lost = title[:cut], title[cut:]
    suffix = SUFFIX[lang]
    row = {
        "title": title,
        "px": meas.text_px(title),
        "visible": visible,
        "lost": lost,
        "tag": "ok",
    }
    if not lost:
        return row
    if lost in suffix or suffix.endswith(lost):
        row["tag"] = "suffix_only"
        return row
    spans = amount_spans(title)
    for s, e in spans:
        num = re.search(r"\d[\d.,]*", title[s:e])
        if not num:
            continue
        num_start, num_end = s + num.start(), s + num.end()
        # 数字只切了一半，或者只剩一个币种符号（「约$」）——都是屏幕上的错价
        if num_start < cut < num_end or (cut == num_start and s < cut):
            row["tag"] = "amount_cut"
            return row
    if not any(e <= cut for s, e in spans) and any(s >= cut for s, e in spans):
        row["tag"] = "amount_lost"
        return row
    row["tag"] = "other_lost"
    return row


CASH_VALUE = re.compile(
    r"(?:(?:" + _CUR_CODES + r")\s?|[" + _CUR + r"])\s?\d"
)


def no_digit_cases() -> list[str]:
    """价值字段是现金、原文标题带金额，但成品 <title> 里一个阿拉伯数字都没有。

    这一类不是 Google 截的，是构建阶段 titled() 在「：」前收口时把金额整块剪掉了
    （2026-12-06 清单的附录 B 就是这一类）；补法是在数据标题里把金额提到冒号前。
    """
    out = []
    deals = {d["id"]: d for d in json.loads((ROOT / "data" / "deals.json").read_text(encoding="utf-8"))}
    en = json.loads((ROOT / "data" / "deals_en.json").read_text(encoding="utf-8"))
    for lang, base in (("zh", ROOT / "d"), ("en", ROOT / "en" / "d")):
        for page in sorted(base.glob("*/index.html")):
            did = page.parent.name
            src = deals.get(did) or {}
            trans = en.get(did) or {}
            raw = (trans.get("title") or src.get("title") or "") if lang == "en" else (src.get("title") or "")
            value = (trans.get("value") or src.get("value") or "") if lang == "en" else (src.get("value") or "")
            if not CASH_VALUE.search(value):
                continue
            if not AMOUNT.search(raw) and not PERCENT.search(raw):
                continue
            built = read_title(page) or ""
            if not re.search(r"\d", built):
                out.append(f"{lang}:{did}")
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="按 Google 桌面 SERP（Arial 22px，600px）复测详情页 <title>")
    ap.add_argument("--all", action="store_true", help="列出全部超过 600px 的标题")
    ap.add_argument("--worst", type=int, default=0, help="只看最宽的 N 条")
    ap.add_argument("--strict", action="store_true", help="有金额被切 / 整块丢掉时退出码 1")
    ap.add_argument(
        "--strict-digits",
        action="store_true",
        help="连「成品 <title> 里没有数字」那一类也计入退出码（附录 B 的存量还没清完时会是 1）",
    )
    args = ap.parse_args()

    meas = Measurer()
    rows = []
    counts = {}
    for lang, base in (("zh", ROOT / "d"), ("en", ROOT / "en" / "d")):
        pages = sorted(base.glob("*/index.html"))
        stat = {"pages": len(pages), "over": 0, "amount_cut": 0, "amount_lost": 0, "other_lost": 0, "suffix_only": 0, "ok": 0}
        for page in pages:
            title = read_title(page)
            if not title:
                continue
            row = classify(meas, title, lang)
            row["page"] = str(page.relative_to(ROOT))
            row["lang"] = lang
            rows.append(row)
            if row["px"] > CUT:
                stat["over"] += 1
            stat[row["tag"]] = stat.get(row["tag"], 0) + 1
        counts[lang] = stat

    print("口径：Arial 22px + 全角 22px，截断点 600px（Google 桌面结果标题）")
    print(f"{'语言':<4}{'详情页':>7}{'超 600px':>10}{'金额被切':>10}{'金额整块丢':>12}{'其他词丢':>10}{'只丢后缀':>10}{'安全':>8}")
    for lang, s in counts.items():
        print(
            f"{lang:<4}{s['pages']:>7}{s['over']:>10}{s['amount_cut']:>10}"
            f"{s['amount_lost']:>12}{s['other_lost']:>10}{s['suffix_only']:>10}{s['ok']:>8}"
        )

    alarm = [r for r in rows if r["tag"] in ("amount_cut", "amount_lost")]
    other = [r for r in rows if r["tag"] == "other_lost"]
    if alarm:
        print(f"\n金额被切 / 整块丢掉 {len(alarm)} 条（必须修）：")
        for r in sorted(alarm, key=lambda x: -x["px"]):
            print(f"  [{r['tag']}] {r['page']}\n     可见：{r['visible']}\n     丢掉：{r['lost']}")
    if args.all or args.worst:
        pool = [r for r in rows if r["px"] > CUT]
        pool.sort(key=lambda x: -x["px"])
        if args.worst:
            pool = pool[: args.worst]
        print(f"\n超过 600px 的标题（{len(pool)} 条）：")
        for r in pool:
            print(f"  {r['px']:>6.1f}px [{r['tag']}] {r['title']}")
    elif other:
        print(f"\n丢了金额以外词句 {len(other)} 条（多为续费同价 / 免绑卡这类尾缀，可不动）：")
        for r in sorted(other, key=lambda x: -x["px"])[:10]:
            print(f"  {r['px']:>6.1f}px {r['page']}\n     丢掉：{r['lost']}")

    bad_digits = no_digit_cases()
    print(f"\n价值是现金、原文标题带金额，但成品 <title> 里没有数字：{len(bad_digits)} 条")
    print("（这一类的金额在构建阶段就被剪掉了，补法是把金额提到冒号前；见清单附录 B）")
    for x in bad_digits[:20]:
        print("  ", x)

    if args.strict and alarm:
        raise SystemExit(1)
    if args.strict_digits and bad_digits:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
