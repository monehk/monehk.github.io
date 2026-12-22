"""手机写作入口：content/guides/*.md → 文章式常青指南（2026-12-05 Jun：只有手机，要能自己写文章）。

Jun 在 Pages CMS（pagescms.org，配置见仓库根 .pages.yml）里写 Markdown，保存即提交到
content/guides/<slug>.md，daily-rebuild 工作流随即重建。这里把每篇翻译成 i18n.py 里
文章式指南（layout prose）同一份数据结构，交给 render_prose_guide_page 渲染：
版式、样式、结构化数据与手写指南完全一致，不另起模板。

文件格式：
    ---
    title: 标题（必填）
    description: 摘要，现有文章中文约 65–85 字、英文 1–2 句（搜索结果与卡片摘要都由它来）
    category: ai | cloud | esim | bank | software | crypto
    date: 2026-12-05（必填；缺了或格式不对构建失败，草稿除外。可带时间 2026-12-05T20:42，
          同一天发多篇时合集页按它排先后，见 _published_at）
    verified: 2026-12-05（可选，「最后核验」；不填等于发布日）
    deal: 关联条目 id（可选；填了就在指南底部挂详情页，详情页也会链回本文）
    draft: false
    title_en / description_en / body_en: 英文版（可选；不写就只出中文页，不生成 /en/ 页）
    read_note / modified（及 *_en）：可选，见 .pages.yml 说明
    （卡片小标签 / 专题标签 = 分类名；面包屑 = 标题冒号或问号前那段，过长按分句截；卡片摘要由描述截出）
    ---
    正文 Markdown。第一段是导语；「## 小标题」分节；「- 」要点；「1. 」步骤；
    「> 」提醒框；单独一行的 ![说明](图片) 插图；整段都是链接的列表变成「来源与参考」。
    行内的 [文字](链接) 只保留文字（站内样式不渲染行内链接）。

只依赖标准库（PyYAML 有就用，没有就用下面的简易解析），i18n / common / build_site 都能直接导入。
"""
from __future__ import annotations

import json
import os
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "content" / "guides"
CATS = ("ai", "cloud", "esim", "bank", "software", "crypto")
CAT_ZH = {"ai": "AI 工具", "cloud": "云服务", "esim": "eSIM", "bank": "海外卡与汇款",
          "software": "软件", "crypto": "加密货币"}
CAT_EN = {"ai": "AI tools", "cloud": "Cloud", "esim": "eSIM", "bank": "Banking",
          "software": "Software", "crypto": "Crypto"}
# 指南 front matter 允许的键：就是 .pages.yml「文章」集合的字段（33 个），改了表单要同步改这里。
GUIDE_KEYS = frozenset({
    "title", "url", "description", "lang", "category", "date", "verified", "end",
    "ended_note", "cover", "deal", "deals", "related_guides", "show_in_categories",
    "all_deals_in", "modified", "read_note", "draft", "body", "batch_limit",
    "grid_columns", "qr_dark", "qr_accent", "qr_bg", "default_text", "title_en",
    "description_en", "read_note_en", "ended_note_en", "cover_en", "body_en",
    # 2026-12-16 SEO 快答段：英文指南署名行下 2–3 句结论（纯文字，只出英文页）。
    # 存在 front matter 里而不是正文首段：正文首段是导语，结构与中文逐块对齐（见 _same_shape），
    # 往 body_en 里加节会让中英块数对不上、整篇退回只出中文页。
    "answer_en",
    # 2026-12-16 SEO 同族内链：只在英文页挂的反向链（中文页一字不出，见 build_site 站内相关渲染）。
    "related_guides_en",
    # 2026-12-16 SEO FAQ：只在英文页追加的问答（取 Google People also ask 原句），
    # 中文页的常见问题条数必须与英文逐块对齐，所以不能往 body_en 里加行。
    "faq_en",
})
# 必须是「纯字符串列表」的字段（形状校验，见 list_type_problems）
GUIDE_STRING_LISTS = ("deals", "related_guides", "show_in_categories", "all_deals_in")
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,79}$")
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
IMG_RE = re.compile(r"^!\[([^\]]*)\]\(<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\)$")  # Pages CMS 可能带 "标题"
# 工具块标记：「tool: esim-qr」单独一行（2026-12-08）。正文里不写 HTML / JS，
# 结构、样式、脚本都在 build_site.esim_qr_html；参数由 frontmatter 的 tool_* 字段注入。
TOOL_LINE_RE = re.compile(r"^tool\s*[:：]\s*([a-z0-9-]+)$", re.I)
TOOL_CFG_DEFAULT = {
    "batch_limit": 30,
    "grid_columns": 3,
    "qr_dark": "#9A4A10",
    "qr_accent": "#F38020",
    "qr_bg": "#FFF1E6",
    "default_text": "",
}
TOOL_CFG_LIMITS = {"batch_limit": (1, 30), "grid_columns": (1, 6)}


# ------------------------------------------------------------------ front matter
class FrontMatterError(Exception):
    """front matter 写坏了：调用方要报出文件与行号，并让这次构建失败（2026-12-10 P1-2）。

    2026-12-10 之前这里是「yaml.safe_load 失败 → 退回逐行解析」：英文值里一个没成对的单引号
    （page's）或一句带「: 」却没加引号的长句，就足以让整段 YAML 解析失败、退回逐行读；
    列表被拍成字符串（platform_requirement: - windows → "windows"）→ 枚举校验不过 →
    条目被静默丢掉字段，构建照样 EXIT 0，详情页少一行「可用平台」徽标没人知道
    （ttpk-stove-free / meta-muse-referral-1b-tokens 两条在架条目就是这样躺了几天）。
    现在：解析失败一律抛出去，由调用方打 ::error 注解并停掉这次构建；
    只有「环境里根本没装 PyYAML」才退回逐行解析（构建机装了，见 daily-rebuild.yml）。
    """

    def __init__(self, where: str, message: str, line: int | None = None,
                 column: int | None = None) -> None:
        self.where = where
        self.message = message
        self.line = line
        self.column = column
        super().__init__(f"{where}：{message}")


def report_front_error(exc: "FrontMatterError") -> None:
    """把 FrontMatterError 打成 Actions 注解：文件 + 行，一眼能找到改哪。"""
    loc = f" line={exc.line}" if exc.line else ""
    col = f"（第 {exc.line} 行第 {exc.column} 列）" if exc.line and exc.column else (
        f"（第 {exc.line} 行）" if exc.line else "")
    print(f"::error file={exc.where}{loc}::{exc.message}{col}", file=sys.stderr)


def _yaml_problem(exc: Exception) -> tuple[str, int | None, int | None]:
    """PyYAML 的报错 → (一句话原因, 文件行号, 列号)；行号按 front matter 在文件里的实际行号。"""
    problem = getattr(exc, "problem", None) or str(exc).strip().splitlines()[0]
    mark = getattr(exc, "problem_mark", None)
    line = column = None
    if mark is not None:
        line = int(getattr(mark, "line", 0)) + 1
        column = int(getattr(mark, "column", 0)) + 1
    return str(problem), line, column


def _parse_front_lines(head: str) -> dict:
    """没装 PyYAML 时的兜底：按行读「键: 值」（只用于纯标准库环境，不校验）。"""
    meta: dict = {}
    key = None
    for line in head.splitlines():
        if not line.strip():
            continue
        m = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
        if m:
            key, val = m.group(1), m.group(2).strip()
            if val in ("|", ">", "|-", ">-"):
                meta[key] = ""
                continue
            meta[key] = val.strip("'\"")
        elif key:
            meta[key] = (str(meta.get(key) or "") + "\n" + line.strip()).strip()
    return meta


def _parse_front(text: str, where: str = "front matter") -> tuple[dict, str]:
    if not text.startswith("---"):
        return {}, text
    parts = text.split("\n---", 1)
    if len(parts) < 2:
        return {}, text
    head = parts[0][3:]
    body = parts[1].split("\n", 1)[1] if "\n" in parts[1] else ""
    try:
        import yaml  # type: ignore
    except ImportError:  # 只在没装 PyYAML 的环境里
        return _parse_front_lines(head), body
    try:
        meta = yaml.safe_load(head) or {}
    except Exception as exc:  # yaml.YAMLError
        problem, line, column = _yaml_problem(exc)
        raise FrontMatterError(
            where,
            f"front matter 不是合法 YAML（{problem}）；英文值里的单引号要写成两个（'' 而不是 '），"
            "含「: 」「#」或起头是引号 / 括号的值整段加引号",
            line, column,
        ) from exc
    if not isinstance(meta, dict):
        raise FrontMatterError(where, f"front matter 顶层应是「字段: 值」映射，实际读到 {type(meta).__name__}")
    return {str(k): v for k, v in meta.items()}, body


# 键白名单（2026-12-10 P1-3）：以前两个 loader 只读自己认识的键、不比对允许集合，
# geo_restricton 这种拼错字段静默缺席、构建全绿。现在每个 md 的 front matter 键都要在
# 允许集合里；与某个允许键只差大小写 / 连字符 / 一个字母的，按「拼错」直接停构建，
# 其余没见过的键只提醒（.pages.yml 加了字段、代码还没跟上时不至于把站停掉）。
_KEY_LINE_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*)\s*:", re.M)


def front_key_lines(text: str) -> dict[str, int]:
    """front matter 里每个键所在的文件行号（报错时指出哪一行）。"""
    if not text.startswith("---"):
        return {}
    head = text.split("\n---", 1)[0][3:]
    out: dict[str, int] = {}
    for i, line in enumerate(head.splitlines(), start=1):
        m = _KEY_LINE_RE.match(line)
        if m:
            out.setdefault(m.group(1), i)
    return out


def _norm_key(key: str) -> str:
    return re.sub(r"[-_\s]", "", key).lower()


def _near_key(key: str, allowed: frozenset[str]) -> str:
    """允许集合里与 key 最像的那个键（只差大小写 / - 与 _ / 一两个字母）；没有返回空串。"""
    import difflib

    nk = _norm_key(key)
    if not nk:
        return ""
    for cand in allowed:
        if _norm_key(cand) == nk:
            return cand
    hits = difflib.get_close_matches(nk, [_norm_key(c) for c in allowed], n=1, cutoff=0.85)
    if hits:
        for cand in allowed:
            if _norm_key(cand) == hits[0]:
                return cand
    return ""


def front_key_problems(meta: dict, text: str, allowed: frozenset[str]) -> tuple[list[str], list[str]]:
    """front matter 里疑似拼错 / 没见过的键，返回 (致命, 提醒)，每条都带行号。"""
    lines = front_key_lines(text)
    fatal: list[str] = []
    warn: list[str] = []
    for key in meta:
        if key in allowed:
            continue
        loc = f"（第 {lines[key]} 行）" if key in lines else ""
        # 已有字段的 _en / _zh 变体先只提醒（2026-12-10 Hark 评审 FIX 3）：kyc_note_en、
        # comm_source_en、modified_en 这类会被近似规则当成「kyc_note 拼错」而停站，
        # 而它们本来就是「表单加了英文变体、代码还没读」的正常情形。
        if key.endswith(("_en", "_zh")) and key[:-3] in allowed:
            warn.append(f"未知字段 {key}{loc} 是 {key[:-3]} 的语言变体，代码还不读它（没写进数据），本次忽略")
            continue
        near = _near_key(key, allowed)
        if near:
            fatal.append(f"字段名 {key}{loc} 疑似拼错，应为 {near}（这个键现在会被整个忽略）")
        else:
            warn.append(f"未知字段 {key}{loc} 本次忽略")
    return fatal, warn


def key_item_lines(text: str, key: str) -> list[int]:
    """某个列表字段每一项在文件里的行号（按出现顺序，只数顶层的「- 」行）。"""
    if not text.startswith("---"):
        return []
    head = text.split("\n---", 1)[0][3:]
    lines = head.splitlines()
    start = None
    for i, line in enumerate(lines):
        if re.match(rf"^{re.escape(key)}\s*:", line):
            start = i
            break
    if start is None:
        return []
    out: list[int] = []
    for j in range(start + 1, len(lines)):
        line = lines[j]
        if re.match(r"^\s*-\s", line):
            out.append(j + 1)
        elif not line.strip() or line.startswith((" ", "\t")):
            continue
        else:
            break
    return out


def list_type_problems(meta: dict, text: str, keys: tuple[str, ...]) -> list[str]:
    """「字符串列表」字段的每一项必须是字符串，否则报出行号（2026-12-10，Muse 仓库审查）。

    这是「合法 YAML、类型写错」那一类，键白名单闸看不到：
        steps_en:
        - Install the eSIM as prompted (clause 6.2: first data use)
    句子里的「: 」让 YAML 把这一项读成单键 mapping，_steps() 的 str() 直接把
    "{'Install ... (clause 6.2': 'first data use)'}" 印到线上「How to join」里（今天 6 条在架
    条目就是这样，包括刚上线的 langsmith）。这一步在构建时把 mapping / 数字 / null 项
    一律当错误挡下来，让作者把整项加引号。
    """
    problems: list[str] = []
    for key in keys:
        value = meta.get(key)
        if not isinstance(value, list):
            continue
        line_nos = key_item_lines(text, key)
        for i, item in enumerate(value):
            if isinstance(item, str):
                continue
            loc = f"第 {line_nos[i]} 行" if i < len(line_nos) else "列表项"
            if isinstance(item, dict):
                shown = "; ".join(f"{k}: {v}" for k, v in item.items())[:70]
                problems.append(
                    f"{key} 的{loc}被 YAML 读成了键值对（{shown}）——句子里有「: 」没加引号；"
                    "把整项用单引号包起来（项内的单引号写成两个）"
                )
            else:
                problems.append(
                    f"{key} 的{loc}不是文本（{type(item).__name__}: {str(item)[:40]}），应为字符串"
                )
    return problems


def _s(v) -> str:
    if v is None:
        return ""
    if isinstance(v, date):
        return v.isoformat()
    return str(v).strip()


_ESC_RE = re.compile(r"\\([!-/:-@\[-`{-~])")  # CommonMark 反斜杠转义（ASCII 标点）


_BOLD_RE = re.compile(r"\*\*(.+?)\*\*")


def _plain_bold(text: str) -> str:
    """_plain 的变体：保留段内 **粗体**，以及 Markdown 链接 [文字](地址)（2026-12-11）。

    段落里的粗体只是引导词，不是小节标题；标题层级走 ## / ###（见 _blocks 的 h3 块）。
    链接留着是给「限时免费游戏日历」那种「一两行文字 + 一个详情内链」的写法：
    渲染层（build_site._gd_strong）再把 [文字](/d/<id>/) 变成 <a>，其它块里的链接仍按原样只留文字。
    """
    keep: list[str] = []
    links: list[tuple[str, str]] = []

    def _hold(m: re.Match) -> str:
        keep.append(m.group(1))
        return f"\x01{len(keep) - 1}\x01"

    def _hold_link(m: re.Match) -> str:
        links.append((m.group(1), m.group(2)))
        return f"\x02{len(links) - 1}\x02"

    protected = LINK_RE.sub(_hold_link, text)
    protected = _BOLD_RE.sub(_hold, protected)
    flat = _plain(protected)
    flat = re.sub(r"\x01(\d+)\x01", lambda m: f"**{_plain(keep[int(m.group(1))])}**", flat)
    return re.sub(
        r"\x02(\d+)\x02",
        # 链接文字里的粗体要留住（2026-12-11：游戏名在链接里也要粗体），其余按 _plain 收拾
        lambda m: (f"[{_plain_bold(links[int(m.group(1))][0])}]"
                   f"({links[int(m.group(1))][1]})"),
        flat,
    )


_CHAT_ROLE_RE = re.compile(r"^([^：:\s]{1,12})[：:]\s*(.+)$")


def _chat_turns(buf: list[str], pair) -> tuple[str, list[dict]]:
    """[!CHAT] 引用块 → (标题, 轮次)。每轮「角色：原文」一行，往下几行是译文，空行分轮。

    2026-12-08 站长：客服对话不要糊成一段。md 写法（Pages CMS 里就是普通引用块 + 一行标记）：

        > [!CHAT] Chat with Wise Support · 2026-12-03
        > 我：I would like to change my Wisetag.
        > （我想改一下我的 Wisetag。）
        >
        > 客服：You can't customize your Wisetag, ...
        > （Wisetag 不能自定义……）
    """
    lines = list(buf)
    cap = ""
    first = next((x for x in lines if x), "")
    if first and not _CHAT_ROLE_RE.match(_plain(first).replace("*", "")):
        cap = _plain(first)
        lines = lines[lines.index(first) + 1:]
    turns: list[dict] = []
    cur: list[str] = []

    def flush() -> None:
        nonlocal cur
        if not cur:
            return
        m = _CHAT_ROLE_RE.match(_plain(cur[0]))
        if not m:
            cur = []
            return
        who, text = m.group(1).strip(), m.group(2).strip()
        tr = " ".join(x for x in cur[1:] if x)
        turns.append({"who": pair(who), "text": pair(text), "tr": pair(tr)})
        cur = []

    for ln in lines:
        if not ln:
            flush()
            continue
        cur.append(ln)
    flush()
    return cap, turns


def _plain(text: str) -> str:
    """行内 Markdown 收成纯文字：链接留文字、去粗斜体与代码标记。

    支持反斜杠转义（\\* \\[ \\` \\. 等，2026-12-07）：Pages CMS 的富文本编辑器保存时会这样转义，
    并入的手写指南也靠它把 *#06#、3.8 这类字面字符原样留住。"""
    keep: list[str] = []

    def _hold(m: re.Match) -> str:
        keep.append(m.group(1))
        return f"\x00{len(keep) - 1}\x00"

    text = _ESC_RE.sub(_hold, text)
    text = LINK_RE.sub(r"\1", text)
    text = re.sub(r"\*\*(.+?)\*\*|__(.+?)__", lambda m: m.group(1) or m.group(2), text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\1", text)
    text = text.replace("`", "")
    text = re.sub(r"\x00(\d+)\x00", lambda m: keep[int(m.group(1))], text)
    return re.sub(r"\s+", " ", text).strip()


# ------------------------------------------------------------------ body → blocks
UPLOADS = "/assets/guides/uploads/"


def _upload_path(src: str, base: str = UPLOADS):
    """插图地址 → base 目录里的真实文件；带 ../ 越出该目录的一律不碰（2026-12-08 审计）。"""
    if not src.startswith(base):
        return None
    root = (ROOT / base.strip("/")).resolve()
    path = (ROOT / src.lstrip("/")).resolve()
    try:
        path.relative_to(root)
    except ValueError:
        print(f"  ! 插图路径越出上传目录，已忽略：{src}", file=sys.stderr)
        return None
    return path
IMG_MAX_W = 1600  # 正文栏最宽 ~720px，2 倍屏够用
IMG_MAX_BYTES = 300_000


def _shrink(src: str) -> str:
    """手机上传的原图（常见 3–5 MB）→ 同目录 <名>.webp（最宽 1600、去掉 EXIF），页面引用压缩版。

    只处理 Pages CMS 上传目录里的 jpg / png；原图不动（2026-12-06 开正文插图）。"""
    if not src.startswith(UPLOADS) or not re.search(r"\.(jpe?g|png)$", src, re.I):
        return src
    path = _upload_path(src)
    if path is None:
        return src
    out = path.with_suffix(".webp")
    if out.exists():
        return src.rsplit(".", 1)[0] + ".webp"
    try:
        if path.stat().st_size <= IMG_MAX_BYTES:
            return src
        from PIL import Image, ImageOps  # type: ignore

        with Image.open(path) as im:
            im = ImageOps.exif_transpose(im)
            if im.width > IMG_MAX_W:
                im = im.resize((IMG_MAX_W, round(im.height * IMG_MAX_W / im.width)), Image.LANCZOS)
            if im.mode not in ("RGB", "RGBA"):
                im = im.convert("RGBA" if "A" in im.getbands() else "RGB")
            im.save(out, "WEBP", quality=80, method=6)
        return src.rsplit(".", 1)[0] + ".webp"
    except Exception as exc:  # 图坏了也不停站，照原样引用
        print(f"  ! 插图压缩失败 {src}：{exc}", file=sys.stderr)
        return src


def _img_size(src: str) -> tuple[int, int]:
    path = _upload_path(src, "/")  # 站内任意图片可取尺寸，但不许越出站点根目录
    if path is None:
        return 1200, 800
    try:
        from PIL import Image  # type: ignore

        with Image.open(path) as im:
            return im.size
    except Exception:
        return 1200, 800


def _blocks(lines: list[str], pair, deal_ids: set[str], en: bool = False,
            game_rows: bool = False) -> list[dict]:
    """一节的正文行 → 内容块列表。pair(text) 生成 (中文, 英文) 对。

    en=True 解析英文正文：提示框标题按半角「: 」拆、缺省标题与插图说明用英文，
    免得英文页漏出「提示 / 注意 / 插图」被 check_en_pages 拦下、整站停更（2026-12-06）。

    game_rows=True 只给「限时免费游戏日历」（正文有 tool: game-toc）用：圆点清单的条目里写的
    站内链接要留到渲染层（- Epic · [游戏名](/d/<id>/)（说明）），别的指南的清单仍只留文字。"""
    out: list[dict] = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i].rstrip()
        s = line.strip()
        if not s:
            i += 1
            continue
        m = IMG_RE.match(s)
        if m:
            alt, src = m.group(1).strip(), _shrink(m.group(2))
            w, h = _img_size(src)
            out.append({"t": "img", "src": src, "w": w, "h": h,
                        "alt": pair(alt or ("Illustration" if en else "插图")), "caption": pair(alt)})
            i += 1
            continue
        m3 = re.match(r"^###\s+(.+)$", s)
        if m3:  # 三级小标题：节内的小节（2026-12-08 指南统一结构）
            out.append({"t": "h3", "text": pair(_plain(m3.group(1)))})
            i += 1
            continue
        if re.match(r"^[-*+]\s+", s):
            items = []
            while i < n and re.match(r"^\s*[-*+]\s+", lines[i]):
                items.append(re.sub(r"^\s*[-*+]\s+", "", lines[i]).strip())
                i += 1
            links = [LINK_RE.fullmatch(_strip_tail(it)) for it in items]
            # 免费游戏枢纽页的圆点条目也是「链接 + 说明」开头的行，但那是游戏行（游戏名链商店、
            # 行尾链详情），不是来源卡片：链接文字里有粗体就不走卡片分支（2026-12-11 第四轮）。
            if all(links) and not (game_rows and any("**" in it for it in items)):
                deal_items, refs = [], []
                for lm, raw in zip(links, items):
                    title, href = _ESC_RE.sub(r"\1", lm.group(1).strip()), lm.group(2)
                    desc = raw[lm.end():].lstrip(" ：:—-").strip() if lm.end() < len(raw) else ""
                    desc = _ESC_RE.sub(r"\1", desc)  # 链接标题 / 说明只去转义，其余照原文
                    dm = _deal_href(href, deal_ids)
                    gm = _guide_href(href)
                    if dm:
                        deal_items.append({"kind": "deal", "id": dm, "kicker": pair(""),
                                           "title": pair(title), "desc": pair(desc)})
                    elif gm:
                        # 站内指南互链（/guides/<slug>/ 或 /en/guides/<slug>/）：与条目一样做成站内卡片，
                        # 英文页按语言自动换成 /en/ 地址（2026-12-07 手写指南并入 Markdown）
                        deal_items.append({"kind": "guide", "slug": gm, "kicker": pair(""),
                                           "title": pair(title), "desc": pair(desc)})
                    else:
                        # href 也成对：英文正文里写 /en/ 版本的站内链接时，英文页用英文地址（2026-12-07 双语指南互链）。
                        refs.append({"href": pair(href), "kicker": pair(""), "title": pair(title),
                                     "desc": pair(desc)})
                if deal_items:
                    out.append({"t": "links", "items": deal_items})
                if refs:
                    out.append({"t": "refs", "items": refs})
                continue
            parsed = []
            for it in items:
                bm = re.match(r"^\*\*((?:\\.|[^\\])+?)\*\*\s*[：:]?\s*(.*)$", it)
                if bm:
                    row = {"b": pair(_plain(bm.group(1))), "text": pair(_plain(bm.group(2)))}
                    # 粗体领头本身是条目链接（- **[品牌](/d/<id>/)**：说明）：领头链到详情页（2026-12-07）
                    lm = LINK_RE.fullmatch(bm.group(1).strip())
                    did = _deal_href(lm.group(2), deal_ids) if lm else ""
                    if did:
                        row["id"] = did
                    parsed.append(row)
                else:
                    parsed.append({"b": pair(""),
                                   "text": pair(_plain_bold(it) if game_rows else _plain(it))})
            out.append({"t": "list", "items": parsed})
            continue
        # 工具块（2026-12-08）：「tool: esim-qr」单独一行。正文里只留这一行标记，
        # 结构 / JS / 样式都在构建层（build_site.esim_qr_html），所以这篇指南在 Pages CMS
        # 里仍是一篇普通文章，手机上只改标题、正文与 FAQ，参数走 frontmatter。
        tm = TOOL_LINE_RE.match(s)
        if tm:
            out.append({"t": "tool", "tool": tm.group(1).lower()})
            i += 1
            continue
        if re.match(r"^\d+[.)、]\s*", s):
            steps = []
            while i < n and re.match(r"^\s*\d+[.)、]\s*", lines[i]):
                steps.append({"text": pair(_plain(re.sub(r"^\s*\d+[.)、]\s*", "", lines[i])))})
                i += 1
            out.append({"t": "steps", "items": steps})
            continue
        if s.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip())
                i += 1
            kind = ""
            # GitHub 提示框：> [!WARNING]（富文本编辑器可能存成 \[!WARNING\]）
            km = re.match(r"^\\?\[!(\w+)\\?\]\s*(.*)$", buf[0]) if buf else None
            if km:
                kind = km.group(1).upper()
                trailing = km.group(2).strip()
                buf.pop(0)
                if trailing:  # > [!CHAT] Chat with Wise Support · 2026-12-03 —— 标记后同行的标题
                    buf.insert(0, trailing)
            if kind == "CHAT":
                # 客服对话（2026-12-08）：按轮次分行，不再糊成一段
                cap, turns = _chat_turns(buf, pair)
                if turns:
                    out.append({"t": "chat", "caption": pair(cap), "msgs": turns})
                    continue
            raw = " ".join(b for b in buf if b)
            sep = ": " if en else "："
            text = _plain(raw)
            tm = re.match(r"^\*\*((?:\\.|[^\\])+?)\*\*\s*[：:]\s*(.*)$", raw)
            if tm:  # > **标题**：正文 —— 粗体领头就是提示框标题，不受 20 字限制
                title, rest = _plain(tm.group(1)), _plain(tm.group(2))
            else:
                title, _, rest = text.partition(sep) if sep in text[:20] else ("", "", text)
            # 写了 [!NOTE] / [!TIP] / [!WARNING] 等标记时以标记为准，不再按开头几个字猜（2026-12-07）
            warn = kind in ("WARNING", "CAUTION", "IMPORTANT") or (not kind and any(
                k in text[:12] for k in (("Warning", "Caution", "Risk") if en else ("注意", "警告", "风险"))))
            dflt = ("Warning" if warn else "Note") if en else ("注意" if warn else "提示")
            out.append({"t": "tip", "icon": "warn" if warn else "info",
                        "title": pair(title.strip() or dflt), "text": pair(rest or text)})
            continue
        buf = []
        while i < n and lines[i].strip() and not _starts_block(lines[i].strip()):
            buf.append(lines[i].strip())
            i += 1
        if buf:
            out.append({"t": "p", "text": pair(_plain_bold(" ".join(buf)))})
    return out


def _deal_href(href: str, deal_ids: set[str]) -> str:
    dm = re.match(r"^(?:https?://(?:www\.)?bricksub\.com)?(?:/en)?/d/([a-z0-9-]+)/?$", href)
    return dm.group(1) if dm and dm.group(1) in deal_ids else ""


def _guide_href(href: str) -> str:
    gm = re.match(r"^(?:https?://(?:www\.)?bricksub\.com)?(?:/en)?/guides/([a-z0-9][a-z0-9-]+)/?$", href)
    return gm.group(1) if gm else ""


def _strip_tail(item: str) -> str:
    m = LINK_RE.match(item)
    return item[: m.end()] if m else item


def _starts_block(s: str) -> bool:
    return bool(IMG_RE.match(s) or TOOL_LINE_RE.match(s)
                or re.match(r"^([-*+]\s+|\d+[.)、]\s*|>|#)", s))


def _sections(body: str) -> tuple[str, list[tuple[str, list[str]]]]:
    """正文 → (导语, [(小标题, 行)])。第一个 ## 之前的第一段做导语，其余并成「正文」节。"""
    lines = body.replace("\r\n", "\n").split("\n")
    lines = [ln for ln in lines if not re.match(r"^#\s", ln)]  # 正文里的一级标题忽略（页面已有 H1）
    secs: list[tuple[str, list[str]]] = [("", [])]
    for ln in lines:
        m = re.match(r"^##\s+(.+)$", ln.strip())  # 只认二级标题分节；### 留在节内做 h3 块
        if m:
            secs.append((_plain(m.group(1)), []))
        else:
            secs[-1][1].append(ln)
    intro = secs[0][1]
    lead_lines: list[str] = []
    rest: list[str] = []
    started = False
    # 用下标切片，不用 intro.index(ln)：正文开头有空行时（手机编辑器常见），index 会找到最前面那个空行，
    # 把导语再当成一段正文重复渲染一遍（2026-12-06）。
    for k, ln in enumerate(intro):
        if not started and not ln.strip():
            continue
        if not started and _starts_block(ln.strip()):
            rest = intro[k:]
            break
        if ln.strip():
            started = True
            lead_lines.append(ln.strip())
        else:
            rest = intro[k:]
            break
    out = []
    if any(x.strip() for x in rest):
        out.append(("", rest))
    out += [s for s in secs[1:]]
    return _plain(" ".join(lead_lines)), out


SPECIAL_KEYS = ("answer", "faq", "caution", "sources", "related")


def _shape(blocks: list[dict]) -> list[tuple[str, int]]:
    return [(b["t"], len(b.get("items") or b.get("msgs") or ())) for b in blocks]


def _same_shape(lead: str, secs, lead_en: str, secs_en, deal_ids: set[str]) -> bool:
    """中英正文能否逐块对齐：导语都有、小节数相同、每节的块类型与条数一致。"""
    if bool(lead) != bool(lead_en) or len(secs) != len(secs_en):
        return False
    for (_, zl), (eh, el) in zip(secs, secs_en):
        z = _shape(_blocks(zl, lambda t: (t, t), deal_ids))
        e = _shape(_blocks(el, lambda t: (t, t), deal_ids, en=True))
        if z != e:
            return False
    return True


def _sec_key(h2: str, idx: int) -> str:
    # 2026-12-07 手写指南并入 Markdown：附录节只认「以关键词开头」的小标题，
    # 免得「国内平台：……付费参考」「证明资金来源时交什么」这类正文节被误判成来源节、挪到页尾。
    # 「先说结论」节（key answer）排在最前，节内的全粗体清单渲染成结论表（见 _answerize）。
    h = h2.strip()
    if h.startswith(("先说结论", "The short answer")):
        return "answer"

    def hit(keys: tuple[str, ...]) -> bool:
        return h.startswith(keys) or (len(h) <= 8 and any(k in h for k in keys))

    if hit(("常见问题", "FAQ", "问答")):
        return "faq"
    if hit(("注意", "提醒", "风险", "待核实")):
        return "caution"
    if hit(("来源", "参考")):
        return "sources"
    # 2026-12-06：手机写作入口也认「站内相关 / 相关条目」，走既有附录版式（灰色小标题、排在常见问题之后），
    # 免得同一站两套顺序；正文里没有这个标题的旧文章不受影响。
    if hit(("站内相关", "相关条目")):
        return "related"
    return f"s{idx}"


def _answerize(blocks: list[dict]) -> list[dict]:
    """「先说结论」与「常见问题」节里，每项都有粗体领头的清单 → 结论表（问 / 答一行一条）。"""
    out = []
    for b in blocks:
        if b["t"] == "list" and b["items"] and all(it["b"][0] for it in b["items"]):
            b = {"t": "answer", "rows": [{"k": it["b"], "v": it["text"]} for it in b["items"]]}
        out.append(b)
    return out


def _tool_cfg(meta: dict, where: str) -> dict:
    """指南里的工具参数（Pages CMS 表单字段）：缺省用默认值，非法值回退默认并打 warning。

    站长的要求（2026-12-08）：工具参数要能在 CMS 里改——批量上限、网格列数、二维码三色、
    默认底注文字。这里只做「读 + 校验 + 回退」，注入由 build_site.esim_qr_html 负责。
    """
    cfg = dict(TOOL_CFG_DEFAULT)
    for key, (lo, hi) in TOOL_CFG_LIMITS.items():
        raw = meta.get(key)
        if raw in (None, ""):
            continue
        try:
            v = int(str(raw).strip())
        except (TypeError, ValueError):
            print(f"  ! {where}：{key}「{raw}」不是整数，回退默认 {TOOL_CFG_DEFAULT[key]}", file=sys.stderr)
            continue
        if not lo <= v <= hi:
            print(f"  ! {where}：{key}={v} 不在 {lo}–{hi} 之间，回退默认 {TOOL_CFG_DEFAULT[key]}", file=sys.stderr)
            continue
        cfg[key] = v
    for key in ("qr_dark", "qr_accent", "qr_bg"):
        raw = str(meta.get(key) or "").strip()
        if not raw:
            continue
        if re.fullmatch(r"#[0-9a-fA-F]{6}", raw):
            cfg[key] = raw.upper()
        else:
            print(f"  ! {where}：{key}「{raw}」不是 #RRGGBB，回退默认 {TOOL_CFG_DEFAULT[key]}", file=sys.stderr)
    txt = str(meta.get("default_text") or "").strip()
    if len(txt) > 40:
        print(f"  ! {where}：default_text 超过 40 字，已截断", file=sys.stderr)
    cfg["default_text"] = txt[:40]
    return cfg


# ------------------------------------------------------------------ 一篇 → 指南数据
def _deal_index() -> dict[str, dict]:
    try:
        deals = json.loads((ROOT / "data" / "deals.json").read_text(encoding="utf-8"))
    except Exception:
        return {}
    if isinstance(deals, dict):
        deals = deals.get("deals") or []
    return {str(d.get("id")): d for d in deals if isinstance(d, dict)}


def _deal_index_en() -> dict[str, dict]:
    """英文标题在 data/deals_en.json（按 id 对应），deals.json 里没有 title_en（审计 L7）。"""
    try:
        deals = json.loads((ROOT / "data" / "deals_en.json").read_text(encoding="utf-8"))
    except Exception:
        return {}
    if isinstance(deals, dict):
        return {str(k): v for k, v in deals.items() if isinstance(v, dict)}
    return {str(d.get("id")): d for d in deals if isinstance(d, dict)}


def _published_at(meta: dict) -> str:
    """发布日期里可选的具体时间（HH:MM:SS），没有就返回空串。

    2026-12-09 站长（「新发的怎么靠后了」）：date 只写到天时，合集页同一天的三四篇没法分出
    先后。Pages CMS 的发布日期打开时间（.pages.yml 的 options.time）后新文章会写成
    2026-12-09T20:42，这里把时间部分取出来给排序用；老的只写日期的文章返回空串，口径不变。
    """
    m = re.match(r"^\d{4}-\d{2}-\d{2}[T ](\d{2}:\d{2})(?::(\d{2}))?", _s(meta.get("date")))
    return f"{m.group(1)}:{m.group(2) or '00'}" if m else ""


def _iso_ok(text: str) -> bool:
    try:
        return bool(re.match(r"^\d{4}-\d{2}-\d{2}$", text)) and date.fromisoformat(text) is not None
    except ValueError:
        return False


def _ann(where: str, msg: str) -> None:
    """Actions 注解（::warning）：只在实际构建进程里打一次。

    build_site 分两段跑：父进程只做 staging 复制、然后以 BRICKSUB_BUILD_STAGE=1 起子进程。
    两端都会 import 本模块，注解于是在日志里出现两次，白吃 Actions 的注解额度
    （2026-12-07 低危批 #12）。子进程才是真正的构建，注解只由它发；父进程改成普通日志。
    按 Actions 规范转义：% → %25、\r → %0D、\n → %0A（否则多行 / 百分号消息会被截断）。
    """
    if os.environ.get("BRICKSUB_BUILD_STAGE") == "1":
        safe = msg.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
        head = f"::warning file={where}::" if where else "::warning::"
        print(head + safe, file=sys.stderr)
    else:
        print(f"  ! {msg}", file=sys.stderr)


# 截断（2026-12-08 审计 C-5 重写）：只在分句边界收口，绝不切在小数（£1.48、94.2）或英文单词中间。
# 优先级：句末（。！？； 或后跟空格的 . ! ? ;）> 分句（，：；或后跟空格的 , :）> 并列（、 或英文「, 大写词」）> 词边界。
# 英文里并列逗号（「US, Canada, Australia」）不如直接在词边界截；中文没有词边界，并列顿号优先于硬截。
# limit 默认按字符数；wide=True 时按显示宽度算（全角 1、半角 0.5，用于中文面包屑「24 个全角字」）。
_SENT_CJK, _SENT_ASCII = "。！？；", ".!?;"
_CLAUSE_CJK, _CLAUSE_ASCII = "，：", ",:"
_TAIL_PUNCT = "。；，、：.;,:—–-·/ "
_ZH_TAIL_STOP = "与和及或的了在是把被对从向并且而"
_EN_STOP = {"a", "an", "the", "and", "or", "of", "to", "for", "with", "on", "in", "at", "by", "vs", "&"}
_CLOSE = {"（": "）", "(": ")", "「": "」", "“": "”"}


def _cw(ch: str) -> float:
    import unicodedata
    return 1.0 if unicodedata.east_asian_width(ch) in ("W", "F") else 0.5


def _tidy_tail(t: str) -> str:
    t = t.rstrip(_TAIL_PUNCT)
    # 截断落在括号 / 引号里：补上对应的右半边（「初创额度（Google $2,000、AWS $5,000」→ 补「）」）；
    # 左括号后面什么都没剩就整个去掉
    for o, c in _CLOSE.items():
        if t.count(o) > t.count(c):
            k = t.rfind(o)
            t = t[:k].rstrip(_TAIL_PUNCT) if not t[k + 1:].strip() else t + c
    return t


def _cut(text: str, limit: float, wide: bool = False, keep_end: bool = True, over: float = 1.0) -> str:
    """把 text 截到 limit 内。keep_end=True 时句末标点保留（「…。」），否则去掉尾部标点（问号叹号保留）。
    over > 1 时，limit 内找不到像样的边界，允许多走到 limit×over 内的第一个句末 / 分句处（卡片摘要用），
    比硬截在半个词上好。"""
    text = re.sub(r"\s+", " ", text.strip())
    if wide:
        n, w = 0, 0.0
        for ch in text:
            if w + _cw(ch) > limit:
                break
            w += _cw(ch)
            n += 1
    else:
        n = int(limit)
    if n >= len(text):
        return text if keep_end else _tidy_tail(text)
    floor = max(1, int(n * 0.45))
    latin = sum(ch.isascii() for ch in text) >= 0.8 * len(text)

    def nxt(k: int) -> str:
        return text[k + 1] if k + 1 < len(text) else " "

    def ascii_ok(k: int) -> bool:
        # 半角标点只在后面是空白（或结尾）时算边界：排除 1.48、3:8、1,000、e.g 中间
        return nxt(k).isspace()

    def scan(pred) -> int:
        for k in range(min(n, len(text) - 1), floor - 1, -1):
            if pred(k):
                return k
        return -1

    def scan_over(pred) -> int:
        for k in range(n + 1, min(int(n * over), len(text) - 1) + 1):
            if pred(k):
                return k
        return -1

    def is_sent(k: int) -> bool:
        ch = text[k]
        return ch in _SENT_CJK or (ch in _SENT_ASCII and ascii_ok(k))

    def is_clause(k: int) -> bool:
        ch = text[k]
        if ch in _CLAUSE_CJK:
            return True
        if ch in _CLAUSE_ASCII and ascii_ok(k):
            # 英文「, 大写词」多是并列（US, Canada），算弱边界
            return not (ch == "," and text[k + 2: k + 3].isupper())
        return False

    def is_weak(k: int) -> bool:
        return text[k] == "、" or (text[k] == "," and ascii_ok(k))

    def wch(c: str) -> bool:
        return (c.isascii() and (c.isalnum() or c in ".,%$'-/")) or c in "£€₱₺¥₩"

    def word_cut() -> str:
        k = n
        while k > 0 and wch(text[k - 1]) and wch(text[k]):
            k -= 1
        out = _tidy_tail(text[: k or n])
        while len(out) > 1 and out[-1] in _ZH_TAIL_STOP and not latin:  # 中文硬截别停在「与」「的」上
            out = _tidy_tail(out[:-1])
        words = out.split(" ")
        while len(words) > 1 and words[-1].lower() in _EN_STOP:  # 别停在 and / or / of 这类虚词上
            words.pop()
            out = _tidy_tail(" ".join(words))
            words = out.split(" ")
        return out

    k = scan(is_sent)
    if k >= 0:
        out = text[: k + 1]
        return out.rstrip() if keep_end else _tidy_tail(out)
    k = scan(is_clause)
    if k >= 0:
        return _tidy_tail(text[:k])
    if over > 1:
        k = scan_over(lambda i: is_sent(i) or is_clause(i))
        if k >= 0:
            out = text[: k + 1] if is_sent(k) else text[:k]
            return out.rstrip() if keep_end and is_sent(k) else _tidy_tail(out)
    if latin:
        return word_cut()
    k = scan(is_weak)
    if k >= 0:
        return _tidy_tail(text[:k])
    return word_cut()


def _crumb(title: str, limit: float, wide: bool) -> str:
    """面包屑末项：标题第一个「：」「:」「？」「?」之前的部分，过长再按分句 / 词边界截，不留尾部标点。"""
    head = re.split(r"[：？?]|:(?!\d)", title, maxsplit=1)[0].strip() or title
    return _cut(head, limit, wide=wide, keep_end=False).rstrip("？！?!")


def load_one(path: Path, deals: dict[str, dict]) -> dict | None:
    where = f"content/guides/{path.name}"
    text = path.read_text(encoding="utf-8")
    meta, body = _parse_front(text, where)
    # 键白名单（2026-12-10 P1-3）：拼错的键不能让字段静默缺席
    fatal_keys, unknown_keys = front_key_problems(meta, text, GUIDE_KEYS)
    for msg in unknown_keys:
        _ann(where, f"{path.name}：{msg}")
    if fatal_keys:
        raise FrontMatterError(where, "；".join(fatal_keys))
    bad_lists = list_type_problems(meta, text, GUIDE_STRING_LISTS)
    if bad_lists:
        raise FrontMatterError(where, "；".join(bad_lists))
    slug = path.stem.lower()
    if not SLUG_RE.match(slug):
        print(f"  ! 跳过 {path.name}：文件名只能用小写字母、数字和连字符")
        return None
    if str(meta.get("draft")).lower() in ("true", "1", "yes"):
        return None
    # 发布语言（2026-12-07，Pages CMS 表单「发布语言」）：both 中英（默认）/ zh 只中文 / en 只英文。
    lang = _s(meta.get("lang")).lower() or "both"
    lang = lang if lang in ("both", "zh", "en") else "both"
    if lang == "en":
        # 只英文：英文字段顶到中文位上解析（中文页不生成，这些值只为结构齐全），英文缺了就本篇不上线
        if not (_s(meta.get("title_en")) and _s(meta.get("body_en"))):
            _ann(f"content/guides/{path.name}", f"跳过 {path.name}：发布语言是只英文，但英文标题或英文正文没写（本篇本次不上线；已上线过的会让整个构建停止，见 guard_published_guides）")
            return None
        for k in ("title", "description", "read_note"):
            meta[k] = meta.get(f"{k}_en") or ""
        body = _s(meta.get("body_en"))
    title = _s(meta.get("title"))
    if not title or not body.strip():
        _ann(f"content/guides/{path.name}", f"跳过 {path.name}：缺少标题或正文（本篇本次不上线；已上线过的会让整个构建停止）")
        return None
    cat = _s(meta.get("category")).lower()
    if cat not in CATS:
        # 照旧归 AI 不停发，但要让站长看到（2026-12-08 审计）
        _ann(f"content/guides/{path.name}", f"{path.name}：分类 category「{cat or '空'}」不在六类内，本篇暂归 AI，请改正")
        cat = "ai"
    # 日期诚实（2026-12-05 审计 M3）：发布日 / 核验日绝不回退成构建当天。
    # 写错的那一篇本次不上线；2026-12-10 起已上线过的篇幅会停整个构建（build_site.guard_published_guides），
    # 不再「其它内容照常发布」——旧的 12-07 #7 口径只管还没发布过的新稿。
    day = _s(meta.get("date"))[:10]
    if not _iso_ok(day):
        print(
            f"  ! ✗ content/guides/{path.name}：发布日期 date 缺失或不是 YYYY-MM-DD"
            f"（{day or '空'}），本篇本次不上线；已上线过的会让整个构建停止（旧页面保留），草稿请设 draft: true",
            file=sys.stderr,
        )
        _ann("", f"✗ content/guides/{path.name}：发布日期 date 缺失或不是 YYYY-MM-DD（{day or '空'}）")
        return None
    checked = _s(meta.get("verified"))[:10]
    if checked and not _iso_ok(checked):
        print(
            f"  ! ✗ content/guides/{path.name}：最后核验 verified 不是 YYYY-MM-DD（{checked}），"
            "本篇本次不上线；已上线过的会让整个构建停止（旧页面保留），改成 YYYY-MM-DD 或删掉该行后重建自动上线",
            file=sys.stderr,
        )
        _ann("", f"✗ content/guides/{path.name}：最后核验 verified 不是 YYYY-MM-DD（{checked}）")
        return None
    # 核验日照写（可以早于发布日：先核验、后成文）；dateModified / sitemap 由 common.guide_dates 取两者较晚（2026-12-07）
    checked = checked or day
    mod = _s(meta.get("modified"))[:10]  # 可选：只做删改、没重新核验事实时填（2026-12-07）
    deal_id = _s(meta.get("deal"))
    if deal_id and deal_id not in deals:
        # 2026-12-21 规则十七：攻略指向不存在的条目 = 构建报错，不再「打印一句就清空」。
        # 以前这里只 print 到 stdout、把 deal_id 置空，关联悄悄消失而构建照样 EXIT 0，
        # 规则十七写的「机制会拦住」根本不成立（对账记录见 site-specs/build_site-codemap-v3.md）。
        raise FrontMatterError(
            f"content/guides/{path.name}",
            f"关联条目 deal: {deal_id} 在 deals 数据里不存在，本次构建停止"
            "（改成现有条目的 id，或删掉这一行）",
            front_key_lines(text).get("deal"),
        )
    # 更多关联条目 / 关联文章（2026-12-08 进表单，多选）：并进「站内相关」节；文章互链在 load_md_guides 里补反向
    extra_deals = []
    deals_lines = key_item_lines(text, "deals")
    for _i, x in enumerate(_str_list(meta.get("deals"))):
        if x not in deals:
            # 同上（2026-12-21 规则十七）：多选里的死链一样停构建。
            raise FrontMatterError(
                f"content/guides/{path.name}",
                f"更多关联条目 deals 里的 {x} 在 deals 数据里不存在，本次构建停止"
                "（改成现有条目的 id，或从列表里删掉它）",
                deals_lines[_i] if _i < len(deals_lines) else None,
            )
        elif x != deal_id and x not in extra_deals:
            extra_deals.append(x)
    rel_guides = [x for x in dict.fromkeys(_str_list(meta.get("related_guides"))) if x != slug]
    # 只在英文页挂的同族链（2026-12-16）：中文页不动。
    rel_guides_en = [x for x in dict.fromkeys(_str_list(meta.get("related_guides_en"))) if x != slug]
    # 只在英文页追加的问答（2026-12-16）：问题取 Google PAA 原句，答案从正文提炼；格式 q / a 两行一条。
    faq_en = []
    for it in meta.get("faq_en") or []:
        if not isinstance(it, dict):
            continue
        q, a = _s(it.get("q")), _s(it.get("a"))
        if q and a:
            faq_en.append({"k": q, "v": a})

    body_en = _s(meta.get("body_en"))
    title_en = _s(meta.get("title_en"))
    zh_only = lang == "zh" or not (body_en and title_en)

    lead, secs = _sections(body)
    lead_en, secs_en = _sections(body_en) if not zh_only else ("", [])
    deal_ids = set(deals)
    # 限时免费游戏日历（2026-12-11 第三轮）：正文有 tool: game-toc 时才把圆点清单里的站内链接
    # 留到渲染层（条目名 = 详情页链接），别的指南的清单保持原样。
    game_rows = bool(re.search(r"(?m)^\s*tool:\s*game-toc\s*$", body))
    if not zh_only and lang != "en" and not _same_shape(lead, secs, lead_en, secs_en, deal_ids):
        # 英文结构和中文对不上时，按块对齐会把中文原文填进英文页，check_en_pages 随即让整站构建失败。
        # 照 md_deals 的做法：英文没写齐先不出 /en/ 页，中文照常上线，补齐后下次重建自动生成（2026-12-06）。
        print(f"  ! {path.name}：英文正文的小节 / 段落 / 列表条数和中文对不上，本次只出中文页")
        zh_only = True
        lead_en, secs_en = "", []
    desc = _s(meta.get("description")) or _cut(lead, 150)
    desc_en = _s(meta.get("description_en")) or _cut(lead_en, 155)

    def P(zh: str, en: str | None = None) -> tuple[str, str]:
        return (zh, zh if zh_only or en is None else en)

    sections = []
    for idx, (h2, lines) in enumerate(secs, start=1):
        en_lines = secs_en[idx - 1][1] if not zh_only and idx - 1 < len(secs_en) else None
        en_h2 = secs_en[idx - 1][0] if en_lines is not None else None
        zh_blocks = _blocks(lines, lambda t: (t, t), deal_ids, en=lang == "en",
                            game_rows=game_rows)
        if en_lines is not None:
            en_blocks = _blocks(en_lines, lambda t: (t, t), deal_ids, en=True, game_rows=game_rows)
            zh_blocks = _merge(zh_blocks, en_blocks)
        if not zh_blocks:
            continue
        key = _sec_key(h2, idx)
        if key in ("answer", "faq"):
            zh_blocks = _answerize(zh_blocks)
        sections.append({
            "key": key,
            "short": P(h2 or "正文", en_h2 or "Guide"),
            "h2": P(h2 or "正文", en_h2 or "Guide"),
            "blocks": zh_blocks,
        })
    # 同一种附录节（常见问题 / 提醒 / 来源 / 站内相关）写了两个小标题时并成一节：
    # 页面按节的 key 生成锚点 sec-<key>，两节同 key 会出现重复 id、目录里两条同名（2026-12-06）。
    merged: list[dict] = []
    by_key: dict[str, dict] = {}
    for sec in sections:
        if sec["key"] in SPECIAL_KEYS and sec["key"] in by_key:
            by_key[sec["key"]]["blocks"] += sec["blocks"]
            continue
        by_key[sec["key"]] = sec
        merged.append(sec)
    sections = merged
    # 工具块（tool: esim-qr）：参数来自 frontmatter，统一挂到块上，渲染时直接用
    tool_cfg = _tool_cfg(meta, f"content/guides/{path.name}")
    for sec in sections:
        for b in sec["blocks"]:
            if b["t"] == "tool":
                b["cfg"] = tool_cfg
    # 日期树目录（2026-12-11）：正文写了 `tool: game-toc` 的指南才挂节点，其余指南产物不变
    _attach_game_toc(sections, deal_id, extra_deals, deals)
    # 常见问题折叠（2026-12-14 推广到全部指南）：只打 acc 标记，样式按需由渲染层注入
    _mark_faq_accordion(sections)
    if deal_id:
        d = deals[deal_id]
        link = {"t": "links", "items": [{
            "kind": "deal", "id": deal_id, "kicker": P(*REL_KICK["deal"]),
            "title": P(_s(d.get("title")) or deal_id, _s((_deal_index_en().get(deal_id) or {}).get("title")) or title_en),
            "desc": P("条目详情：额度、条件、步骤与风险。", "Entry details: value, conditions, steps and risks."),
        }]}
        rel = by_key.get("related")
        if rel is None:
            sections.append({
                "key": "related", "short": P("相关条目", "Related"), "h2": P("站内相关", "Related"),
                "blocks": [link],
            })
        elif not any(it.get("id") == deal_id for b in rel["blocks"] if b["t"] == "links" for it in b["items"]):
            # 正文已有「站内相关」节：关联条目并进去，不再另起一节
            rel["blocks"].insert(0, link)
    if extra_deals:
        linked: list[str] = []
        _collect_ids(sections, linked)
        items = [{
            "kind": "deal", "id": x, "kicker": P(*REL_KICK["deal"]),
            "title": P(_s(deals[x].get("title")) or x, _s((_deal_index_en().get(x) or {}).get("title")) or title_en),
            "desc": P("条目详情：额度、条件、步骤与风险。", "Entry details: value, conditions, steps and risks."),
        } for x in extra_deals if x not in linked]
        if items:
            _add_related(sections, items, P)
    if not sections:
        sections.append({"key": "s1", "short": P("正文", "Guide"), "h2": P("正文", "Guide"),
                         "blocks": [{"t": "p", "text": P(lead, lead_en)}]})

    # 2026-12-08 统一：卡片标题 = 标题；卡片摘要由描述按分句截出；小标签、专题标签都 = 分类名；
    # 面包屑由标题推出。不再有逐篇「差异化」字段（kicker / crumb / topic / card_desc / ended_title 已删）。
    card_desc = _cut(desc, 40, keep_end=False, over=1.3) + " →"
    card_desc_en = _cut(desc_en or title_en, 60, keep_end=False, over=1.3) + " →"
    cat_name = P(CAT_ZH[cat], CAT_EN[cat])
    # 来源说明是正文性质（核验来源 / 读取日期），保留可填
    note = _s(meta.get("read_note")) or f"本站 {day} 撰写。"
    note_en = _s(meta.get("read_note_en")) or f"Written by CLMOW, {day}."
    # 限时指南（2026-12-08 补回）：表单「活动截止日期」end + 结束提示标题/说明（中英各一）。
    # 过了 end 当天，每日重建自动在正文顶上挂「活动已结束」提示；不填 end 的指南输出不变。
    end_d = _s(meta.get("end"))[:10]
    ended = {}
    if _iso_ok(end_d):
        ended = {"end": end_d, "ended_t": P(f"这场活动已于 {end_d} 结束", f"This offer ended on {end_d}"),
                 "ended_b": P(_s(meta.get("ended_note")), _s(meta.get("ended_note_en")))}
    elif end_d:
        _ann(f"content/guides/{path.name}", f"{path.name}：活动截止日期 end 不是 YYYY-MM-DD，已忽略")
    return {
        "slug": slug,
        "source": "md",
        "lang": lang,  # 表单「发布语言」原值（both / zh / en）：已发布指南少了一版时用它判断是不是作者自己改的
        "zh_only": zh_only,
        "en_only": lang == "en",
        "topic": cat_name,
        "layout": "prose",
        "cat": cat,
        "icon": cat,
        "published": day,
        "published_at": _published_at(meta),
        "verified": checked,
        "modified": max(checked, mod) if _iso_ok(mod) else checked,
        "h1": P(title, title_en),
        "seo_title": P(f"{title} · CLMOW", title_en),
        "desc": P(desc, desc_en),
        "crumb": P(_crumb(title, 24, True), _crumb(title_en, 42, False) if title_en else None),
        "lead": P(lead or desc, lead_en or desc_en),
        # 英文指南的首屏快答（Short answer）：只出英文页，中文页一个字节不变（2026-12-16）
        "quick": _s(meta.get("answer_en")),
        "read_note": P(note, note_en),
        "jump_aria": P("本页目录", "On this page"),
        "about": P(title, title_en),
        "card": {"icon": cat, "kicker": cat_name,
                 "title": P(title, title_en), "desc": P(card_desc, card_desc_en)},
        "sections": sections,
        "cta": {"main": P(f"看全部{CAT_ZH[cat]}优惠", f"All {CAT_EN[cat]} deals"),
                "deal": P("条目详情", "Entry details"), "home": P("回首页", "Home")},
        **ended,
        # 分享封面（2026-12-08）：中英各自一张，不互相顶替；没传由 build_site 回退默认封面
        "cover": P(_s(meta.get("cover")), _s(meta.get("cover_en"))),
        "_rel_guides": rel_guides,
        "_rel_guides_en": rel_guides_en,
        "faq_en": faq_en,
        "tool_cfg": tool_cfg,
        "show_in": _cat_list(meta.get("show_in_categories"), path, "还放进哪些分类页"),
        "always_in": _cat_list(meta.get("all_deals_in"), path, "这些分类的详情页全挂本文"),
    }


def _str_list(v) -> list[str]:
    """表单多选：正常是列表；误存成单个字符串时按一项读。"""
    if v in (None, ""):
        return []
    if not isinstance(v, list):
        v = [v]
    return [s for s in (_s(x) for x in v) if s]


_CATS = ("ai", "cloud", "esim", "bank", "software", "crypto")


def _cat_list(v, path, label: str) -> list[str]:
    out: list[str] = []
    for c in _str_list(v):
        if c not in _CATS:
            print(f"  ! {path.name}：{label} 里的 {c} 不是站内分类，已忽略")
        elif c not in out:
            out.append(c)
    return out


def _collect_ids(node, out: list[str]) -> None:
    if isinstance(node, dict):
        if node.get("kind") == "deal" and node.get("id"):
            out.append(str(node["id"]))
        for child in node.values():
            _collect_ids(child, out)
    elif isinstance(node, list):
        for child in node:
            _collect_ids(child, out)


# ---------------------------------------------------------------- 日期树目录（game-toc）
# 2026-12-11 站长：常驻的「限时免费游戏」枢纽文要有日期日历目录（像归档树）；渲染层只折叠到「年 → 月」两级，
# 日是不可折叠的小标题（build_site.game_toc_html），所以节点仍是 年 → 月 → 日 三层，多出来的那层不占点击。
# Markdown 正文里的裸 HTML（<details>）会被当成普通段落转义，所以正文只写一行 `tool: game-toc`，
# 节点在这里按条目的 start 日期算好、随块一起交给 build_site 渲染；没有这一行的指南完全不受影响。
MONTH_EN = ("January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December")


def _today_iso() -> str:
    """今天（北京 / 新加坡时间，与站点其余日期口径一致）。

    2026-12-11：取不到 common.today_local 时也必须按北京时间算——退回 date.today() 的话，
    在 UTC 的 CI runner 上北京时间 0–8 点之间会差一天，刚结束的条目被当成还没结束。
    """
    try:
        from common import today_local  # type: ignore
        return today_local().isoformat()
    except Exception:
        try:
            from datetime import datetime
            from zoneinfo import ZoneInfo
            return datetime.now(ZoneInfo("Asia/Shanghai")).date().isoformat()
        except Exception:
            return date.today().isoformat()


def _toc_date(deal: dict) -> str:
    """树里挂哪一天：条目自己的开始日；没写 start 就退回入库日。"""
    for key in ("added", "start", "last_verified"):
        raw = _s(deal.get(key))[:10]
        if _iso_ok(raw):
            return raw
    return ""


def _toc_short(title: str) -> str:
    """目录叶子用的短标题：去掉开头的「[地区]」与结尾的「（…止）」活动期限尾，「新更日期」另有一列。"""
    t = _s(title).strip()
    t = re.sub(r"^[\[【][^\]】]{1,12}[\]】]\s*", "", t)
    t = re.sub(r"\s*[（(][^（()）]{0,24}(止|ends?)[）)]\s*$", "", t, flags=re.I)
    return t or _s(title)


def _game_toc_nodes(ids: list[str], deals: dict[str, dict], today: str,
                    anchors: set[str] | frozenset = frozenset()) -> list[dict]:
    """按日期分组的目录树：年 → 月 → 日 → 条目（新在前；同一天保持正文顺序）。

    叶子只带数据，标题中英都取条目的（英文标题缺失时退回中文，与站内其它卡片同口径）。
    anchors 是正文里真有锚点的「g-<id>」集合；有锚点的叶子在目录里点一下跳页内那一行（2026-12-11 第三轮），
    没有的仍回详情页。
    """
    en_index = _deal_index_en()
    years: dict[str, dict] = {}
    for did in dict.fromkeys(ids):
        d = deals.get(did)
        if not d:
            continue
        day = _toc_date(d)
        if not day:
            continue
        y, m, dd = day[:4], day[5:7], day[8:10]
        end = _s(d.get("end"))[:10]
        node = {
            "id": did,
            "anchor": f"g-{did}" if f"g-{did}" in anchors else "",
            "title": (_toc_short(d.get("title") or did),
                      _toc_short((en_index.get(did) or {}).get("title")
                                 or (en_index.get(did) or {}).get("title_en")
                                 or d.get("title") or did)),
            "ended": bool(_iso_ok(end) and end < today),
        }
        mo = years.setdefault(y, {"key": y, "label": (f"{y} 年", y), "months": {}})["months"]
        md_ = mo.setdefault(m, {"key": f"{y}-{m}",
                                "label": (f"{int(m)} 月", MONTH_EN[int(m) - 1]), "days": {}})["days"]
        dd_ = md_.setdefault(dd, {"key": day,
                                  "label": (f"{int(m)} 月 {int(dd)} 日",
                                            f"{int(dd)} {MONTH_EN[int(m) - 1]}"), "items": []})
        if not any(it["id"] == did for it in dd_["items"]):
            dd_["items"].append(node)

    def count(node: dict) -> int:
        if "items" in node:
            return len(node["items"])
        return sum(count(x) for x in (node.get("days") or node.get("months") or {}).values())

    out = []
    for y in sorted(years, reverse=True):
        ynode = years[y]
        ynode["n"] = count(ynode)
        ynode["months"] = [ynode["months"][m] for m in sorted(ynode["months"], reverse=True)]
        for mno in ynode["months"]:
            mno["n"] = count(mno)
            mno["days"] = [mno["days"][d] for d in sorted(mno["days"], reverse=True)]
        out.append(ynode)
    return out


def _game_row_name(raw: str) -> re.Match | None:
    """游戏行的第一个链接（= 游戏名）。2026-12-11 第四轮起它指向官方商店，不再限定站内。"""
    return LINK_RE.search(_s(raw))


def _game_detail_id(raw: str, deals: dict[str, dict]) -> str:
    """行内「→ [详情](/d/<id>/)」的链接 → 条目 id。锚点、结束判定都靠它。"""
    for m in LINK_RE.finditer(_s(raw)):
        did = _deal_href(m.group(2), set(deals))
        if did:
            return did
    return ""


def _game_row(text, deals: dict[str, dict]) -> str | None:
    """一个清单项是不是游戏行：是就返回条目 id，不是返回 None。

    2026-12-11 第三轮（Hark 审）：英文那侧必须链到**同一个**条目；链的是别的条目或根本
    没链，这一行就不当游戏行——否则英文页会用中文的字段填坑，check_en_pages 一把
    拿住中文，整站停构建。
    第四轮（站长「游戏名直链官方商店」）：游戏名那截改成商店外链，条目 id 改从行尾
    「→ 详情」的 /d/ 链接取；整行仍有那个链接才是游戏行（锚点、已结束中划线才有依据）。
    """
    zh = _s(text[0] if text else "")
    did = _game_detail_id(zh, deals)
    if not did or not _game_row_name(zh):
        return None
    en_raw = text[1] if len(text) > 1 else ""
    # 英文那侧必须存在（双语页里 == 中文说明是 zh_only）且链到同一个条目（2026-12-11 ChatGPT 审）
    if not en_raw or (en_raw != text[0] and _game_detail_id(en_raw, deals) != did):
        return None
    return did


def _mark_faq_accordion(sections: list[dict]) -> None:
    """常见问题：问答块改可折叠（原生 details/summary，零 JS 零动画；样式在 build_site.FAQ_ACC_CSS）。

    2026-12-14 站长：「这篇文章的常见问题的下拉结构推广到其他几篇」「因为好几篇文章我看太长了」——
    原先这段只在有 `tool: game-toc` 的枢纽页跑（写在 _attach_game_toc 里），现在所有指南都走这里，
    交互与样式和枢纽页一模一样。只认 key=faq 的节，与枢纽页原口径一致；「先说结论」（key=answer）不动。
    """
    for sec in sections:
        if sec.get("key") != "faq":
            continue
        for b in sec["blocks"]:
            if b["t"] == "answer":
                b["acc"] = True


def _attach_game_toc(sections: list[dict], deal_id: str, extra_deals: list[str],
                     deals: dict[str, dict]) -> None:
    """正文有 `tool: game-toc` 就给它算一份日期树；条目取正文里链到的（按出现顺序）+ frontmatter 的。

    2026-12-11 第三轮（站长「点链接跳到锚点」）：正文每个游戏行（圆点清单的一项）挂 id="g-<条目 id>"，
    目录叶子改成 #g-<id>，点一下跳到那一行，而不是直接跳走详情页；已结束的行在两者都加中划线。
    第四轮（站长「游戏名直链官方商店」、「faq改成可以折叠」）：名字那截改成商店外链后锚点不变；
    同时把常见问题的问答块标成可折叠（acc）。
    2026-12-14：FAQ 折叠那段已搬出本函数（见 _mark_faq_accordion），现在所有指南都折。
    """
    blocks = [b for sec in sections for b in sec["blocks"] if b.get("t") == "tool"
              and b.get("tool") == "game-toc"]
    if not blocks:
        return
    today = _today_iso()
    anchors: set[str] = set()
    for sec in sections:
        for b in sec["blocks"]:
            if b["t"] != "list":
                continue
            for it in b["items"]:
                txt = it.get("text") or ("", "")
                hit = _game_row(txt, deals)
                if not hit:
                    # 不是游戏行：把这一行的行内 Markdown 收回纯文字（普通清单项只转义，不收链接／粗体），
                    # 与本轮之前（与其它指南）的渲染一致（2026-12-11 Hark 审）。有粗体领头的行
                    # （常见问题）本来就已是 _plain、且可能在源头带转义，不再二次收拾；提醒要在收回前判。
                    zh = _game_detail_id(txt[0], deals)
                    zh_name = _game_row_name(txt[0])
                    if zh:
                        print(f"  ! 限时免费游戏日历：中文这行链到 {zh}，"
                              "英文那行没链同一条目，这一行按普通清单项渲染（不加锚点、不出链接）",
                              file=sys.stderr)
                    elif zh_name:
                        print("  ! 限时免费游戏日历：这一行没有行尾的「→ 详情」/d/ 链接，"
                              "按普通清单项渲染（不加锚点）", file=sys.stderr)
                    if not (it.get("b") or ("", ""))[0].strip():
                        it["text"] = tuple(_plain(x) for x in txt)
                    continue
                did = hit
                end = _s((deals.get(did) or {}).get("end"))[:10]
                anchor = f"g-{did}"
                if anchor in anchors:
                    anchor = ""   # 同一个条目被写了两行时只给第一行锚点，避免重复 id
                else:
                    anchors.add(anchor)
                it["game"] = did
                it["anchor"] = anchor
                it["ended"] = bool(_iso_ok(end) and end < today)
                b["cls"] = "gtc-games"
    ids: list[str] = []
    _collect_ids([b for sec in sections for b in sec["blocks"]], ids)
    order = [x for x in ([deal_id] + list(extra_deals)) if x] + [x for x in dict.fromkeys(ids)]
    nodes = _game_toc_nodes(order, deals, today, anchors)
    for b in blocks:
        b["nodes"] = nodes


def _add_related(sections: list[dict], items: list[dict], P) -> None:
    """把卡片并进「站内相关」节（没有就新建一节，排在附录位置由渲染层决定）。"""
    rel = next((s for s in sections if s["key"] == "related"), None)
    if rel is None:
        sections.append({"key": "related", "short": P("相关条目", "Related"), "h2": P("站内相关", "Related"),
                         "blocks": [{"t": "links", "items": items}]})
        return
    blk = next((b for b in rel["blocks"] if b["t"] == "links"), None)
    if blk is None:
        rel["blocks"].append({"t": "links", "items": items})
    else:
        blk["items"].extend(items)


# 「站内相关」卡片的小标签，自动卡与正文手写链接共用这一份（2026-12-09 站长拍板：中文「条目」
# 改「情报」；英文线统一成 Deal，连原有自动卡一起改）。build_site 渲染手写卡时补同款标签，
# 改文案只改这里。
REL_KICK = {"deal": ("情报", "Deal"), "guide": ("文章", "Guide")}

RELATED_MAX = 5  # 2026-12-08 用户规定：一个页面的相关推荐最多 5 个；超出的按顺序截掉并告警


def _cap_related(out: dict[str, dict]) -> None:
    for slug, g in out.items():
        for s in g["sections"]:
            if s["key"] != "related":
                continue
            n = 0
            for b in s["blocks"]:
                if b["t"] != "links":
                    continue
                keep = max(0, RELATED_MAX - n)
                if len(b["items"]) > keep:
                    drop = [it.get("id") or it.get("slug") or it.get("href") for it in b["items"][keep:]]
                    print(f"  ! content/guides/{slug}.md：「站内相关」超过 {RELATED_MAX} 条，未显示：{', '.join(map(str, drop))}")
                    b["items"] = b["items"][:keep]
                n += len(b["items"])


def _link_guides(out: dict[str, dict]) -> None:
    """关联文章双向：A 选了 B，A、B 两篇的「站内相关」都出对方（不存在的 slug 告警跳过，已链过的不重复）。

    2026-12-16：两套字段走同一条路——related_guides 中英两边都出；related_guides_en 只挂英文页
    （卡片带 en_only，build_site 在中文页过滤掉），因为站长 12-15 定了新内容只产英文、中文页不补。
    """
    pairs: list[tuple[str, str, bool]] = []
    for slug, g in out.items():
        for field, en_only in (("_rel_guides", False), ("_rel_guides_en", True)):
            for other in g.pop(field, []):
                if other not in out:
                    print(f"  ! content/guides/{slug}.md：关联文章 {other} 不存在，已忽略")
                    continue
                pairs += [(slug, other, en_only), (other, slug, en_only)]
    for src, dst, en_only in pairs:
        g, d = out[src], out[dst]
        have = [it.get("slug") for s in g["sections"] if s["key"] == "related"
                for b in s["blocks"] if b["t"] == "links" for it in b["items"] if it.get("kind") == "guide"]
        if dst in have:
            continue
        en_ok = not g["zh_only"]

        def P(zh: str, en: str | None = None, _ok=en_ok) -> tuple[str, str]:
            return (zh, en if _ok and en is not None else zh)
        item = {"kind": "guide", "slug": dst, "kicker": P(*REL_KICK["guide"]),
                "title": P(d["card"]["title"][0], d["card"]["title"][1]),
                "desc": P(d["desc"][0], d["desc"][1])}
        if en_only:
            item["en_only"] = True
        _add_related(g["sections"], [item], P)


def _merge(zh: list[dict], en: list[dict]) -> list[dict]:
    """中英两份块逐个对齐，把英文填进每个 (中文, 英文) 对的第二位；结构对不上时英文退回中文。"""
    if [b["t"] for b in zh] != [b["t"] for b in en]:
        return zh

    def fill(a, b):
        if isinstance(a, tuple) and isinstance(b, tuple):
            return (a[0], b[0])
        if isinstance(a, dict) and isinstance(b, dict):
            return {k: fill(v, b.get(k)) if k in b else v for k, v in a.items()}
        if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
            return [fill(x, y) for x, y in zip(a, b)]
        return a

    return [fill(a, b) for a, b in zip(zh, en)]


_CACHE: dict[str, dict] | None = None


def load_md_guides() -> dict[str, dict]:
    """slug → 指南数据（按发布日期升序，新的排在汇总页后面）。"""
    global _CACHE
    if _CACHE is not None:
        return _CACHE
    out: dict[str, dict] = {}
    errors: list[str] = []
    if CONTENT_DIR.exists():
        deals = _deal_index()
        for path in sorted(CONTENT_DIR.glob("*.md")):
            if path.name.startswith(("_", ".")) or path.stem.lower() == "readme":
                continue
            try:
                g = load_one(path, deals)
            except FrontMatterError as exc:
                # 写坏的这一篇本次不上线，但整个 task 失败（2026-12-10 P1-2）：
                # 以前退回逐行解析、静默降级，英文侧会变成 noindex 占位页而构建全绿。
                report_front_error(exc)
                errors.append(exc.where)
                continue
            if g:
                out[g["slug"]] = g
        _link_guides(out)
        _cap_related(out)
    if errors:
        print(
            f"front matter 有 {len(errors)} 个文件写坏了，本次构建停止（没有上线任何页面）："
            + "、".join(errors[:8]) + (" …" if len(errors) > 8 else "")
            + "——按上面的 ::error 行号改好后重新构建",
            file=sys.stderr,
        )
        raise SystemExit(1)
    _CACHE = dict(sorted(out.items(), key=lambda kv: (kv[1]["published"], kv[0])))
    return _CACHE


def md_guide_slugs(reserved: tuple[str, ...] = ()) -> tuple[str, ...]:
    gs = load_md_guides()
    # reserved：已在 common.GUIDE_ORDER 里排好位置的 slug（2026-12-07 起它们本身也是 Markdown），这里不重复列
    slugs = [s for s in gs if s not in reserved]
    # 新写的在前：按发布日期倒序
    slugs.sort(key=lambda s: str(gs[s].get("published") or ""), reverse=True)
    return tuple(slugs)
