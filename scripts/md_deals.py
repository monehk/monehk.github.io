"""手机录入条目：content/deals/<id>.md → data/deals.json（2026-12-05 Jun：只有手机，要能自己加条目）。

Jun 在 Pages CMS（.pages.yml 的「条目」集合）里填表单，保存即提交 content/deals/<id>.md，
daily-rebuild 工作流先跑本脚本把它并入 data/deals.json，再走 maintain_deals / build_site。

规则：
- 文件是这条的唯一来源：每次重建都按文件覆盖 deals.json 里同 id 条目的表单字段，
  表单没有的字段（dedup_key、added_at、筛选字段等）保留 / 由 maintain_deals 补。
  所以 deal-bot 或 deals-kb 同步把 deals.json 整体换掉，下次重建也会补回来。
- 只追加 / 更新，不删除：删掉 md 文件不会删条目（条目永久保留，过期进归档）。
- 日期一律按北京时间（common.today_local）：GitHub Actions 在 22:10 UTC 跑，用 date.today() 会写成前一天。
- 表单没填英文来源时沿用译文里已有的 source，不每天刷成当天日期（避免空提交）。
- draft: true 的文件跳过。
- 英文：英文页不允许出现中文，英文字段（标题、价值、亮点、地区、介绍、条件、步骤、风险）没写齐的条目先不并入，
  等补齐（Jun 自己写或交给 Hark 补）后下次重建自动上线。
- 新条目插到列表最前（新收录排序看 added_at，不看下标）。
- 发布语言 lang（2026-12-07）：both 中英（默认，英文没写齐照上面的规则先不并入）/ zh 只中文——
  不要求英文，deals.json 里记 lang: zh，build_site 只出中文详情页、不进英文列表与英文 sitemap。
  只英文（en）条目暂不支持：deals.json 以中文为主，整套中文页面都要改，选了会跳过并告警。
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import date_range_problem, http_url, today_local  # noqa: E402
from md_guides import (  # noqa: E402
    FrontMatterError, _parse_front, _s, _shrink, front_key_problems, list_type_problems, report_front_error,
)
from eligibility import FUNDING_LABELS, IDENTITY_LABELS, PHONE_LABELS, PLATFORMS, RESIDENCY_LABELS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "content" / "deals"
DATA = ROOT / "data" / "deals.json"
DATA_EN = ROOT / "data" / "deals_en.json"
CATS = {"ai", "cloud", "esim", "bank", "software", "crypto"}
COSTS = ("真正免费", "免费试用", "需要充值", "需要交易量", "需要邀请条件")  # 与 build_site.COST_CLASS 一致
NEED = ("value", "cost", "highlight", "regions", "conditions", "risk")  # 缺了会让整站构建停下
KYC = ("none", "cn_ok", "cn_ok_extra", "foreign_only")  # 与 build_site.kyc_fact 一致
IDENTITY, RESIDENCY, PHONE, FUNDING = IDENTITY_LABELS, RESIDENCY_LABELS, PHONE_LABELS, FUNDING_LABELS
# 通信参数：选项字段（值 → 允许集合）、按布尔存的字段、自由文本字段（2026-12-08 进表单）
COMM_CHOICE = {
    "vowifi": ("true", "false", "unknown", "n/a", "yes"),
    "has_number": ("true", "false"),
    "cn_roaming": ("true", "false", "unknown"),
    "free_sms_roam": ("true", "false", "unknown"),
    "long_term_keep": ("true", "false", "unknown"),
    "local_kyc": ("true", "false"),
    "online_activation": ("cloud", "partial", "on_site", "on_arrival", "web", "sim", "pre_registration", "unknown"),
    "euicc_compat": ("works", "partial", "blocked", "whitelist", "unknown"),
}
COMM_BOOL = {"has_number", "cn_roaming", "free_sms_roam", "long_term_keep", "local_kyc"}
COMM_TEXT = ("vowifi_note", "vowifi_note_en", "phone_number", "annual_keep_cost", "annual_keep_cost_en",
             "euicc_note", "euicc_note_en", "euicc_source", "comm_note", "comm_note_en", "comm_source", "comm_verified",
             "caution_badge", "caution_badge_en")  # 风控小徽标也按「写了才覆盖」处理
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{2,63}$")  # 3–64 字符，与 build_site._ID_RE 同一规则（2026-12-06 第三轮复检 3.4）


def _img_dims(src: str) -> tuple[int, int]:
    """站内图片转正后的真实宽高；量不到就返回 (0, 0)（页面不写死尺寸，和以前一样）。

    只给条目配图（shots）补 CMS 填不了的 w / h 用：路径必须落在站点根目录里，越界不碰。
    先按 EXIF 转正再量：手机竖拍的 jpg 常带 Orientation 6，不转正会把宽高量反，
    页面预留的占位框跟着错位（2026-12-12 Hark 复审）。"""
    path = (ROOT / src.lstrip("/")).resolve()
    try:
        path.relative_to(ROOT.resolve())
    except ValueError:
        return 0, 0
    try:
        from PIL import Image, ImageOps  # type: ignore

        with Image.open(path) as im:
            upright = ImageOps.exif_transpose(im)
            return int(upright.width), int(upright.height)
    except Exception:
        return 0, 0

# 条目 front matter 允许的键（2026-12-10 P1-3）：.pages.yml「条目」表单的 63 个字段，
# 加上表单外、代码会读的 9 个（domain / value_num / verified / source / source_en /
# brand_en / meta_desc / meta_desc_en / shots）。表单加字段要同步改这里。
DEAL_KEYS = frozenset({
    "title", "url", "category", "lang", "link", "brand", "aff_url", "value", "cost",
    "value_tier", "utility", "backlogged", "reputation", "caution_badge", "caution_badge_en",
    "highlight", "regions", "cn_usable", "kyc_level", "kyc_note", "identity_requirement",
    "residency_requirement", "phone_requirement", "funding_requirement", "platform_requirement",
    "geo_restriction", "vowifi", "vowifi_note", "vowifi_note_en", "has_number", "phone_number",
    "cn_roaming", "free_sms_roam", "long_term_keep", "annual_keep_cost", "annual_keep_cost_en",
    "online_activation", "local_kyc", "euicc_compat", "euicc_note", "euicc_note_en",
    "euicc_source", "comm_note", "comm_note_en", "comm_source", "comm_verified", "start",
    "end", "body", "conditions", "steps", "risk", "source_url", "last_verified", "draft",
    "title_en", "value_en", "highlight_en", "regions_en", "body_en", "conditions_en",
    "steps_en", "risk_en",
    # 2026-12-16 英文详情页重写：首屏快答 / FAQ 问答（FAQPage 同源）/ 英文核验日（中文页不动）
    "answer_en", "faq_en", "last_verified_en",
    # 表单外、代码会读的字段
    "domain", "value_num", "verified", "source", "source_en", "brand_en",
    "meta_desc", "meta_desc_en", "shots", "title_no_ended", "hand_tested",
})
# 必须是「纯字符串列表」的字段（形状校验，见 md_guides.list_type_problems）：
# steps / steps_en 里一句带「: 」的句子会被 YAML 读成键值对，渲染成 "{'A': 'B'}" 直接上线。
DEAL_STRING_LISTS = ("steps", "steps_en", "platform_requirement", "geo_restriction")

# 表单里真的有的字段（.pages.yml「条目」集合）：表单写成空值 = 清空 deals.json 里这一项（2026-12-08 #1）。
# 以前是把空值从待合并字典里筛掉再 cur.update()，旧值永远删不掉：截止日、推广链接、风控徽标
# 在 CMS 里清空后下次重建又回来了。表单外的字段（dedup_key、added_at、筛选字段等）绝不动。
# 注：url / title / category / value / highlight / regions / conditions / body / risk / cost / value_tier
# 是必填项，空值不会走到这里；steps 为空时保持原步骤（写空 = 不想改，不是删步骤）。
CLEARABLE = (
    "start", "end", "comm_verified",
    "shots",  # 详情页配图（2026-12-12 进 CMS）：在表单里清空 = 把这一条的图删掉
    "meta_desc",  # 手写的 meta description（英文用 meta_desc_en，见下）
    "aff_url",  # 连带清 affiliate（见 main）
    "caution_badge", "caution_badge_en",
    "cn_usable", "kyc_level", "kyc_note", "identity_requirement", "residency_requirement",
    "phone_requirement", "funding_requirement", "platform_requirement", "geo_restriction",
    "source_url",
    "vowifi", "vowifi_note", "vowifi_note_en", "has_number", "phone_number", "cn_roaming",
    "free_sms_roam", "long_term_keep", "annual_keep_cost", "annual_keep_cost_en",
    "online_activation", "local_kyc", "euicc_compat", "euicc_note", "euicc_note_en",
    "euicc_source", "comm_note", "comm_note_en", "comm_source",
    "hand_tested",  # 本站实测标记（2026-12-13）：md 里写空 = 取下详情页那枚胶囊
)


def _blank(value) -> bool:
    """表单没填：空串 / 空列表 / 未选。用于「表单给了空值 = 清空」的判定。"""
    return value is None or value == [] or not _s(value).strip()


def _real_date(text: str) -> bool:
    """YYYY-MM-DD 且确有其日：2026-02-30 这种格式对、日子不存在的，会让 build_site 数据校验失败、整站停更（2026-12-06）。"""
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", text):
        return False
    try:
        date.fromisoformat(text)
        return True
    except ValueError:
        return False


def _num(text: str) -> float:
    m = re.search(r"(\d[\d,]*(?:\.\d+)?)", text or "")
    if not m:
        return 0
    v = float(m.group(1).replace(",", ""))
    return int(v) if v.is_integer() else v  # 20000 不写成 20000.0，免得回读产生无意义改动


def _steps(v) -> list[str]:
    if isinstance(v, list):
        items = [_s(x) for x in v]
    else:
        items = [re.sub(r"^\s*(?:\d+[.、)]|[-*•])\s*", "", x) for x in _s(v).splitlines()]
    return [x.strip() for x in items if x and x.strip()]


def md_ids_on_disk() -> set[str]:
    """content/deals 里还存在的 id：文件名 + front matter 的网址名（手写，不依赖 YAML 解析）。

    只用来判断 deals.json 里哪些 id 已经「没有 md 了」（见 main 的孤儿告警），不参与并入。
    """
    ids: set[str] = set()
    if not SRC.is_dir():
        return ids
    for p in SRC.glob("*.md"):
        if p.name.lower() == "readme.md":
            continue
        ids.add(p.stem)
        try:
            text = p.read_text(encoding="utf-8")
        except OSError:
            continue
        front = text.split("\n---", 1)[0] if text.startswith("---") else ""
        m = re.search(r"^url:[ \t]*[\"']?([A-Za-z0-9][A-Za-z0-9_-]{2,63})", front, re.M)
        if m:
            ids.add(m.group(1))
    return ids


def load_md_deals() -> tuple[list[tuple[dict, dict, dict]], list[tuple[str, str, str]], list[tuple[str, str, str]], list[str]]:
    """返回 ([(中文字段, 英文字段, 表单状态)], 跳过的条目, 只丢了个别字段的条目, 网址名与文件名不一致的条目)。

    后两个列表都是「文件在、但没完整并入」的条目（draft 不算）：main 拿它们和 deals.json
    里已有的 id 对一遍——已在架的条目出现任何一种都是失败（2026-12-10 P1-5：以前只
    ::warning 就继续跑旧值，CMS 里看到和线上跑的不是同一份），新条目仍然只提醒。

    第四个列表是「front matter 的网址名（url）和文件名不一致、已按原 id 并入」的条目（2026-12-11
    P1 守卫，见下面 did 的注释）：它们不算失败，条目照常并入、站点照常构建，main 会把它们汇总打在最末尾。
    """
    out = []
    skipped: list[tuple[str, str, str]] = []
    partial: list[tuple[str, str, str]] = []
    errors: list[str] = []
    renamed: list[str] = []
    # 已在架的 id：判断「文件名」和 front matter `url` 哪个才是原条目用（见下面 did 的注释）。
    _existing = json.loads(DATA.read_text(encoding="utf-8"))
    known_ids = {str(d.get("id")) for d in _existing if isinstance(d, dict)} if isinstance(_existing, list) else set()
    if not SRC.is_dir():
        return out, skipped, partial, renamed
    batch_ids: dict[str, str] = {}  # 本批已用掉的 id → 用它的文件名（查同批撞 id）
    for p in sorted(SRC.glob("*.md")):
        if p.name.lower() == "readme.md":
            continue
        where = f"content/deals/{p.name}"
        text = p.read_text(encoding="utf-8")
        try:
            meta, body = _parse_front(text, where)
        except FrontMatterError as exc:
            # 写坏的 front matter 不再退回逐行解析（2026-12-10 P1-2：platform_requirement /
            # geo_restriction 会被拍平成字符串后静默丢掉，构建全绿、详情页少徽标）。
            report_front_error(exc)
            errors.append(where)
            continue
        fatal_keys, unknown_keys = front_key_problems(meta, text, DEAL_KEYS)
        for msg in unknown_keys:
            print(f"::warning file={where}::{p.name}：{msg}", file=sys.stderr)
        if fatal_keys:
            # 拼错的键（geo_restricton、platform-requirement）直接停：字段缺席时页面看着正常，
            # 没人会去猜是键名写错（2026-12-10 P1-3）。
            print(f"::error file={where}::{p.name}：" + "；".join(fatal_keys), file=sys.stderr)
            errors.append(where)
            continue
        bad_lists = list_type_problems(meta, text, DEAL_STRING_LISTS)
        if bad_lists:
            # 合法 YAML、类型错（2026-12-10，Muse 仓库审查）：steps_en 里 `- Install ...(clause 6.2: first data use)`
            # 被读成键值对，_steps() 的 str() 把 Python dict 字面量印到线上「How to join」。
            for msg in bad_lists:
                print(f"::error file={where}::{p.name}：{msg}", file=sys.stderr)
            errors.append(where)
            continue
        if meta.get("draft") in (True, "true", "True"):
            continue
        # 2026-12-11 P1 守卫：文件名才是条目的身份，front matter `url` 只是它的抄本。
        # 04 的 `operations.rename: false`（.pages.yml）只关「重命名文件」，挡不住在表单里改「网址名」：
        # 那一步只改 front matter、文件名不动，而以前这里按 url 取 id、main 只增不删 → 改一次网址就多
        # 一条新 id，旧条目还留在 deals.json 里继续 active（审计已实测 876→877：同一活动两个可索引页面、
        # 旧页不跳转、点击数分裂）。现在不一致时一律并入「本来就在架的那个 id」并打 ::error：
        # 不新建条目、不删旧条目、不改任何现有 URL，其余条目照常构建。
        url_id = _s(meta.get("url"))
        did = url_id or p.stem
        if url_id and url_id != p.stem:
            if ID_RE.match(p.stem) and (p.stem in known_ids or url_id not in known_ids):
                # 文件名在架（改 url 的情形）→ 原 id；url 不在架（全新条目）→ 文件名就是它的 id。
                did = p.stem
            else:
                # 文件名不在架、url 在架（文件被改名，或复制另存／手写新条目忘了改模板 url）→ 按 url
                # 并入已有条目：不是新行为（旧代码就按 url），但会把这份内容按字段盖到那条上；
                # 文件名不像 id 时同样退回 url，保持老行为。
                did = url_id
            renamed.append(p.name)
            print(
                f"::error file={where}::{p.name}：网址名（{url_id}）与文件名（{p.stem}）不一致，"
                f"本次按 id {did} 并入：不新增第二个 id、不删旧条目、线上 URL 不变。"
                "要改网址请新建条目，再在 data/redirects.json 给旧 id 写跳转；不要直接改这一格",
                file=sys.stderr,
            )
        title = _s(meta.get("title"))
        cat = _s(meta.get("category"))
        url = _s(meta.get("link"))
        if not (ID_RE.match(did) and title and cat in CATS and http_url(url)):
            print(f"::warning file=content/deals/{p.name}::跳过 {p.name}：网址名 / 标题 / 分类 / 官网链接 缺失或不合法（未并入数据）",
                  file=sys.stderr)
            skipped.append((did, "网址名 / 标题 / 分类 / 官网链接 缺失或不合法", p.name))
            continue
        miss = [k for k in NEED if not _s(meta.get(k))] + ([] if body.strip() else ["body"])
        if miss or _s(meta.get("cost")) not in COSTS:
            print(f"::warning file=content/deals/{p.name}::跳过 {p.name}：缺 {miss} 或成本门槛不在选项内（{_s(meta.get('cost'))}）（未并入数据）",
                  file=sys.stderr)
            skipped.append((did, f"缺 {miss} 或成本门槛不在选项内", p.name))
            continue
        # 并入前先按 build_site.validate 的同一套规则查（2026-12-07 停站护栏批 #3）：
        # 这类数据一旦并进 deals.json，下一次构建就整站停更，而编辑在 CMS 里看不到任何提示。
        aff = _s(meta.get("aff_url"))
        src = _s(meta.get("source_url"))
        checked = _s(meta.get("last_verified"))
        problems = []
        if checked and not _real_date(checked):
            problems.append(f"核验日期格式不对（{checked}）")
        checked_en = _s(meta.get("last_verified_en"))
        if checked_en and not _real_date(checked_en):
            problems.append(f"英文核验日期格式不对（{checked_en}）")
        if problem := date_range_problem(_s(meta.get("start")), _s(meta.get("end"))):
            problems.append(problem)
        for label, raw in (("推广链接", aff), ("来源链接", src)):
            if raw and not http_url(raw):
                problems.append(f"{label}不是 http(s) 链接（{raw[:40]}）")
        if problems:
            print(f"::warning file=content/deals/{p.name}::跳过 {p.name}（未并入数据）：" + "；".join(problems),
                  file=sys.stderr)
            skipped.append((did, "；".join(problems), p.name))
            continue
        # 同一批里两个 md 并成同一个 id（2026-12-12 审计 P1-1 小项）：以前只打普通日志，
        # 两条又都会并到同一个 id 上——线上只发布其中一条，另一份白存，编辑在 CMS 里
        # 两边都看得见、不知道哪份生效。并入行为不变（只升级告警），但改成 ::error 把两份
        # 文件都点出来，并写清楚怎么改。这也是「复制另存 / 改名后没改 url」的典型现场。
        if did in batch_ids:
            print(
                f"::error file={where}::{p.name}：和 {batch_ids[did]} 用的是同一个 id（{did}）。"
                "两条内容会并到同一条条目上，线上只发布其中一条，另一份白存。改法：把其中一个文件"
                "改名（文件名就是条目 id），或在 data/redirects.json 给不要的那个 id 写跳转到保留的"
                " id 后删掉那个文件；只改 front matter 的 url 不解决（见上面网址名守卫）",
                file=sys.stderr,
            )
        batch_ids[did] = p.name
        value = _s(meta.get("value"))
        brand_text = _s(meta.get("brand"))
        value_num_text = _s(meta.get("value_num"))
        # “核验过”只认表单显式提交（填了核验日 / 勾了 verified）：手机每次保存不再无条件写 True
        # 2026-12-07 全站导入：verified: false 显式写着的，填了核验日也不算核验过（老条目有 27 条是这样）
        vflag = _s(meta.get("verified")).lower()
        explicit_verified = vflag in ("true", "1", "yes") or (bool(checked) and vflag not in ("false", "0", "no"))
        today = today_local().isoformat()
        zh = {
            "id": did,
            "title": title,
            "brand": brand_text or (urlparse(url).hostname or "").removeprefix("www.").split(".")[0].title(),
            # domain 是品牌官网主域（logo / 去重用），不一定等于链接所在站（链接可能是来源文章）
            "domain": _s(meta.get("domain")) or (urlparse(url).hostname or "").removeprefix("www."),
            "category": cat,
            "value": value,
            "value_num": _num(value_num_text or value),
            "cost": _s(meta.get("cost")),
            "highlight": _s(meta.get("highlight")),
            "regions": _s(meta.get("regions")),
            "start": _s(meta.get("start")),
            "end": _s(meta.get("end")),
            "content": re.sub(r"\s+\n", "\n", body).strip(),
            "conditions": _s(meta.get("conditions")),
            "steps": _steps(meta.get("steps")),
            "url": url,
            "aff_url": aff,
            "affiliate": bool(aff),
            "source_url": _s(meta.get("source_url")) or url,
            "source_url_auto": not _s(meta.get("source_url")),
            "source": _s(meta.get("source")) or f"本站 {today} 手机录入",
            "source_auto": not _s(meta.get("source")),
            "last_verified_auto": not _s(meta.get("last_verified")),
            "risk": _s(meta.get("risk")),
            "origin": "phone",
            "last_verified": _s(meta.get("last_verified")) or today,
        }
        if explicit_verified:
            zh["verified"] = True
        # 2026-12-13：本站实测标记（md 里写实测日期，如 '2026-12-12'），详情页据此挂「本站实测」胶囊。
        # 只认 md 里显式写的值，不自动添加——没写的条目页面逐字节不变。
        if _s(meta.get("hand_tested")):
            zh["hand_tested"] = _s(meta.get("hand_tested"))
        # 参与资格（2026-12-06 加入表单）：选了就写；表单里留空 = 清空（见 CLEARABLE，2026-12-08 起），不再沿用旧值
        dropped: list[str] = []  # 本条目写了、但取值不在选项内而没写进 json 的字段
        cn = _s(meta.get("cn_usable")).lower()
        if cn in ("yes", "true"):
            zh["cn_usable"] = True
        elif cn in ("no", "false"):
            zh["cn_usable"] = False
        for k, ok in (("kyc_level", KYC), ("identity_requirement", IDENTITY), ("residency_requirement", RESIDENCY),
                      ("phone_requirement", PHONE), ("funding_requirement", FUNDING)):
            v = _s(meta.get(k))
            if v in ok:
                zh[k] = v
            elif v:
                print(f"! {p.name}：{k} 不在选项内（{v}），未写入", file=sys.stderr)
                dropped.append(f"{k} 取值不在选项内（{v}）")
        # 排序字段（2026-12-08 分层排序）：价值档 / 刚需 / 积压难通过，表单里显式选
        vt = _s(meta.get("value_tier"))
        if vt in ("high", "mid", "low", "unknown"):
            zh["value_tier"] = vt
        elif vt:
            print(f"! {p.name}：value_tier 不在选项内（{vt}），未写入", file=sys.stderr)
            dropped.append(f"value_tier 取值不在选项内（{vt}）")
        rep = _s(meta.get("reputation"))
        if rep in ("disputed", "poor"):
            zh["reputation"] = rep
        elif rep == "normal":
            # 表单默认「正常」= 取消标记：把旧的 disputed / poor 从 json 里清掉（2026-12-08 #1）
            pass
        elif rep:
            print(f"! {p.name}：reputation 不在选项内（{rep}），未写入", file=sys.stderr)
            dropped.append(f"reputation 取值不在选项内（{rep}）")
        for k in ("utility", "backlogged"):
            if k in meta:
                flag = _s(meta.get(k)).lower() in ("true", "1", "yes")
                zh[k] = int(flag) if k == "utility" else flag
        if _s(meta.get("kyc_note")):
            zh["kyc_note"] = _s(meta.get("kyc_note"))
        # 手写的 meta description（2026-12-09）：搜索摘要与卡片导语（highlight）解耦，
        # 没写就由 highlight 拼；表单写了空值 = 清空（见 CLEARABLE）。
        if _s(meta.get("meta_desc")):
            zh["meta_desc"] = _s(meta.get("meta_desc"))
        # 归档页不顶「Ended · 」/「Ended. 」前缀（2026-12-11 站长：Capital One 页按新文案重写
        # 标题与摘要，前缀会白占标题宽度、把描述挤到 156 以上）。只影响英文侧，中文页照旧。
        # 写在 md 里 true 才关；写 false 显式关掉这个开关（不回写时旧 json 的 true 会留着）。
        if "title_no_ended" in meta:
            zh["title_no_ended"] = _s(meta.get("title_no_ended")).lower() in ("true", "1", "yes")
        # 通信参数（2026-12-08 进表单）：md 里写了才覆盖，没写沿用 deals.json；
        # 表单写了空值 = 清空这一项（见 CLEARABLE / main），因为 CMS 下拉不选就是空串。
        for k, ok in COMM_CHOICE.items():
            if k not in meta or _s(meta.get(k)) == "":
                continue
            v = _s(meta.get(k)).lower()
            if v not in ok:
                print(f"! {p.name}：{k} 不在选项内（{v}），未写入", file=sys.stderr)
                dropped.append(f"{k} 取值不在选项内（{v}）")
                continue
            zh[k] = {"true": True, "false": False}.get(v, v) if k in COMM_BOOL else v
        for k in COMM_TEXT:
            if k in meta:
                zh[k] = _s(meta.get(k))
        # 条目配图（2026-12-09 JegoTrip）：md 里的 shots 列表原样收进 json，只放行站内路径；
        # 中英文用同一组图，说明按语言各一份。
        shots = meta.get("shots")
        if isinstance(shots, list):
            clean_shots = []
            for item in shots:
                if not isinstance(item, dict):
                    continue
                pic = _s(item.get("src"))
                if not (pic.startswith("/") and not pic.startswith("//")):
                    continue
                # 手机传来的 3–5 MB 原图先压成同名 .webp（与指南插图同一套 _shrink：最宽 1600、
                # 去 EXIF、按 EXIF 转正），详情页引用压缩版；原图不删（2026-12-12 Hark 复审）。
                pic = _shrink(pic)
                try:
                    pw, ph = int(_s(item.get("w")) or 0), int(_s(item.get("h")) or 0)
                except ValueError:
                    pw = ph = 0
                if not (pw and ph):
                    # CMS 上传的图没有宽高（手机上填不了）：按文件量一次，页面写死 width/height，
                    # 否则懒加载的图落地时才占位，正文整体往下跳（2026-12-12）。
                    pw, ph = _img_dims(pic)
                clean_shots.append({
                    "src": pic, "w": pw, "h": ph,
                    "alt": _s(item.get("alt")), "alt_en": _s(item.get("alt_en")),
                    "caption": _s(item.get("caption")), "caption_en": _s(item.get("caption_en")),
                })
            if clean_shots:
                zh["shots"] = clean_shots
        for k in ("platform_requirement", "geo_restriction"):
            if meta.get(k) not in (None, "", []) and not isinstance(meta.get(k), list):
                # CMS 误存成单个字符串时不逐字拆开、悄悄变空，先提示（2026-12-08 审计）
                print(f"::warning file=content/deals/{p.name}::{p.name}：{k} 应为列表，现为「{_s(meta.get(k))}」，已按单项读取", file=sys.stderr)
                meta[k] = [meta.get(k)]
        plats = [x for x in (_s(v) for v in (meta.get("platform_requirement") or [])) if x in PLATFORMS]
        if plats:
            zh["platform_requirement"] = plats
        geo = [x.upper() for x in (_s(v) for v in (meta.get("geo_restriction") or [])) if re.match(r"^-?[A-Za-z]{2,6}$", x)]
        if geo:
            zh["geo_restriction"] = geo
        lang = _s(meta.get("lang")).lower() or "both"
        # 表单真给了空值的字段：本次要从 deals.json 里删掉（2026-12-08 #1）。
        # 额外两条：aff_url 清空时 affiliate 一起清；reputation 选回「正常」= 取消 disputed/poor。
        clear = [k for k in CLEARABLE if k in meta and _blank(meta.get(k))]
        if rep == "normal" and "reputation" in meta:
            clear.append("reputation")
        if lang == "en":
            print(f"::warning file=content/deals/{p.name}::跳过 {p.name}：条目暂不支持「只英文」发布（未并入数据），"
                  "请改成中英或只中文", file=sys.stderr)
            skipped.append((did, "条目不支持「只英文」发布", p.name))
            continue
        if lang == "zh":
            # 只中文：不要求、也不并入英文字段
            zh["lang"] = "zh"
            if dropped:
                partial.append((did, "；".join(dropped), p.name))
            out.append((zh, {}, {"brand": bool(brand_text), "value_num": bool(value_num_text),
                                 "verified": explicit_verified, "lang": "zh", "clear": clear}))
            continue
        en = {k: _s(meta.get(k + "_en")) for k in ("title", "highlight", "value", "conditions", "regions", "risk")}
        en["content"] = _s(meta.get("body_en"))
        en["steps"] = _steps(meta.get("steps_en"))
        lack = [k for k, v in en.items() if not v and not (k == "steps" and not zh["steps"])]
        if lack:
            # 英文页不允许出现中文（build_site 会停站），英文没写齐的条目先不上线，补齐后自动并入。
            # 2026-12-08 #5：不再静默——以前只打一行普通日志，Actions 一片绿，编辑以为存上了。
            print(f"… 待补英文 {p.name}：{lack}")
            print(
                f"::warning file=content/deals/{p.name}::跳过 {p.name}：英文字段没写齐（{', '.join(lack)}），"
                "本条本次整条不并入（中文改动也不会上线）；补齐英文后下次重建自动并入",
                file=sys.stderr,
            )
            skipped.append((did, f"英文字段没写齐（{', '.join(lack)}）", p.name))
            continue
        en = {k: v for k, v in en.items() if v}
        # 手写的英文 meta description（2026-12-09）：选填，不写就由 highlight 拼，
        # 和上面六项必填英文不同，不能进 lack 检查（否则全站英文侧全被「待补英文」挡下）。
        if _s(meta.get("meta_desc_en")):
            en["meta_desc"] = _s(meta.get("meta_desc_en"))
        # 2026-12-16 英文详情页专属字段（选填，不进上面的必填缺项检查；中文页一字不出）：
        # answer_en 首屏快答、faq_en 问答（页面折叠块与 FAQPage 结构化同源）、last_verified_en 英文核验日。
        if _s(meta.get("answer_en")):
            en["answer_en"] = _s(meta.get("answer_en"))
        faq_en = []
        for it in meta.get("faq_en") or []:
            if not isinstance(it, dict):
                continue
            q, a = _s(it.get("q")), _s(it.get("a"))
            if q and a:
                faq_en.append({"q": q, "a": a})
        if faq_en:
            en["faq_en"] = faq_en
        if _s(meta.get("last_verified_en")):
            en["last_verified"] = _s(meta.get("last_verified_en"))
        en["source"] = _s(meta.get("source_en")) or f"Added by the site editor, {today}"
        # 表单没填英文来源时沿用已有译文里的 source：以前每天重建都把日期刷成今天，
        # 即使正文一个字没改也会产生一次提交（2026-12-06）。
        en["_source_auto"] = not _s(meta.get("source_en"))
        if _s(meta.get("brand_en")):
            en["brand_en"] = _s(meta.get("brand_en"))
        elif re.search(r"[\u3000-\u9fff\uff00-\uffef]", zh["brand"]):
            en["_brand_en_auto"] = True
            en["brand_en"] = (urlparse(url).hostname or "").removeprefix("www.").split(".")[0].title()
        if dropped:
            partial.append((did, "；".join(dropped), p.name))
        out.append((zh, en, {"brand": bool(brand_text), "value_num": bool(value_num_text), "verified": explicit_verified,
                             "lang": "both", "clear": clear,
                             "clear_en": ["meta_desc"] if "meta_desc_en" in meta and _blank(meta.get("meta_desc_en")) else []}))
    if errors:
        print(
            f"front matter 有 {len(errors)} 个文件写坏了，本次不并入任何条目（deals.json 未改）："
            + "、".join(errors[:8]) + (" …" if len(errors) > 8 else "")
            + "——按上面的 ::error 行号改好后重新跑",
            file=sys.stderr,
        )
        raise SystemExit(1)
    return out, skipped, partial, renamed


def main() -> int:
    items, skipped, partial, renamed = load_md_deals()
    deals = json.loads(DATA.read_text(encoding="utf-8"))
    # 已在架的条目没完整并入 → 失败（2026-12-10 P1-5）。
    # 以前这里只留一句 ::warning 就 continue：deals.json 留着旧值，d/<id>/ 按旧数据重建，
    # 工作流一片绿——CMS 里看到和线上跑的不是同一份（end 写成 2026-2-31、枚举字段写错、
    # 英文字段清空都算）。新条目（deals.json 里没有这个 id）跳过仍然只提醒：那是「先存草稿」的正常用法。
    known = {str(d.get("id")) for d in deals if isinstance(d, dict)}
    broken = [(did, why, name) for did, why, name in skipped if did in known]
    changed = [(did, why, name) for did, why, name in partial if did in known]
    if broken or changed:
        for did, why, name in broken:
            print(f"::error file=content/deals/{name}::在架条目 {did} 本次校验没过、被跳过：{why}"
                  "——线上会继续跑旧值，改好后重跑", file=sys.stderr)
        for did, why, name in changed:
            print(f"::error file=content/deals/{name}::在架条目 {did} 有字段没写进去：{why}"
                  "——线上会继续跑旧值，改好后重跑", file=sys.stderr)
        ids = [d for d, _, _ in broken + changed]
        print(
            f"有 {len(ids)} 个在架条目的改动没通过校验（{', '.join(ids[:8])}"
            + (" …" if len(ids) > 8 else "") + "），本次不写入 deals.json（一个都没改），以免线上数据和 CMS 不一致",
            file=sys.stderr,
        )
        return 1
    if not items:
        print("content/deals：没有手机录入的条目")
        return 0
    # deals.json 里有、content/deals 里没有 md 的 id（2026-12-12 审计 P1-1 小项）：md 是唯一
    # 事实源，没有 md 的条目在 CMS 里改不了，而这里「只增不删」会一直按 json 重建、永远在架。
    # 只 warning 列出（不算错、不拦构建）：提醒编辑该补文件还是该下线。
    on_disk = md_ids_on_disk()
    orphans = sorted(str(i) for i in known if i and i not in on_disk)
    if orphans:
        print(
            f"::warning file=content/deals::data/deals.json 里有 {len(orphans)} 个 id 没有对应的 md 文件"
            f"（content/deals/<id>.md）：{', '.join(orphans[:12])}"
            + (" …" if len(orphans) > 12 else "")
            + "。这些条目在 CMS 里看不到也改不了，重建时照旧按 json 上线；还在架的请补一份 md"
              "（文件名 = 条目 id），要下线的在 data/redirects.json 写跳转后从 deals.json 拿掉",
            file=sys.stderr,
        )
    en_map = json.loads(DATA_EN.read_text(encoding="utf-8")) if DATA_EN.exists() else {}
    by_id = {d.get("id"): d for d in deals}
    added = updated = 0
    for zh, en, form in items:
        cur = by_id.get(zh["id"])
        if cur is None:
            zh.pop("source_auto", None)
            zh.pop("last_verified_auto", None)
            zh.pop("source_url_auto", None)
            zh["added"] = today_local().isoformat()
            deals.insert(0, zh)
            added += 1
        else:
            before = json.dumps(cur, ensure_ascii=False, sort_keys=True)
            # 表单没填核验日 / 来源时沿用已有值，免得每天重建都把日期刷成今天
            for k in ("last_verified", "source"):
                if zh.pop(k + "_auto", False) and cur.get(k):
                    zh[k] = cur[k]
            # 同 id 已有条目：表单留空的字段不覆盖原值（步骤、推广链接、来源链接等），
            # 也不改 origin——否则手机上改一条老条目会冲掉数据、并跳过英文徽标检查（2026-12-06）
            # 2026-12-07 #6：origin 保留原值（新建时才是 phone），原有豁免不会因一次手机保存而丢
            # 2026-12-07 全站导入：老条目的 domain 有的是主域（support.claude.com → claude.com），
            # 链接仍在同一主域下就沿用原值，换了域名才按新链接改
            old_dom, new_dom = cur.get("domain", ""), zh.get("domain", "")
            if old_dom and (new_dom == old_dom or new_dom.endswith("." + old_dom)):
                zh["domain"] = old_dom
            if cur.get("origin"):
                zh["origin"] = cur["origin"]
            else:
                zh.pop("origin", None)
            # 2026-12-07 #13：只覆盖表单真正填了的字段——
            #  · brand 不按域名重猜（老条目的品牌已经人工核过，不该每次保存都被冲回去）
            #  · value_num 不按 value 文案重算（二手 VPS 的 60 被重算成 400 会排到真实现金奖励前面）
            #  · verified 不强写 True（只有表单填了核验日 / 勾了核验才算核验过）
            if not form["brand"]:
                zh.pop("brand", None)
            if not form["value_num"]:
                zh.pop("value_num", None)
            if not form["verified"]:
                zh.pop("verified", None)
            if not zh.get("aff_url"):
                zh.pop("aff_url", None)
                zh.pop("affiliate", None)
            if zh.pop("source_url_auto", False):
                zh.pop("source_url", None)
            zh = {k: v for k, v in zh.items() if v not in ("", [], None)}
            # 表单里真的清空了的字段：从 cur 里删掉（2026-12-08 #1）。
            # 以前只把空值从 zh 里筛掉再 cur.update()，旧值永远删不掉——截止日 / 推广链接 /
            # 口碑 / 风控徽标 / 资格 / 通信参数在手机 CMS 里清空后，下次重建又全回来了。
            for k in form.get("clear") or []:
                if cur.get(k) in (None, "", []):
                    continue  # 本来就是空（或没有）：不用动，避免把 "" 改成缺席的无效改动
                cur.pop(k, None)
                if k == "aff_url":
                    cur.pop("affiliate", None)
            if form["lang"] != "zh":
                cur.pop("lang", None)  # 改回中英：去掉只中文标记
            cur.update(zh)
            if json.dumps(cur, ensure_ascii=False, sort_keys=True) != before:
                updated += 1
        if en:
            source_auto = en.pop("_source_auto", False)
            cur_en = en_map.get(zh["id"], {})
            if en.pop("_brand_en_auto", False) and zh["id"] in en_map:
                # 老条目：没填英文品牌就沿用原值（原来没有就不加）
                if cur_en.get("brand_en"):
                    en["brand_en"] = cur_en["brand_en"]
                else:
                    en.pop("brand_en", None)
            if source_auto and cur_en.get("source"):
                en["source"] = cur_en["source"]
            for k in form.get("clear_en") or []:
                cur_en.pop(k, None)
            merged_en = {**cur_en, **en}
            if merged_en != cur_en:
                en_map[zh["id"]] = merged_en
    DATA.write_text(json.dumps(deals, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    DATA_EN.write_text(json.dumps(en_map, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"content/deals：新增 {added} 条，更新 {updated} 条")
    if renamed:
        # 放在最末尾再喊一次：::error 会进 Actions 的注解面板，这里保证翻日志最后几行也看得到。
        print(
            f"!! 有 {len(renamed)} 个条目的网址名（front matter url）与文件名不一致："
            + "、".join(renamed[:8]) + (" …" if len(renamed) > 8 else "")
            + "。已按上面那个 id 并入——不新增第二个 id、不删旧条目、线上 URL 不变；"
            "要改网址请新建条目并在 data/redirects.json 写跳转（上面每条都有 ::error）",
            file=sys.stderr,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
