"""把条目清单写进 .pages.yml，让手机写文章时「关联条目」能直接点选（2026-12-05）。

只列在效 / 即将结束的条目，最新收录在前；标签是「标题 · id」，方便在下拉框里搜。
.pages.yml 里 `# >>> deal-options` 与 `# <<< deal-options` 之间整段重写，其余不动。
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CFG = ROOT / ".pages.yml"
DATA = ROOT / "data" / "deals.json"
GUIDES = ROOT / "content" / "guides"
START, END = "# >>> deal-options", "# <<< deal-options"


def _q(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


_FRONT_RE = re.compile(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", re.S)
_ID_TOKEN = r"['\"]?([a-z0-9][a-z0-9-]*)['\"]?"


def linked_deal_ids(text: str) -> set[str]:
    """一篇文章 front matter 里关联的条目 id：单数 `deal: <id>`，以及复数 `deals:`
    的 YAML 列表项（`  - <id>`）或行内列表（`deals: [a, b]`）（2026-12-06 第三轮复检 1.7）。"""
    m = _FRONT_RE.match(text)
    front = m.group(1) if m else text
    ids: set[str] = set()
    for hit in re.finditer(r"^deal:[ \t]*" + _ID_TOKEN, front, re.M):
        ids.add(hit.group(1))
    for hit in re.finditer(r"^deals:[ \t]*(.*)\n?((?:[ \t]+-.*(?:\n|$)|[ \t]*#.*(?:\n|$))*)", front, re.M):
        inline, items = hit.group(1).strip(), hit.group(2)
        if inline.startswith("["):
            ids.update(re.findall(r"[a-z0-9][a-z0-9-]*", inline.strip("[]")))
        ids.update(re.findall(r"^[ \t]+-[ \t]*" + _ID_TOKEN, items, re.M))
    return ids


def main() -> int:
    text = CFG.read_text(encoding="utf-8")
    if START not in text or END not in text:
        print("! .pages.yml 缺少 deal-options 标记，跳过")
        return 0
    deals = json.loads(DATA.read_text(encoding="utf-8"))
    live = [d for d in deals if d.get("status", "active") != "expired" and d.get("id")]
    live.sort(key=lambda d: str(d.get("added_at") or d.get("added") or ""), reverse=True)
    # 已结束的条目若有文章关联着，也留在下拉里并标「已归档」：
    # 否则 CMS 保存那篇文章时校验不过，只能删掉关联（2026-12-06 审计 M3）。
    linked = set()
    for md in GUIDES.glob("*.md") if GUIDES.exists() else []:
        linked |= linked_deal_ids(md.read_text(encoding="utf-8"))
    archived = [d for d in deals if d.get("status") == "expired" and d.get("id") in linked]
    i = text.index(START)
    indent = text[text.rfind("\n", 0, i) + 1:i]
    lines = [
        START + "（scripts/pages_cms_options.py 每次重建自动生成，别手改这一段）",
        "- name: deal",
        "  label: 关联条目（可选，选了文章和条目详情页互相链接）",
        "  type: select",
        "  options:",
        "    placeholder: 搜索或选择条目",
        "    values:",
    ]
    for d in live + archived:
        title = " ".join(str(d.get("title") or d["id"]).split())
        if len(title) > 48:
            title = title[:47] + "…"
        if d.get("status") == "expired":
            title = "[已归档] " + title
        lines.append(f"      - {{ value: {_q(d['id'])}, label: {_q(title + ' · ' + d['id'])} }}")
    lines.append(END)
    block = "\n".join(indent + l if n else l for n, l in enumerate(lines))
    j = text.index(END) + len(END)
    new = text[:i] + block + text[j:]
    if "--check" in sys.argv[1:]:  # 只比较不写入：有差异退出码 1（2026-12-06 审计 L5）
        print(".pages.yml 关联条目选项" + ("需要更新" if new != text else "已是最新"))
        return 1 if new != text else 0
    if new != text:
        CFG.write_text(new, encoding="utf-8")
    print(f".pages.yml：关联条目选项 {len(live)} 条")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
