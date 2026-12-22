#!/usr/bin/env python3
"""CLMOW — 界面文案（中英成对维护，构建时按页面语言取一侧）。

界面文案全部以 (中文, English) 成对存放，build_site.py 渲染 `/` 时只取中文、
渲染 `/en/` 时只取英文（经 `bi()` / `ui()`），页面里只有一份 DOM，不再成对内联。
优惠条目本身的英文放在 data/deals_en.json（与 deals.json 用 id 对应）。
"""
from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EN_DATA = ROOT / "data" / "deals_en.json"

# 界面文案：key -> (中文, English)
U: dict[str, tuple[str, str]] = {
    # 品牌 / 顶栏
    "brand": ("CLMOW", "CLMOW"),
    "brand_sub": ("全球优惠 · 每日核验", "Global deals · verified daily"),
    "brand_aria": ("CLMOW 首页", "CLMOW home"),
    # 顶栏右上角：「实操指南 / Guides」胶囊（2026-12-03 换掉 Blogger 徽标与 Sendwave 挂件，
    # 文案与 aria 见文件下方 top_guides / top_guides_aria）
    "search_open": ("搜索优惠、可用地区、类别…", "Search deals, regions, categories…"),
    "search_open_aria": ("搜索优惠、可用地区、类别", "Search deals, regions and categories"),
    "stat_active": ("进行中", "Live"),
    # 顶栏胶囊只数 status=active；7 天内到期的那批单独算在「即将截止」里，
    # 悬停 / 读屏能看到这个口径，三个数字相加才等于全站条目数。
    "stat_active_hint": ("含 {d} 天内即将截止的 {n} 条", "Includes the {n} ending within {d} days"),
    "stat_expiring": ("即将截止", "Ending"),
    "stat_archived": ("已归档", "Archived"),
    # 胶囊组正下方那行 10px 小字：说明站内排序口径（2026-12-08 改分层排序，不再叫 AI 打分）
    "stat_rank_note": ("按门槛与价值综合排序", "Ranked by ease and value"),
    # 桌面端（≥769）同一句说明改挂在首屏更新时间之后；手机仍用上面那行小字
    "hero_rank_note": ("· 综合排序", "· Ease-ranked"),
    "lang_switch": ("EN", "中文"),
    "lang_switch_aria": ("切换为英文版", "Switch to Chinese"),
    # 首屏
    "hero_h1": ("CLMOW•全球免费资源与优惠情报", "CLMOW"),
    "hero_tag": ("AI·云·eSIM·海外卡羊毛",
                 "AI, cloud, eSIM & card deals"),
    # 首屏行内的 Telegram 群徽标是纯 SVG 图形（无可见文字），文案只用在 aria-label / title 上
    # （复用下面的 submit_tg_aria），不再需要长短两种可见写法。
    "updated": ("北京时间 {t} 更新", "Updated {t} (UTC+8)"),
    "updated_short": ("{t} 更新", "Updated {t}"),
    # 右侧滑轨（英文控制在 2–5 字母，避免撑宽 38px 的手机滑轨）
    "nav_hot": ("发现", "Trend"),
    "nav_ai": ("AI", "AI"),
    "nav_crypto": ("币", "Coin"),
    "nav_bank": ("卡", "Card"),
    "nav_cloud": ("云", "VPS"),
    "nav_esim": ("eSIM", "eSIM"),
    "nav_software": ("软件", "App"),
    "nav_archive": ("归档", "Old"),
    "nav_top": ("顶部", "Top"),
    "nav_aria": ("分区导航", "Section navigation"),
    # 滑轨正上方的投稿按钮（原生弹窗）
    "nav_submit": ("投稿", "Submit"),
    "nav_submit_aria": ("投稿优惠情报，打开投稿表单", "Submit a deal — open the submission form"),
    # 投稿弹窗（Gmail 写信风格：横线分行，左标签右输入）
    "submit_title": ("投稿/反馈", "Submit/Report"),
    "submit_aria": ("投稿优惠情报", "Submit a deal"),
    # 弹窗顶部的二选一开关：投稿（默认）/ 失效反馈。英文侧同样压在一个胶囊里，不折行。
    "submit_mode_submit": ("投稿", "Submit"),
    "submit_mode_report": ("反馈", "Report"),
    "submit_mode_aria": ("选择提交类型：投稿或反馈", "Choose what to send: a deal or an expired report"),
    "submit_name": ("名称", "Name"),
    "submit_ph_name": ("优惠名称", "Deal name"),
    "submit_link": ("链接", "Link"),
    "submit_ph_link": ("https:// 活动或来源链接", "https:// offer or source link"),
    "submit_region": ("地区", "Region"),
    "submit_ph_region": ("全球/美区/英区/日区/韩区", "Global / US / UK / JP / KR"),
    "submit_ph_notes": ("亮点与门槛说明（选填）…", "Highlights & requirements (optional)…"),
    # 失效反馈模式：占位与错误提示改成「哪条失效了、为什么」，说明框问失效现象。
    "submit_ph_name_report": ("失效的活动名称", "Deal that stopped working"),
    "submit_ph_link_report": ("活动页或站内链接", "Offer page or site link"),
    "submit_ph_notes_report": ("失效情况：页面 404/活动已结束/接口报错…",
                               "What went wrong: 404, campaign ended, API error…"),
    "submit_need_name_report": ("请填写失效的活动名称", "Please name the deal that stopped working"),
    "submit_need_link_report": ("请填写活动页或站内链接", "Please add the offer or site link"),
    "submit_notes_aria": ("亮点与门槛说明", "Highlights and requirements"),
    "submit_notes_aria_report": ("失效情况说明", "What went wrong"),
    "submit_tg": ("交流群", "Group"),
    "submit_tg_aria": ("加入 Telegram 交流群", "Join the Telegram group"),
    # 页头那枚社区圆钮（2026-12-12 起指向 /i/ 链接合集页，不是直接进群）：读屏名单独一个 key，
    # 与投稿弹窗 .sd-tg 用的 submit_tg_aria 分开，以后改哪颗都不牵连另一颗。
    "community_icon_aria": ("交流群与链接", "Community & links"),
    "submit_send": ("提交", "Send"),
    "submit_need_name": ("请填写优惠名称", "Please add a deal name"),
    "submit_need_link": ("请填写活动或来源链接", "Please add an offer or source link"),
    "submit_failed": ("没发出去，检查网络再试一次", "Couldn't send — check your connection and try again"),
    "submit_wait": ("刚提交过，请等几秒再试", "Just sent — please wait a few seconds"),
    "submit_success": ("已收到！核验后会尽快收录 ✨", "Received! We'll verify and list it soon."),
    "submit_success_report": ("已收到反馈，我们会尽快核实 ✨", "Report received — we'll verify it shortly."),
    "submit_again": ("再投一条", "Submit another"),
    # 热榜 tab / 分区标题与说明
    "tab_fresh": ("最新收录", "New"),
    "tab_rank": ("高价值榜", "Top"),
    "tab_closing": ("即将截止", "Closing"),
    "tab_lottery": ("抽奖", "Prizes"),
    "tab_fresh_long": ("最新收录", "New"),
    "tab_rank_long": ("高价值榜", "Top value"),
    "tab_closing_long": ("即将截止", "Closing soon"),
    "tab_lottery_long": ("抽奖/高上限", "Lotteries"),
    "hot_aria": ("热榜", "Leaderboards"),
    "mod_fresh": ("最新收录", "Just added"),
    "mod_fresh_desc": ("最近 {h} 小时最新收录、且仍在进行的优惠，按收录时间倒序。点一条即可跳到分类里的完整详情。",
                       "Added in the last {h} hours and still live, newest first. Tap one to jump to its full details."),
    "mod_rank": ("高价值榜", "Top value"),
    "mod_rank_desc": ("按可预期到手金额排序（抽奖类按期望值折算），先挑最值钱的。",
                      "Ranked by expected cash value (lotteries by expected value, not the headline cap)."),
    "mod_closing": ("即将截止", "Closing soon"),
    # 「即将截止」的口径说明：tab 上的 ⓘ 点开就是这个（也留在分区头里给搜索引擎与读屏）。
    # 2026-12-13 站长点单「1234」：{w} 不再写死 30 天，改传「这批实际用到的窗口」(7 / 30)，
    # 与 tab 徽标、aria 同一口径；第二句改成不押数字的「按到期日先后往后补足」，
    # 否则 7 天批次会说「不足 10 条时用 7 天内的补足」，与徽标的 7 自相矛盾。
    "closing_info": ("{d} 天内到期的排最前，不足 {n} 条时按到期日先后往后补足；tab 上那颗小日历里的数字就是这批用到的窗口天数（这批约 {w} 天）；顶栏数字只数 {d} 天内。",
                     "{d}-day deals come first, then filled to {n} by expiry date; the number in the little calendar at the tab is the window this batch used (about {w} days); the top-bar number counts {d}-day deals only."),
    # tab 上迷你日历里印的窗口天数：{d} 或 {w}（中英文同一个写法，不带单位）。
    "closing_badge_d": ("{d}", "{d}"),
    "closing_badge_w": ("{w}", "{w}"),
    "closing_info_aria": ("即将截止的排序与计数口径（这批用到 {n} 天窗口）",
                          "How closing-soon deals are ranked (this batch uses the {n}-day window)"),
    "mod_lottery": ("抽奖/高上限", "Lotteries & high caps"),
    "mod_lottery_desc": ("上限很高、到手看运气的抽奖与阶梯任务，按上限金额排序，别按上限做预算。",
                         "High headline caps where the payout is luck-based; ranked by cap — don't budget on it."),
    "mod_ai": ("AI 工具大全", "AI Tools & Credits"),
    "mod_ai_desc": ("ChatGPT、Gemini、Claude、Copilot、Cursor 等免费额度与限时赠送，含学生专属。",
                    "Free tiers, credits and student plans for ChatGPT, Gemini, Claude, Copilot, Cursor and more."),
    "mod_crypto": ("Crypto 空投与积分", "Crypto Airdrops & Points"),
    "mod_crypto_desc": ("交易所新人奖励、任务空投与积分计划；奖励多为返佣券或代币，注意可提现条件。",
                        "Exchange sign-up rewards, quest airdrops and points programs; most pay in fee vouchers or tokens — check withdrawal terms."),
    "mod_bank": ("海外银行·U卡·跨境汇款", "Global Banks, Cards & Transfers"),
    "mod_bank_desc": ("开户奖励、虚拟卡返现、可双向叠加的邀请奖励（Wise/Sendwave/Taptap Send/Remitly 等）。",
                      "Account bonuses, virtual-card cashback and two-sided referral rewards (Wise / Sendwave / Taptap Send / Remitly)."),
    "mod_cloud": ("全球 VPS · 云 · 域名", "Global VPS, Cloud & Domains"),
    "mod_cloud_desc": ("永久免费实例、新人体验金、VPS 折扣与免费域名，部署前先看清到期、回收与绑卡验证规则。",
                       "Always-free instances, trial credits, VPS deals and free domains; check expiry, reclamation and card-verification rules first."),
    "mod_esim": ("全球 eSIM 指南", "Global eSIM Guide"),
    "mod_esim_desc": ("免费试用与首单折扣，每条都标出可用国家或地区与注册限制——先试网，再买大套餐。",
                      "Free trials and first-order discounts, each with its usable countries and sign-up limits — test the network before buying a big plan."),
    "mod_software": ("软件与数字服务", "Software & Digital Services"),
    "mod_software_desc": ("学生免费计划、开发者礼包、订阅折扣与其他数字服务优惠。",
                          "Student plans, developer packs, subscription deals and other digital services."),
    "mod_archive": ("怀旧小屋·已结束活动", "Nostalgia Corner · Ended offers"),
    "mod_archive_desc": ("已过期活动全部保留供查档，可按截止时间翻看历史优惠。",
                         "Every expired offer is kept for reference, latest end date first."),
    "mod_empty": ("该分类暂无符合条件的优惠", "No offers match here yet"),
    # 首页每个分类只内联前 25 条，其余走分类目录页；锚文本里带分类名（头部关键词），
    # 既是给读者的去路，也是给分类页的一条站内锚文本。英文页不得出现中文。
    # 2026-12-02 同行排版 + 当晚二次调整：句尾不再带「·」（Zov：中间那个点删掉），
    # 前缀与「分类名 →」之间只靠空格分隔；手机端两者各占一行、各自居中。
    "see_all_pre": ("查看全部 {n} 条", "View all {n}"),
    "see_all_aria": ("打开分类页：{name}", "Open the {name} category page"),
    # 板块全库条数超过首页内联上限时，把「没展开的条数」直接写进同一颗胶囊：
    # 「还有 56 条没展开 · 查看全部 80 条 →」。窄屏要单行，所以这句不带分类名（分类名留在 aria 里）。
    "see_all_n": ("查看全部 {n} 条 →", "View all {n} →"),
    # 归档区超过内联上限时的一句说明（当前只有 4 条过期活动，平时不出现）
    "pager_prev": ("上一页", "Previous page"),
    "pager_next": ("下一页", "Next page"),
    # 卡片
    "see_official": ("见官方活动页", "See the official offer page"),
    "detail_open": ("详情", "Details"),
    "detail_expand": ("展开详情", "Expand details"),
    "detail_collapse": ("收起详情", "Collapse details"),
    "go_full": ("原文", "Source"),
    "go_short": ("原文", "Source"),
    "go_aria": ("原文链接", "Open the source link"),
    "go_official_full": ("官网", "Official"),
    "go_official_short": ("官网", "Official"),
    "go_official_aria": ("官网活动页", "Open the official offer page"),
    "actual_value": ("实际价值", "Actual value"),
    # 勾号不再用字符：改由 3D 蓝盾 SVG 承担（见 build_site.icon3d），文字只留语义
    "verified": ("已核验", "Verified"),
    "unverified": ("待核实", "Unverified"),
    # 2026-12-13 站长定稿：亲手实测过的条目挂一枚同款胶囊（不加日期，日期在下方最后验证行）
    "hand_tested": ("本站实测", "Tested by us"),
    "f_what": ("优惠内容", "What you get"),
    "cf_full": ("全文", "Full"),
    "cf_foot": ("CLMOW", "CLMOW"),
    "f_conditions": ("参与条件", "Conditions"),
    "f_regions": ("适用地区", "Regions"),
    "f_period": ("开始及截止时间", "Starts & ends"),
    "f_steps": ("参与步骤", "Steps"),
    "dp_how": ("怎么参与", "How to join"),
    "dp_req": ("前提条件", "Requirements"),
    "dp_elig_aria": ("参与资格", "Eligibility"),
    "f_link": ("官方活动链接", "Official link"),
    # 「官方活动链接」那一行：网址本身改成点按复制（2026-11-23），这三个是它的无障碍名与吐司文案
    "url_copy_aria": ("点按复制官方活动链接", "Tap to copy the official link"),
    "copy_done": ("已复制链接", "Link copied"),
    "copy_manual": ("请长按网址复制", "Press and hold the link to copy"),
    "f_source": ("来源", "Source"),
    "f_last_verified": ("最后验证", "Last verified"),
    "f_added": ("收录", "Added"),
    "not_announced": ("官方未公布", "Not announced"),
    "ongoing_not_announced": ("长期/官方未公布", "Ongoing / not announced"),
    "ongoing": ("长期有效", "Ongoing"),
    # 展开卡 / 详情页的「开始至截止」三列块：中列连词、右列无截止日期时的两种说明
    "pd_to": ("至", "to"),
    "pd_ongoing": ("长期", "Ongoing"),
    "pd_tbd": ("未公布", "TBD"),
    "ended_word": ("已结束", "Ended"),
    "ends_today": ("今天截止", "Ends today"),
    "ends_tomorrow": ("明天截止", "Ends tomorrow"),
    # 搜索与筛选
    "modal_title": ("搜索与筛选", "Search & filter"),
    "modal_aria": ("搜索与筛选", "Search and filter"),
    "close": ("关闭", "Close"),
    "search_field_aria": ("搜索优惠", "Search deals"),
    "search_ph": ("搜活动、品牌、国家，如 eSIM",
                  "Search offers, brands or countries"),
    "f_time": ("时间", "Time"),
    "time_all": ("全部", "All"),
    "time_24h": ("24h", "24h"),
    "time_48h": ("48h", "48h"),
    "time_7d": ("7天", "7d"),
    "time_past": ("7天前", "Older"),
    "f_sort": ("排序", "Sort"),
    "sort_rank": ("综合", "Recommended"),
    "sort_value": ("价值", "Value"),
    "sort_new": ("最新", "New"),
    "sort_end": ("截止", "Ending"),
    "f_cat": ("类别", "Type"),
    "all": ("全部", "All"),
    "cat_ai": ("AI", "AI"),
    "cat_crypto": ("币", "Crypto"),
    "cat_bank": ("银行卡", "Banks"),
    "cat_cloud": ("云", "Cloud"),
    "cat_esim": ("eSIM", "eSIM"),
    "cat_software": ("软件", "Software"),
    "f_cost": ("门槛", "Entry"),
    "f_verify": ("核验", "Status"),
    "match_before": ("匹配 ", ""),
    "match_after": (" 条", ""),
    "match_after_en": ("", " matching"),
    "reset": ("重置", "Reset"),
    "done": ("完成", "Done"),
    # 搜索索引没拉下来时的轻提示 + 重试（断网 / 404 后不会永久锁死）
    "idx_fail": ("搜索索引没加载出来，先只搜本页卡片",
                 "Search index did not load — searching this page only"),
    "idx_retry": ("重试", "Retry"),
    # 单条独立详情页（/d/<id>/ 与 /en/d/<id>/）
    "dp_back": ("首页", "Home"),
    "dp_back_aria": ("返回CLMOW首页", "Back to the CLMOW home page"),
    "dp_crumb_aria": ("面包屑", "Breadcrumb"),
    "dp_crumb_home": ("首页", "Home"),
    "dp_switch_aria": ("查看这一条的英文版", "Read this deal in English"),
    # 合规页（about / privacy / disclosure）用「这一页」而不是「这一条」
    "page_switch_aria": ("查看这一页的英文版", "Read this page in English"),
    "page_switch_aria_zh": ("查看这一页的中文版", "Read this page in Chinese"),
    "dp_switch_aria_zh": ("查看这一条的中文版", "Read this deal in Chinese"),
    # 只中文 / 英文侧暂停的条目：/en/d/<id>/ 只有指回中文页的占位，语言钮去英文分类页，
    # 读屏文案必须说清楚去处（2026-12-08 #8：原来还报「查看这一条的英文版」，实际没有那一版）
    "dp_switch_aria_held": ("查看英文站分类页（本条暂无英文版）", "Open the English category page; this entry has no English version yet"),
    "dp_switch": ("EN", "中文"),
    "dp_status_active": ("进行中", "Live"),
    "dp_status_soon": ("即将截止", "Ending soon"),
    "dp_status_expired": ("已结束 · 归档", "Ended · archived"),
    "dp_archived": (
        "已归档：活动已于{d}结束，本页内容仅作查档参考，官方入口可能已失效。",
        "Archived: this offer ended on {d}. Details are kept for reference and the official page may no longer work.",
    ),
    "dp_facts_status": ("状态", "Status"),
    "dp_facts_deadline": ("截止时间", "Deadline"),
    "dp_facts_period": ("活动时间", "Period"),
    "dp_facts_check": ("核验状态", "Verification"),
    "dp_facts_cost": ("参与门槛", "Requirement"),
    "dp_facts_value": ("实际价值", "Actual value"),
    "dp_highlight": ("亮点", "Highlight"),
    "dp_copy_link": ("复制链接", "Copy link"),
    "dp_unconfirmed": ("未确认", "Unconfirmed"),
    "dp_from": ("{d} 起", "From {d}"),
    "dp_risk": ("风险提示", "Watch out"),
    "dp_content": ("优惠内容", "What you get"),
    "dp_eligibility": ("参与资格", "Eligibility"),
    "dp_source_block": ("来源与核验", "Source & verification"),
    "dp_official": ("前往官方活动页", "Open the official offer"),
    "dp_source_post": ("来源原帖", "Source post"),
    "dp_more": ("相关推荐", "Related deals"),
    "dp_more_all": ("查看全部优惠", "Browse all deals"),
    "dp_permalink": ("详情页", "Detail page"),
    # 首页 220 个「详情页 ↗」链向不同条目，读屏 / 搜索却念成同一句：
    # 给每条带上标题做 aria-label，可见文字保持简洁不变。
    "dp_permalink_aria": ("{t} · 详情页", "{t} · detail page"),
    "dp_link_aria": ("在新标签页打开", "opens in a new tab"),
    "dp_related_aria": ("相关推荐", "Related deals"),
    # 分类目录页（/category/<slug>/ 与 /en/category/<slug>/）
    "cat_count": ("{n} 条进行中的优惠", "{n} live offers"),
    "cat_sort_note": ("分区内按门槛与价值综合排序", "Ranked by ease and value within each section"),
    "cat_other": ("浏览其他分类", "Browse other categories"),
    "cat_aria": ("分类目录", "Category contents"),
    "cat_all_home": ("首页看全部优惠", "All deals on the home page"),
    "cat_empty": ("该分类暂无进行中的优惠", "No live offers in this category yet"),
    "cat_archive_note": ("该分类另有 {n} 条已结束活动，仍保留在归档里可随时回查。",
                         "{n} ended offers from this category are kept in the archive."),
    "cat_archive_link": ("查看归档", "Open the archive"),
    "cat_open": ("查看该分类全部优惠", "Browse this category"),
    "cat_switch_aria": ("查看这一分类的英文版", "Read this category in English"),
    "cat_switch_aria_zh": ("查看这一分类的中文版", "Read this category in Chinese"),
    # 分类页 2026-12-01 增量：H2 子主题分区 + 底部 FAQ + 最近收录
    "cat_faq_h2": ("常见问题", "Frequently asked questions"),
    "cat_latest_h2": ("最近收录", "Latest additions"),
    "cat_latest_note": ("最近更新的几条，按收录时间排；完整历史在归档页。",
                        "The newest entries by the date we added them; the full history lives in the archive."),
    "cat_jump": ("跳到", "Jump to"),
    # 常青指南页 /guides/<slug>/（2026-12-03 起）：与分类页同一套外壳与胶囊语言
    "gd_crumb": ("2026 免费 eSIM 盘点", "Free eSIM trials 2026"),
    "gd_switch_aria": ("查看这份指南的英文版", "Read this guide in English"),
    "gd_switch_aria_zh": ("查看这份指南的中文版", "Read this guide in Chinese"),
    "gd_updated": ("最后核验 {d}", "Last verified {d}"),
    "gd_count": ("{n} 条在效免费 eSIM", "{n} live free eSIM offers"),
    "gd_detail": ("站内详情页", "Detail page"),
    "gd_cn": ("大陆可用", "CN OK"),
    "gd_cn_no": ("不可用", "No"),
    "gd_cn_ended": ("12/4 起停用", "Off from 4 Dec"),
    "gd_note_label": ("提醒", "Watch out"),
    "gd_cta_cat": ("看全部 eSIM 优惠", "All eSIM deals"),
    "gd_cta_archive": ("已结束的免费 eSIM", "Ended free eSIMs"),
    "gd_cta_home": ("回首页", "Home"),
    "gd_toc": ("本文目录", "Contents"),
    "gd_src_label": ("来源：", "Sources: "),
    # 指南汇总页 /guides/ 与 /en/guides/（2026-12-03 新增）：全部常青指南的父级页面
    "gi_crumb": ("实操指南", "Guides"),
    "gi_kicker": ("常青指南 · 2026", "EVERGREEN GUIDES · 2026"),
    "gi_title": (
        "实操指南与避坑攻略：AI 额度、云服务、eSIM 与返现怎么领 · CLMOW",
        "Verified Guides: AI Credits, Free Cloud Tiers, eSIM & Cashback | CLMOW",
    ),
    # 2026-12-05 用户：描述覆盖现有全部专题（AI、云与托管、eSIM 流量、汇款返现、软件限免）
    "gi_desc": (
        "CLMOW的全部实操指南：AI 订阅与免费 API 额度、AWS 等云服务与终身免费托管、"
        "免费 eSIM 与流量、汇款与充值返现、软件限免。每篇按官方页面核验，写清额度、门槛、失败原因与替代方案。",
        "Every CLMOW playbook: AI subscriptions and free API credits, free cloud tiers and hosting, "
        "free eSIM data, remittance and top-up cashback, and software giveaways, each checked against official pages.",
    ),
    "gi_h1": ("实操指南与避坑攻略", "Verified Guides & Playbooks"),
    "gi_lead": (
        "挑一篇你手上正要做的，点进去照做即可。",
        "Pick the one you need and follow along.",
    ),
    "gi_count": ("{n} 篇实操指南 · 逐条核验", "{n} playbooks, each verified line by line"),
    "gi_read": ("阅读全文", "Read the guide"),
    # 指南索引（/data/guides.<lang>.json）取不到时会重试 3 次再放弃（2026-12-07 #9）：
    # 两句短文案分别用在搜索弹窗里、专题筛选条下，样式沿用 .gi-empty / .idx-fail
    "gi_load_fail": ("指南索引没加载出来，稍后再试或刷新页面。", "Couldn't load the guide index. Try again shortly or refresh the page."),
    "gi_filter_fail": ("专题筛选暂不可用，下面是全部指南。", "Filtering is unavailable right now; all guides are listed below."),
    "gi_aria": ("实操指南列表", "Guide list"),
    "gi_note": (
        "金额、门槛与规则随时会变：每篇正文都写了最后核验日，动手前再看一眼官方页面。",
        "Amounts, limits and rules move: every guide carries the date it was last verified, so check "
        "the official page once more before you act.",
    ),
    "gi_cta_home": ("回首页看全部优惠", "Back to live offers"),
    "gi_cta_archive": ("怀旧小屋·已结束", "Archive · Ended offers"),
    "gi_switch_aria": ("查看指南汇总页的英文版", "Read the guides index in English"),
    "gi_switch_aria_zh": ("查看指南汇总页的中文版", "Read the guides index in Chinese"),
    # 顶栏右上角的「实操指南」胶囊（2026-12-03 换掉 Blogger 徽标）
    "top_guides": ("实操指南", "Guides"),
    # 手机端顶栏只放这颗短胶囊（顶栏一行放不下「实操指南」四个字 + 站名 + 搜索 + 两颗统计胶囊）
    "top_guides_short": ("指南", "Guides"),
    "top_guides_aria": (
        "打开实操指南汇总页：全部常青攻略",
        "Open the guides: all evergreen playbooks",
    ),
    # 归档列表页（/archive/ 与 /en/archive/）：全部已结束条目按截止时间倒序
    "archive_title": ("怀旧小屋·已结束活动：历史优惠、开户奖励与免费额度查档",
                      "Nostalgia Corner · Ended offers: past bonuses, credits and freebies"),
    "archive_desc": (
        "CLMOW归档页：全部已结束的活动按截止时间倒序排列，含免费 AI 额度、Crypto 空投、"
        "海外银行开户奖励、跨境汇款、免费 VPS 与 eSIM 流量。点进任意一条可看参与门槛、适用地区与"
        "领取步骤；每条都保留独立详情页，当年发出去的链接仍能打开，长期供查档。",
        "Every ended offer on CLMOW, newest deadlines first: free AI credits, crypto airdrops, "
        "bank bonuses, VPS and eSIM data, each with its own detail page.",
    ),
    "archive_h1": ("怀旧小屋·已结束活动", "Nostalgia Corner · Ended offers"),
    "archive_lead": (
        "全部已结束的优惠按截止时间倒序排在下面，共 {n} 条。点进任意一条即可查看完整门槛、适用地区与"
        "替代方案；每条都有独立详情页，当年发出去的链接仍能打开。",
        "Every ended offer below, newest deadline first — {n} in total. Open any entry for its full "
        "requirements, regions and alternatives; each keeps its own detail page, so older links still work.",
    ),
    "archive_count": ("{n} 条已结束的活动", "{n} ended offers"),
    "archive_sort_note": ("按截止 / 归档时间倒序", "Newest endings first"),
    "archive_aria": ("归档列表", "Archive list"),
    "archive_switch_aria": ("查看归档页的英文版", "Read the archive in English"),
    "archive_switch_aria_zh": ("查看归档页的中文版", "Read the archive in Chinese"),
    "archive_home_link": ("回首页看正在进行中的优惠", "Back to live offers on the home page"),
    # 首页归档区底部的「查看全部」链接（/archive/ 上线后不再是一句死说明）
    "archive_see_all": ("查看全部 {n} 条归档 →", "View all {n} archived →"),
    "archive_see_all_aria": ("打开归档页：全部 {n} 条已结束活动",
                             "Open the archive: all {n} ended offers"),
    # 已归档详情页顶部的「替代优惠」模块
    "alt_head": ("该活动已结束，推荐查看同类最新替代优惠",
                 "This offer has ended — check out active alternatives in the same category"),
    "alt_aria": ("同类替代优惠", "Alternative offers in the same category"),
    "dp_deadline_left": ("{d}截止 · 剩{n}天", "Ends {d} · {n} days left"),
    "dp_deadline_only": ("{d}截止", "Ends {d}"),
    "dp_deadline_ended": ("已于{d}结束", "Ended {d}"),
    # 页脚
    "foot_brand": ("CLMOW©{y}", "CLMOW © {y}"),
    "foot_updated": ("更新 {t}", "Updated {t}"),
    "foot_top": ("回到顶部 ↑", "Back to top ↑"),
    # 页脚只加这三个词，不做免责长句（Jun 的偏好：页脚保持紧凑）
    "legal_about": ("关于", "About"),
    "legal_privacy": ("隐私", "Privacy"),
    "legal_disclosure": ("披露", "Disclosure"),
    "legal_aria": ("站点信息", "Site information"),
    # 2026-12-10 站长：页脚法务行加「友链」两个字，排在 Cookie 设置之后、备案号之前
    "links_nav": ("友链", "Links"),
    "legal_updated": ("最后更新 {d}", "Last updated {d}"),
    "legal_nav_aria": ("站点信息页面", "Site information pages"),
    # 页脚 Cookie 设置按钮（点开同意面板）与推广 / 返佣小标
    "cookie_settings": ("Cookie 设置", "Cookie Settings"),
    "cookie_settings_aria": ("打开 Cookie 设置，管理统计与广告同意", "Open Cookie Settings to manage analytics and ads consent"),
    "aff_badge": ("aff", "aff"),
    "aff_badge_full": ("aff 链接", "Affiliate link"),
    "aff_note": (
        "本条目含 aff 链接；通过它注册或下单不会增加你的费用。",
        "This entry contains an affiliate link. Using it costs you nothing extra.",
    ),
}

# 参与门槛：数据里存中文原值（筛选按钮 data-value 也用它），展示时按语言取标签
COST_EN = {
    "真正免费": "Free",
    "免费试用": "Free trial",
    "需要充值": "Deposit req.",
    "需要交易量": "Volume req.",
    "需要邀请条件": "Referral req.",
}

# 类别标签（详情面板徽标 / 搜索索引）
CAT_EN = {
    "ai": ("AI Tools & Credits", "AI tools credits artificial intelligence free tiers"),
    "crypto": ("Crypto Airdrops & Points", "Crypto airdrops points tokens cryptocurrency"),
    "bank": ("Global Banks, Cards & Transfers", "bank card remittance transfer overseas global"),
    "cloud": ("Global VPS, Cloud & Domains", "cloud VPS hosting server credits free domain domains"),
    "esim": ("Global eSIM Guide", "eSIM data plan roaming guide"),
    "software": ("Software & Digital Services", "software digital services student"),
}

# 分类目录页文案：每个分类一份独立标题 / 导语 / meta description（中英各一）。
# 英文元数据只用于 /en/category/<slug>/，不得出现中文（check_en_pages 会扫）。
# desc 就是那一页的 meta description：中文≥120 字、英文≥120 字符，各自独立不靠拼接。
CATEGORY_PAGE: dict[str, dict[str, tuple[str, str]]] = {
    "ai": {
        "h1": ("AI 工具免费额度与优惠大全", "Free AI Credits and AI Tool Deals"),
        "title": ("AI工具免费额度大全：{n}个在架优惠 · CLMOW",
                  "Free AI Credits & Tools: {n} Live Offers | CLMOW"),
        "lead": (
            "AI 工具大全收录 ChatGPT、Gemini、Claude、Cursor、Copilot 等 AI 工具与智能代理的免费额度、学生优惠"
            "和限时折扣，逐条核验后收录，标清实际到手价值、可用地区与截止时间。",
            "AI Tools & Credits collects free tiers, student plans and limited-time discounts for ChatGPT, Gemini, "
            "Claude, Cursor, Copilot and other AI tools and agents — each one verified, with expected value, "
            "region and deadline.",
        ),
        "desc": (
            "AI工具免费额度大全：ChatGPT、Gemini、Claude、Cursor 的免费套餐、学生优惠与限时折扣，"
            "逐条核验并标清到手价值、可用地区与截止时间。",
            "AI Tools & Credits: free tiers, student plans and discounts for ChatGPT, Gemini, Claude, Cursor and "
            "Copilot, each verified with value and deadline.",
        ),
    },
    "bank": {
        # 2026-12-03：bank 定成业务小节（2026-12-04 起 5 节：开户奖励（含券商）/ 钱包与支付 /
        # 跨境汇款 / 积分返现 / 更多），H1、title、lead、desc 里把「券商与投资」「数字钱包」
        # 一起写进去；句式仍是「关键词 + · CLMOW」，不再出现「优惠大全」。
        "h1": ("海外银行开户奖励、券商投资、数字钱包返现与跨境汇款",
               "Bank Bonuses, Brokerage, Digital Wallets and Card Cashback · Transfers"),
        "title": ("海外银行开户奖励大全：{n}个在架优惠 · CLMOW",
                  "Bank Bonuses & Cashback: {n} Live Offers | CLMOW"),
        "lead": (
            "海外银行·U卡·跨境汇款收录开户奖励、券商与投资账户开户礼、数字钱包与虚拟卡（U 卡）返现、"
            "返利平台与信用卡开卡礼，以及 Wise、Remitly、Taptap Send、Sendwave 等汇款通道，"
            "写清入金门槛、留存期与到账时间。",
            "Global Banks, Cards & Transfers collects account bonuses, brokerage and investing bonuses, "
            "digital wallet and virtual-card cashback, cashback portals, credit card sign-up offers and "
            "transfer routes such as Wise, Remitly, Taptap Send and Sendwave — with deposit thresholds, "
            "holding periods and payout timing.",
        ),
        "desc": (
            "海外银行开户奖励与U卡返现：Wise、Remitly 等跨境汇款首笔优惠，写清入金门槛、留存期与到账时间，"
            "并注明需要的区服身份与税号。",
            "Global Banks, Cards & Transfers: account bonuses, brokerage bonuses, digital wallet and card "
            "cashback, cashback portals and credit card offers, plus transfer deals — with deposit thresholds "
            "and payout timing for each region.",
        ),
    },
    "crypto": {
        "h1": ("Crypto 空投、交易所新人奖励与积分计划大全",
               "Crypto Airdrops, Exchange Bonuses and Points Programs"),
        "title": ("Crypto 空投与交易所新人奖励大全：任务空投、积分计划、交易赛 · CLMOW",
                  "Crypto airdrops, exchange bonuses and points | CLMOW"),
        "lead": (
            "Crypto 空投与积分收录交易所新人奖励、任务空投与积分计划，含 KYC 门槛、交易量要求与代币解锁规则；"
            "奖励多为返佣券或代币，到手金额不等于现金。",
            "Crypto Airdrops & Points collects exchange sign-up rewards, quest airdrops and points programs, "
            "with KYC steps, volume requirements and token unlock rules — most payouts arrive as fee vouchers "
            "or tokens, not cash.",
        ),
        "desc": (
            "Crypto空投与交易所新人奖励：任务空投、积分计划，标出 KYC 门槛、交易量与可提现条件；奖励多为代币，"
            "不等于现金。",
            "Crypto Airdrops & Points: exchange sign-up rewards, quest airdrops and points programs, with KYC "
            "steps, volume requirements and what can be withdrawn.",
        ),
    },
    "cloud": {
        "h1": ("免费 VPS、永久免费云服务器与免费域名优惠大全",
               "Free VPS, Always-Free Cloud and Domain Deals"),
        "title": ("免费VPS、云服务与免费域名：{n}个在架优惠 · CLMOW",
                  "Free VPS & Cloud Credits ({my}): {n} Offers | CLMOW"),
        "lead": (
            "全球 VPS · 云 · 域名收录永久免费实例、新人体验金、VPS 与主机折扣、二手转让、免费域名与 DNS，覆盖 Oracle、"
            "AWS、GCP、Azure、Hetzner、Cloudflare、Cloudflare Registrar、Namecheap 等主流云、主机与域名商，"
            "写清配额、续费、到期与回收规则。",
            "Global VPS, Cloud & Domains collects always-free instances, trial credits, free domains and starter "
            "site bundles, VPS and hosting deals and second-hand transfers from Oracle, AWS, GCP, Azure, Hetzner, Cloudflare, "
            "Namecheap and more — with quotas, renewal, expiry and reclamation rules spelled out.",
        ),
        "desc": (
            "免费VPS与云服务：永久免费实例、新人体验金、免费域名，覆盖 Oracle、AWS、GCP、Azure、Hetzner，"
            "写清配额、续费与回收规则。",
            "Free VPS, cloud and domain deals: always-free instances, trial credits, free domains and hosting "
            "from Oracle, AWS, GCP, Azure, Hetzner and Cloudflare.",
        ),
    },
    "esim": {
        "h1": ("免费 eSIM 流量与首单折扣大全",
               "Free eSIM Data and First-Order Discounts"),
        "title": ("免费eSIM流量与首单折扣：{n}个在架优惠 · CLMOW",
                  "Free eSIM Data & Trials: {n} Live Offers | CLMOW"),
        "lead": (
            "全球 eSIM 指南收录免费试用流量与首单折扣，覆盖 Airalo、Holafly、Nomad、Saily、Ubigi 等，"
            "逐条标出可用国家或地区、流量额度与注册限制。",
            "Global eSIM Guide collects free trial data and first-order discounts from Airalo, Holafly, Nomad, "
            "Saily, Ubigi and others, each labelled with usable countries, data allowance and sign-up limits.",
        ),
        "desc": (
            "免费eSIM流量与首单折扣：Airalo、Holafly、Nomad、Saily 等，逐条标出可用国家、流量额度与注册限制，"
            "多数要新用户身份。",
            "Global eSIM Guide: free trial data and first-order discounts from Airalo, Holafly, Nomad, Saily and "
            "Ubigi, with usable countries and sign-up limits.",
        ),
    },
    "software": {
        "h1": ("学生免费软件、开发者礼包与订阅折扣大全",
               "Student Software, Developer Packs and Subscription Deals"),
        "title": ("学生免费软件与开发者礼包：{n}个在架优惠 · CLMOW",
                  "Student Software & Dev Packs: {n} Live Offers | CLMOW"),
        "lead": (
            "软件与数字服务收录学生免费计划、开发者礼包、订阅折扣与其他数字服务优惠，覆盖 JetBrains、"
            "Notion、Figma、GitHub 等常用工具，写清资格审核与续期方式。",
            "Software & Digital Services collects student plans, developer packs, subscription deals "
            "and other digital services from JetBrains, Notion, Figma, GitHub and more, with eligibility checks "
            "and renewal rules.",
        ),
        "desc": (
            "学生免费软件与开发者礼包：JetBrains、Notion、Figma、GitHub，写清资格审核与续期方式，"
            "商业授权与团队席位另作标注。",
            "Software & Digital Services: student plans, developer packs and subscription discounts for JetBrains, "
            "Notion, Figma, GitHub and more, with renewal rules.",
        ),
    },
}

# ---------------------------------- 分类页 H2 子主题分区 + 底部 FAQ（2026-12-01 增量 SEO）
# 为什么要加：6 个分类页原来只有一块扁平 <ul class="cat-list">，H1 是品类名，底部没有问答，
# 「学生免费」「免绑卡」「无 SSN」「永久免费实例」「黑五主机」这类长尾词在整个页面上
# 没有一个落点。现在：列表按子主题拆成 H2 小节（卡片还是同一个 a.cat-card，样式未动），
# 底部补 4 条该分类专属 FAQ（同时输出 FAQPage 结构化数据）与「最近收录」。
#
# 结构约定：顺序即渲染顺序；一条优惠只进第一个命中的小节，没命中的落到 "more"；
# key 与 build_site.py 的 SECT_RULES 一一对应（free/ending/deposit/euicc 用数据字段判定）。
CAT_SECTIONS: dict[str, list[dict[str, object]]] = {
    "ai": [
        # 2026-12-04 Jun 定稿重分节：学生与科研 / 免费 GPU / AI 编程与建站工具 / 模型 API 与 Token /
        # AI 应用与会员权益 / 更多。判定只看标题与品牌（build_site.ai_section，学生→GPU→编程→API→应用兜底）；
        # 原 free（免费额度）与 deposit（需要充值）两节删除，锚点 #sec-free / #sec-deposit 站内无链接。
        # 「更多」只挂指南文章（CAT_GUIDE_SLUGS），不收优惠条目。
        {
            "key": "student",
            "h2": ("学生与科研计划：校园认证与研究者额度", "Student and research programs"),
            "lead": (
                "凭学校邮箱、在读证明或科研身份可领的 AI 订阅与额度；认证有效期与毕业后是否失效写在每张卡片里。",
                "AI subscriptions and credits you can claim with a school email, proof of enrolment or a research "
                "role; how long verification lasts and what happens after graduation is on each card.",
            ),
        },
        # 2026-12-04 Zov：免费 GPU 算力从云分类挪来（Kaggle / Colab / Modal / Lightning / 魔搭 / HF ZeroGPU）。
        {
            "key": "gpu",
            "h2": ("免费 GPU 算力：Notebook 配额与云端显卡", "Free GPU compute: notebooks and cloud GPUs"),
            "lead": (
                "免费可用的云端显卡：Notebook 周配额、每月算力额度与共享 GPU，留意排队、单次时长与是否绑卡。",
                "Free cloud GPUs — weekly notebook quotas, monthly compute credits and shared GPUs; mind queues, "
                "session limits and card requirements.",
            ),
        },
        {
            "key": "coding",
            "h2": ("AI 编程与建站工具：编码助手、代理与零代码建站", "AI coding and app builders"),
            "lead": (
                "AI 编程助手、编码代理与建站平台的免费档、试用和额度，适合先在自己的项目里跑一遍，再决定要不要订阅；"
                "学生版放在上面的「学生与科研」。",
                "Free tiers, trials and credits for AI coding assistants, coding agents and app builders — try "
                "them on your own project before subscribing; student editions sit under Students above.",
            ),
        },
        {
            "key": "api",
            "h2": ("模型 API 与 Token 额度", "Model APIs and token credits"),
            "lead": (
                "注册就送或限时 $0 调用的大模型、语音与搜索 API 额度，以及订阅附赠的 API 额度；"
                "卡片上标明是否需要绑卡、会不会转按量计费。",
                "Free or time-limited $0 credits for model, speech and search APIs, plus API credits bundled with "
                "subscriptions; each card notes whether a card is required and whether usage rolls into billing.",
            ),
        },
        {
            "key": "apps",
            "h2": ("AI 应用与会员权益：个人代理、创作工具与捆绑会员", "AI apps and plan perks"),
            "lead": (
                "面向个人的 AI 应用、代理与会员：免费档、试用，以及随订阅、设备或手机套餐附送的权益；"
                "要付费或要邀请的，卡片上会标出门槛。",
                "AI apps, agents and memberships for individuals — free tiers, trials and perks bundled with "
                "subscriptions, devices or phone plans; anything that needs payment or an invite is flagged on the card.",
            ),
        },
        {
            "key": "more",
            "h2": ("更多：指南与归档", "More: guides and archive"),
            "lead": (
                "免费 AI 额度的长期指南；已结束的活动在归档里可随时回查。",
                "Evergreen guides on free AI credits; ended deals live in the archive.",
            ),
        },
    ],
    "esim": [
        # 2026-12-04 Jun 定稿重分节：免费流量 / 长期保号 / 会员与折扣 / 按目的地 / 更多。
        # 撤掉 china（大陆可用，绿色标注仍挂在卡片上）与 euicc（写卡兼容，实测仍写在卡片里）两节；
        # 新增 keep（长期保号，锚点 #sec-keep）；deposit 改作「会员赠送与首单折扣」（锚点不变）；
        # destinations 改作「按目的地：当地运营商套餐」。判定见 build_site.esim_section。
        {
            "key": "free",
            "h2": ("免费试用流量：0 元领卡", "Free trial data: zero-cost eSIMs"),
            "lead": (
                "新用户注册就能领的免费流量，多数不需要当场充值；留意是否需要绑定支付方式、是否需要首单消费。",
                "Trial data you can claim as a new user, usually without paying up front — watch for a required "
                "payment method or a first purchase.",
            ),
        },
        {
            "key": "keep",
            "h2": ("长期保号：低月租号码卡与带号 eSIM", "Keep a number: low-cost SIMs and eSIMs with a number"),
            "lead": (
                "0 月租或每年几十元就能留住的真实号码：预付保号卡与带号码的 eSIM，写清保号动作、收短信是否收费与实名要求。",
                "Real numbers you can keep for little or nothing a year — prepaid SIMs and eSIMs that come with a "
                "number, with the keep-alive action, SMS charges and ID checks spelled out.",
            ),
        },
        {
            "key": "deposit",
            "h2": ("会员赠送与首单折扣：联名 eSIM、首单码与邀请", "Member perks and first-order discounts"),
            "lead": (
                "随机票、会员等级、银行卡或保单附赠的 eSIM，以及旅行 eSIM 的首单码和邀请码；先确认自己是否符合资格。",
                "eSIMs bundled with flights, loyalty tiers, bank cards or insurance, plus first-order and referral "
                "codes for travel eSIMs — check you qualify first.",
            ),
        },
        {
            "key": "destinations",
            "h2": ("按目的地：当地运营商套餐", "By destination: local carrier plans"),
            "lead": (
                "各地运营商自家的套餐、转网礼与充值赠送，多数要求当地身份或住址；卡片角标就是适用地区。",
                "Local carriers' own plans, switching bonuses and top-up gifts, most of which need a local ID or "
                "address; the tag on each card shows where it applies.",
            ),
        },
        {
            "key": "more",
            "h2": ("更多：指南与归档", "More: guides and archive"),
            "lead": (
                "免费 eSIM 与返现的长期指南；已结束的活动在归档里可随时回查。",
                "Evergreen guides on free eSIMs and cashback; ended deals live in the archive.",
            ),
        },
    ],
    "bank": [
        # 2026-12-04 重分节：5 节（开户奖励 / 钱包与支付 / 跨境汇款 / 积分返现 / 更多）。
        # 原「券商与投资」并进开户奖励（锚点 #sec-brokerage 删除）；「更多」只挂指南文章
        # （CAT_GUIDE_SLUGS），优惠条目一律归进前 4 节，判不准的用 SECT_PIN 点名。
        {
            "key": "signup",
            "h2": ("开户奖励（Checking / Savings / 券商）", "Account sign-up bonuses"),
            "lead": (
                "开美国或其他地区银行账户拿的现金或礼券奖励，少数是新户加息、免月费；券商开户送股或送现金也在这里。"
                "多数要求入金一笔、留存 60–90 天并完成若干笔刷卡，券商另看持仓留存期；"
                "卡片上的金额是按最低门槛估算的到手值。",
                "Cash or gift-card bonuses for opening a US or overseas bank account, plus a few new-customer rate "
                "boosts and fee waivers; free shares or cash for opening a brokerage account sit here too. Most "
                "require a deposit, a 60–90 day balance and a few card transactions, and brokers add a holding "
                "period — the amount shown is the realistic payout.",
            ),
        },
        {
            # 2026-12-03 Zov：第 3 节从「虚拟卡与 U 卡返现」扩成「数字钱包与支付」，
            # 把数字钱包 / BNPL / 移动支付（PayPal、Klarna、Clearpay、Satispay、手机八达通）
            # 和原来的 U 卡、虚拟卡放在同一节；key 仍叫 ucard，锚点 #sec-ucard 不变。
            "key": "ucard",
            "h2": ("数字钱包与支付（U 卡 / 虚拟卡 / 先买后付）", "Digital wallets, virtual cards and payments"),
            "lead": (
                "U 卡、虚拟卡与数字钱包的返现、免手续费与开卡礼，含先买后付与移动支付的新客奖励，"
                "以及是否需要当地身份与实名要求。",
                "Cashback, fee waivers and opening gifts on virtual cards, digital wallets, buy-now-pay-later "
                "and mobile payments, with their identity and verification requirements.",
            ),
        },
        {
            "key": "remit",
            # 2026-12-03 Zov：去掉「与邀请奖励」——这一节讲的是汇款通道本身
            # （首笔免费、汇率、到账时间），不再用 referral 当标题。
            "h2": ("跨境汇款与转账（Wise / Remitly / Sendwave）", "Cross-border transfers"),
            "lead": (
                "首笔免手续费、汇率与到账时间的差别；注意汇款金额下限、到账时间与地区限制。",
                "First-transfer fee waivers, exchange rates and delivery times — mind the amount minimum, "
                "payout time and regional limits.",
            ),
        },
        {
            "key": "cashback",
            "h2": ("积分返现与信用卡奖励", "Points, cashback and credit card rewards"),
            "lead": (
                "以信用卡为主：开卡礼刷满消费门槛换现金、积分或里程，以及持卡消费返现（含境外消费返现活动）；"
                "也收 Quidco 这类返利网的新会员奖励和推荐奖励。到账方式与年费写在每条卡片里。",
                "Mostly credit cards: sign-up bonuses paid in cash, points or miles once you hit the spend, plus "
                "cashback on everyday and overseas card spending; also new-member bonuses from cashback sites "
                "such as Quidco, and referral rewards. Payout method and annual fee sit on each card.",
            ),
        },
        {
            "key": "more",
            "h2": ("更多：指南与归档", "More: guides and archive"),
            "lead": (
                "开户、汇款与返现的长期指南；已结束的优惠见归档。",
                "Evergreen guides on accounts, transfers and cashback; ended deals live in the archive.",
            ),
        },
    ],
    "cloud": [
        # 2026-12-04 Zov 重分节：只按业务 6 节（永久免费 / 体验金与试用 / VPS 折扣 / VPS 二手 /
        # 免费域名与 DNS / 更多）；免费 GPU 条目整体挪到 AI 分类的「免费 GPU 算力」。
        # 「更多」留给指南文章（CAT_GUIDE_SLUGS），优惠条目一律归进前 5 节。
        {
            "key": "always",
            "h2": ("长期免费套餐：云资源、容器与虚拟主机", "Long-term free tiers: cloud, containers and hosting"),
            "lead": (
                "不设期限的免费额度：Oracle、Cloudflare 与各家免费容器、面板机、虚拟主机，写清配额、闲置回收与是否绑卡。",
                "Free tiers with no end date — Oracle, Cloudflare and free containers, panels and web hosting, "
                "with quotas, idle reclamation and card rules spelled out.",
            ),
        },
        {
            "key": "credits",
            "h2": ("新客体验金与试用", "New-account credits and trials"),
            "lead": (
                "注册送的美元额度与限时免费期（Google Cloud、Azure、Vultr 等），注意有效期与是否需绑卡验证。",
                "Sign-up credits and time-limited free periods (Google Cloud, Azure, Vultr and more) — mind the "
                "validity window and card verification.",
            ),
        },
        {
            "key": "hosting",
            "h2": ("VPS 与主机折扣", "VPS and hosting deals"),
            "lead": (
                "商家 VPS、独服与虚拟主机的年付特价与折扣码，按机房、线路与续费价对比，别只看首年价。",
                "Merchant VPS, dedicated and web hosting discounts and promo codes, compared by location, route "
                "and renewal price — not just the first-year figure.",
            ),
        },
        {
            "key": "resale",
            "h2": ("VPS 二手转让", "Second-hand VPS transfers"),
            "lead": (
                "社区卖家转让的在用 VPS：按剩余价值与续费价核算，交易走平台中介，留意改邮、push 费与商家清退风险。",
                "In-use VPS resold by community members — check remaining value and renewal price, use an "
                "escrow, and mind email-change, push fees and provider termination risk.",
            ),
        },
        {
            "key": "domain",
            "h2": ("免费域名与 DNS", "Free domains and DNS"),
            "lead": (
                "免费或首年低价域名、可接 Cloudflare 的二级域与免费 DNS / DDNS 托管；先看续费价与能否转出。",
                "Free or cheap first-year domains, Cloudflare-ready subdomains and free DNS / DDNS hosting — "
                "check renewal price and transfer rules first.",
            ),
        },
        {
            "key": "more",
            "h2": ("更多：指南与归档", "More: guides and archive"),
            "lead": (
                "云与主机的长期指南；已结束的活动在归档里可随时回查。",
                "Evergreen guides on cloud and hosting; ended deals live in the archive.",
            ),
        },
    ],
    "crypto": [
        # 2026-12-04 重分节：交易所奖励 / 限时活动 / 空投积分 / U 卡 / 更多（U 卡当天从空投节拆出）。
        # 判定只看标题与品牌（build_site.crypto_section）；「更多」只挂指南文章，不收优惠条目。
        {
            "key": "exchange",
            "h2": ("交易所新人奖励", "Exchange sign-up rewards"),
            "lead": (
                "注册、KYC、入金或完成一笔交易后发的手续费券、USDT 券或代币，写清 KYC 等级、交易量门槛与可提现条件。",
                "Fee vouchers, USDT vouchers or tokens for signing up, passing KYC, depositing or trading once, "
                "with KYC level, volume thresholds and withdrawal rules stated.",
            ),
        },
        {
            "key": "trading",
            "h2": ("限时活动：交易赛、黑客松与悬赏", "Limited-time contests, hackathons and bounties"),
            "lead": (
                "模拟盘交易赛、链上黑客松、代理比赛与开发悬赏：多数免费参加，但奖金集中在头部，"
                "写清是否要钱包、KYC、发奖币种与参与成本。",
                "Paper-trading contests, on-chain hackathons, agent competitions and dev bounties — most are free "
                "to enter, but prizes concentrate at the top; wallet, KYC, payout token and entry cost are stated.",
            ),
        },
        {
            "key": "airdrop",
            "h2": ("空投、积分与免费算力", "Airdrops, points and free mining"),
            "lead": (
                "积分计划、空投与免费试挖：写清是否要持币、交互或绑卡，以及积分怎么兑换；"
                "云挖矿与算力的产量随全网难度和币价浮动，卡片上的估值不是保底收益。",
                "Points programs, airdrops and free trial mining, with whether you must hold tokens, interact "
                "or add a card, and how points convert — cloud-mining output moves with network difficulty and "
                "coin price, so the estimate on each card is not a guaranteed return.",
            ),
        },
        {
            # 2026-12-04 从「空投、积分与 U 卡」拆出（锚点 #sec-airdrop 留给空投积分）。
            "key": "cards",
            "h2": ("U 卡与用币消费", "Crypto cards and spending with crypto"),
            "lead": (
                "加密 U 卡的消费返现与开卡条件，以及用币买礼品卡的折扣；返现币种、月度上限与支持地区写在每张卡片里。",
                "Cashback and eligibility on crypto cards, plus discounts on gift cards bought with crypto; payout "
                "token, monthly caps and supported countries sit on each card.",
            ),
        },
        {
            "key": "more",
            "h2": ("更多：指南与归档", "More: guides and archive"),
            "lead": (
                "本区的长期指南与说明；已结束的活动在归档里可随时回查。",
                "Evergreen guides for this section; ended deals live in the archive.",
            ),
        },
    ],
    "software": [
        # 2026-12-04 Jun 定稿重分节：学生计划 / 开发者礼包 / 订阅折扣 / skill与开源 / 免费与限免 / 更多。
        # 判定见 build_site.software_section（学生→开发者→订阅→Skill 与开源→免费）；新增 oss（锚点 #sec-oss）。
        # 「更多」只挂指南文章，软件区暂无指南，0 条时只留 FAQ 与最近收录。
        {
            "key": "student",
            "h2": ("学生与教育计划：校园认证与青年会员", "Student and education plans"),
            "lead": (
                "凭校园邮箱、学籍证明或年龄资格免费或半价拿到的软件与会员（JetBrains、GitHub、Notion、Amazon Prime 等），"
                "含认证渠道、续期频率与毕业后的价格。",
                "Software and memberships that are free or half price with a campus email, proof of enrolment or an "
                "age check (JetBrains, GitHub, Notion, Amazon Prime and more), with how verification, renewal and "
                "post-graduation pricing work.",
            ),
        },
        {
            "key": "developer",
            "h2": ("开发者与初创礼包：免费 API 与平台额度", "Developer and startup packs"),
            "lead": (
                "开发者计划、初创扶持与免费 API 额度：看清配额、是否绑卡，以及初创计划对成立年限与融资额的要求。",
                "Developer programs, startup packages and free API quotas — check the limits, whether a card is "
                "required and the age and funding caps on startup programs.",
            ),
        },
        {
            "key": "subscription",
            "h2": ("订阅折扣与会员优惠", "Subscription discounts and memberships"),
            "lead": (
                "订阅优惠码、返利网返现与会员赠送，标出续费价与取消窗口，避免第二年按原价续订。",
                "Promo codes, cashback-site offers and membership perks, with renewal pricing and cancellation "
                "windows so the second year does not renew at full price.",
            ),
        },
        {
            "key": "oss",
            "h2": ("Skill 与开源软件：Agent Skills、提示词库与 GitHub 开源", "Agent skills and open-source software"),
            "lead": (
                "写明开源许可证的软件，以及给 AI 编码代理用的 Skill、提示词库与案例库；卡片上标出许可证、Stars 与自部署要求。",
                "Software with a stated open-source licence, plus skills, prompt libraries and use-case collections "
                "for AI coding agents; each card notes the licence, stars and self-hosting needs.",
            ),
        },
        {
            "key": "free",
            "h2": ("免费软件与限时免费", "Free software and limited-time giveaways"),
            "lead": (
                "不用付钱的闭源软件与工具，以及限时免费、圣诞日历这类赠品；写清功能限制、商用许可与领取截止。",
                "Closed-source software and tools that cost nothing, plus limited-time giveaways and advent "
                "calendars, with feature limits, commercial-use terms and claim deadlines.",
            ),
        },
        {
            "key": "more",
            "h2": ("更多：指南与归档", "More: guides and archive"),
            "lead": (
                "本区的长期指南与说明；已结束的活动在归档里可随时回查。",
                "Evergreen guides for this section; ended deals live in the archive.",
            ),
        },
    ],
}

# 底部 FAQ：每个分类 4 条，都是该分类真正会被问到的长尾问题（不是通用模板），
# 同时作为 FAQPage 结构化数据输出（Google / 智能摘要都可能直接引用）。
# 写的是官方口径与实操经验，不承诺结果；涉及税务、风控的条目明确写「按官方条款」或「不构成建议」。
CAT_FAQ: dict[str, list[dict[str, tuple[str, str]]]] = {
    "ai": [
        {
            "q": ("免费 AI 额度会自动扣费吗？", "Will free AI credits charge my card automatically?"),
            "a": (
                "注册赠送的额度本身不收费，但不少平台在领取弹窗里默认勾选「用完转按量付费」，不手动取消的话，"
                "额度用尽后就会从绑定的卡上扣钱。本站每条都会写清这个勾选默认开还是关、在哪里取消；"
                "拿不准就先不绑卡，用完再换一家。",
                "The sign-up credits themselves are free, but many platforms tick “switch to pay-as-you-go when "
                "credits run out” by default — if you do not untick it, the card on file gets charged once the "
                "credits are gone. Each card notes whether that box is on and where to turn it off.",
            ),
        },
        {
            "q": ("学生优惠怎么认证，需要准备什么？", "How is a student discount verified?"),
            "a": (
                "常见三条路：学校邮箱（.edu / .edu.cn）收验证信、上传学生证或在读证明、走 SheerID 这类第三方审核"
                "（可能还要课程表截图）。认证一般一年有效，毕业或邮箱失效后权益会被收回，续期时重新认证一次即可。",
                "Usually one of three ways: a school email (.edu / .edu.cn), a student card or enrolment letter, or "
                "a third-party check such as SheerID that may ask for a timetable screenshot. Verification lasts "
                "about a year and lapses after graduation, at which point you simply re-verify.",
            ),
        },
        {
            "q": ("同一个工具可以重复注册领多次额度吗？", "Can I register twice to claim credits again?"),
            "a": (
                "多数平台按手机号、设备指纹或支付方式限制一人一号，重复注册容易被判定滥用，已领额度一起收回。"
                "这条信息我们写在卡片的「参与条件」和「风险」里；没写的地方按官方条款理解，别赌风控。",
                "Most platforms limit one account per person by phone number, device fingerprint or payment method. "
                "Duplicate sign-ups are commonly treated as abuse and the credits are clawed back — our cards "
                "state this under requirements and risks.",
            ),
        },
        {
            "q": ("免费额度的有效期一般是多久？", "How long do free credits last?"),
            "a": (
                "常见 30 天、90 天、领取后 N 天，也有按自然月重置的。过期未用完不会顺延，部分平台的额度还会"
                "随账号闲置被清零；卡片上的「开始及截止时间」就是官方给的期限。",
                "Commonly 30 days, 90 days or N days from claiming, sometimes reset monthly. Unused credits do not "
                "roll over, and some platforms wipe them when the account goes idle — the period shown on each "
                "card is the official one.",
            ),
        },
    ],
    "esim": [
        {
            "q": ("免费 eSIM 流量要绑卡吗？", "Do free eSIM plans need a card?"),
            "a": (
                "看平台：一部分完全不需要支付方式，只用邮箱注册就能领；另一部分要求在结账页填卡，但把首单价格"
                "设成 0。绑卡的注意试用结束后是否自动续费，不想续就提前在后台取消自动续订。",
                "It depends: some need only an email, others ask for a card at checkout with the first order "
                "priced at zero. If you did enter a card, check whether the trial auto-renews and cancel it in "
                "your account before the trial ends.",
            ),
        },
        {
            "q": ("eSIM 能在中国大陆用吗？", "Do these eSIMs work in mainland China?"),
            "a": (
                "能不能用取决于这张卡覆盖的国家清单和落地网络：标注「中国大陆」的可以直连，只有「亚洲 / 全球」"
                "套餐的通常漫游到境内运营商并限速或加价。卡片里「适用地区」写的是官方覆盖清单。",
                "It depends on the coverage list and the network it lands on: plans that list mainland China "
                "connect directly, while Asia/global plans usually roam onto a local carrier with throttling or a "
                "surcharge. The regions field on each card mirrors the official coverage list.",
            ),
        },
        {
            "q": ("手机不支持 eSIM 怎么办？", "What if my phone does not support eSIM?"),
            "a": (
                "可以买一张实体 eUICC 卡（可写卡），把 eSIM 配置文件写进去插到普通卡槽；但并非所有运营商都允许，"
                "标注「会被拒」或「需 EID 白名单」的写进去也会激活失败，先看卡片里的兼容性一栏。",
                "You can use a physical eUICC card and write the profile onto it, but not every operator allows "
                "this: profiles marked blocked or requiring an EID whitelist will fail to activate. Check the "
                "compatibility line on each card first.",
            ),
        },
        {
            "q": ("免费流量用完会自动扣费吗？", "Will I be charged when the free data runs out?"),
            "a": (
                "按量套餐用完后多数会直接断网或降速，不会扣钱；预付费套餐余额不足就停卡。只有绑了「自动续订」"
                "或后付费账户的才会继续计费，取消路径写在卡片的风险一栏。",
                "Most pay-as-you-go plans simply stop or throttle; prepaid plans stop when the balance runs out. "
                "Only auto-renew subscriptions or postpaid accounts keep charging, and the cancellation path is "
                "noted under risks.",
            ),
        },
    ],
    "bank": [
        {
            "q": ("没有美国 SSN 能开这些账户吗？", "Can I open these accounts without a US SSN?"),
            "a": (
                "能，但要挑：标注「无 SSN / 无需 ITIN」的可以用护照加地址证明开，其余多数要求 SSN 或 ITIN。"
                "「参与条件」一栏写了具体要什么；别拿别人的 SSN 去试，风控查出来账户会被冻结。",
                "Yes, but only the ones marked as needing no SSN or ITIN — those open with a passport and proof "
                "of address. Everything else requires a SSN or ITIN. Never use someone else's SSN: risk checks "
                "freeze the account.",
            ),
        },
        {
            "q": ("开户奖励要交税吗？", "Are sign-up bonuses taxable?"),
            "a": (
                "美国银行的开户奖励通常按利息（1099-INT）申报，非居民一般填 W-8BEN 并按美国预扣税处理；"
                "具体以银行表单与你所在地区的税务规定为准，卡片里写的是官方口径，不构成税务建议。",
                "US banks usually report account bonuses as interest (form 1099-INT); non-residents typically "
                "file W-8BEN and face US withholding. Follow the bank's forms and your own jurisdiction's rules — "
                "our notes are the official terms, not tax advice.",
            ),
        },
        {
            "q": ("奖励什么时候到账，会被追回吗？", "When is the bonus paid, and can it be clawed back?"),
            "a": (
                "多数在达标后 30–90 天入账；早期关户、留存期不足或没完成刷卡次数会被 clawback 收回。"
                "倒推时间：截止日 + 达标周期 + 到账周期，别在最后一周才开户。",
                "Usually 30–90 days after you qualify. Closing early, dropping below the balance or missing the "
                "required transactions triggers a clawback. Add the qualifying period and payout period to the "
                "deadline before you start.",
            ),
        },
        {
            "q": ("汇款类优惠能叠加吗？", "Can remittance offers be stacked?"),
            "a": (
                "同一笔汇款一般只能用一次优惠码；但「新用户首笔免费」和「邀请返现」在部分平台可以叠加。"
                "卡片里写了能不能叠加、以及奖励由哪一方出。",
                "Usually one promo code per transfer, though a first-transfer waiver and a referral reward do "
                "stack on some platforms. Each card says whether it stacks and who funds the reward.",
            ),
        },
    ],
    "cloud": [
        {
            "q": ("永久免费实例真的不会扣费吗？", "Are always-free instances really free?"),
            "a": (
                "不绑卡的计划不会扣费，但资源有配额（CPU、内存、流量）；绑卡验证的计划在超出限额后按量计费。"
                "我们标注了是否绑卡、配额多少、闲置多久回收，长期跑服务建议先设预算告警。",
                "Plans that need no card cannot charge you, but they come with quotas (CPU, memory, traffic). "
                "Plans that verify a card bill you for anything above the allowance — set a budget alert if you "
                "run a service on one.",
            ),
        },
        {
            "q": ("体验金到期没用完怎么办？", "What happens to unused trial credits?"),
            "a": (
                "过期即作废，不能结转也不能提现；多数还要在有效期内产生一笔消费才会激活后续额度。"
                "按官方有效期倒排使用计划最稳。",
                "They expire and cannot be carried over or withdrawn; many programs also require a billed usage "
                "before later credits unlock. Plan backwards from the expiry date.",
            ),
        },
        {
            "q": ("促销价的 VPS 续费会涨价吗？", "Will promo VPS prices rise at renewal?"),
            "a": (
                "会，很多「首年 $X」只锁第一年，续费按原价。卡片里同时写了首年价和续费价，"
                "按「三年总价 ÷ 36」比较更接近真实成本。",
                "Often yes: many “first year $X” offers only lock year one. Our cards list both the first-year "
                "and renewal prices — compare three-year total divided by 36 for the real cost.",
            ),
        },
        {
            "q": ("免费域名有什么坑？", "What is the catch with free domains?"),
            "a": (
                "免费域名常见限制是：只给二级域名、不能转出、注册商保留收回权，部分还要求挂广告或年检续期。"
                "要长期用的主站别押在免费域名上。",
                "Typical limits: subdomain only, no transfer out, the registrar may reclaim it, and some require "
                "ads or annual re-verification. Do not build a long-term main site on a free domain.",
            ),
        },
    ],
    "crypto": [
        {
            "q": ("交易所新人奖励能直接提现吗？", "Can exchange sign-up rewards be withdrawn?"),
            "a": (
                "多数是返佣券、体验金或需要完成交易量才解锁的代币，不是现金。卡片里的「实际价值」写的是"
                "可预期到手金额，宣传页写的上限只作参考。",
                "Mostly they arrive as fee vouchers, trial funds or tokens that unlock only after a volume "
                "target — not cash. The expected value on our cards is the realistic outcome; headline figures "
                "are just that.",
            ),
        },
        {
            "q": ("空投积分一定换得到代币吗？", "Do points always convert to tokens?"),
            "a": (
                "不一定。积分计划要等官方公布兑换比例与快照时间，项目方也可能改规则或延期。"
                "按投入的时间与 gas 成本评估，把它当彩票而不是收入。",
                "No. The conversion ratio and snapshot date come from the project, which may also change the "
                "rules or postpone. Weigh the time and gas you spend — treat it as a lottery ticket, not income.",
            ),
        },
        {
            "q": ("参加交易赛要自己出钱吗？", "Do trading competitions cost real money?"),
            "a": (
                "模拟盘比赛不需要真钱，只报名拿虚拟资金；真实交易赛要自己交易，亏损自理，奖金多为返佣券。"
                "卡片里写清了是模拟盘还是真金。",
                "Paper-trading contests need no real money — you sign up and trade virtual funds. Live contests "
                "use your own money, losses included, and usually pay in fee vouchers. Each card marks which "
                "kind it is.",
            ),
        },
        {
            "q": ("KYC 会不会泄露信息？", "Is KYC risky for my data?"),
            "a": (
                "正规交易所的 KYC 走第三方（如 Sumsub），资料只提交给平台；别把证件照片发给任何「代办」或"
                "群里的客服。地区限制严格的平台还会抽查居住证明。",
                "Licensed exchanges run KYC through providers such as Sumsub and only the platform receives the "
                "documents. Never send ID photos to “agents” or self-appointed support accounts; strict platforms "
                "also spot-check proof of residence.",
            ),
        },
    ],
    "software": [
        {
            "q": ("学生包毕业后还能用吗？", "Do student plans survive graduation?"),
            "a": (
                "认证通常一年一审，毕业后校园邮箱失效就续不上；已下载的永久授权（如 JetBrains 学生 License）"
                "仍可用，但升级与续订要转商业授权。",
                "Verification is re-checked roughly yearly, so it lapses when the campus email does. Perpetual "
                "licences you already hold (such as the JetBrains student licence) keep working, but upgrades and "
                "renewals need a commercial licence.",
            ),
        },
        {
            "q": ("免费的开发工具可以商用吗？", "Can free developer tools be used commercially?"),
            "a": (
                "看 License：个人版 / 社区版一般允许商用但有功能或人数限制；学生包与开源赞助得到的授权"
                "多数禁止商业使用，团队用要买商业席位。",
                "Read the licence: personal and community editions usually allow commercial use with feature or "
                "seat limits, while student and open-source grants often do not — a team needs commercial seats.",
            ),
        },
        {
            "q": ("促销折扣续费会恢复原价吗？", "Will promo discounts renew at full price?"),
            "a": (
                "多数会。订阅类优惠通常只作用于首年或首个计费周期，续费按标价；下单前在结账页确认续费价格，"
                "必要时到期前取消。",
                "Usually yes. Subscription discounts generally apply to the first year or billing cycle only. "
                "Check the renewal price at checkout and cancel before it ends if it no longer suits you.",
            ),
        },
        {
            "q": ("需要绑卡才能领的免费额度怎么取消？", "How do I cancel a free plan that needed a card?"),
            "a": (
                "先确认平台是否默认开启自动续订，领取后在账号设置的 Billing 里关掉；取消不影响已经领取的额度，"
                "只影响到期后的自动扣费。",
                "Check whether auto-renew is on by default, then turn it off under the account's billing settings. "
                "Cancelling does not take back the allowance you already claimed, only the future charge.",
            ),
        },
    ],
}

# ---------------------------------- 常青指南页：2026 免费 eSIM 盘点（/guides/free-esim-trials/）
# 2026-12-03 Zov 拍板：标题带年份、URL 不带年份（常青）；内容全部以 data/deals.json
# 的在效条目为准，每家都直链 /d/<id>/ 详情页，改数据时这里的事实要一起回核。
# 每条只写「核心额度 + 真实门槛/代价」，不抄第三方旧口径；三处提醒见 caveats。
# （原在字典内）分类页「更多...」顶部的入口卡文案（2026-12-03）：内容跟着指南走，卡片不另写一份。

# ---------------------------------------------------------------- 常青指南页：Wise Wisetag（2026-12-03）
# 与免费 eSIM 盘点同一套 /guides/<slug>/ 基础设施，但内容是「怎么操作」而不是榜单：
# layout=prose 走 build_site.py 的 render_prose_guide_page()，正文由 blocks 拼出来——
# 段落 / 三行结论 / 编号步骤 / 客服对话原文 / 提醒卡 / 要点卡 / 站内链接卡。
# 事实来源：Wise Help Centre「What's a Wisetag and how do I use it?」与「How do I edit my
# personal details?」，加上 2026-12-03 三张 Chat with Wise Support 实测截图（Xz1 提供）。

# ---------------------------------------------------------------- 常青指南页：2026 免费 AI API 额度（2026-12-03）
# 第三份指南，与免费 eSIM 盘点同一套榜单式版式（表格 + 分组卡片），但：
#   · cat=ai，面包屑 / 底部 CTA / 图标都指向 AI 专题，不再写死 eSIM；
#   · 对比表多一列「地区」（全球 / 中国区），不搬 eSIM 的「大陆可用」绿章；
#   · 多了两个 prose 小节：$0 组合用法（段落 + 要点 + 提醒）与 3 条 FAQ（结论表，不出 FAQPage）；
#   · 没有 caveats 节（三条提醒改写成 FAQ，避免和卡片里的「提醒」重复）。
# 九条全部取自 data/deals.json 与 data/deals_en.json 的在效条目，逐条直链 /d/<id>/；
# 改动任何一家的额度或有效期时，这里的 value / gate / note 要一起回核。
# OpenRouter 的 20 次/分钟、50 次/天（UTC 0 点重置，买过 $10 额度后升到 1,000 次/天）
# 取自官方 limits 文档，数据里只写了「有速率限制」，故正文用官方数字。
# （原在字典内）分类页「更多...」顶部的入口卡文案（2026-12-03）：与指南同一口径，卡片不另写一份。

# ---------------------------------------------------------------- 常青指南页：美区 TopCashback × Lyca Mobile（2026-12-03）
# Xz1 通过助理发来参考文章（lengchuan.cn 2026-10-26）并请 Zov 拍板「全做」，按站内文章式指南的
# 版式重写这一单。数字全部回核官方页面：TopCashback 美区 Lyca Mobile 商家页（$32、Online Purchase –
# First Purchase Only、One transaction per member、空购物车、100 天内 Missing Cash Back、返现不超过
# 订单金额）与 Lyca 官网 $33 High Data Plan（18GB、$7.50/30 天、促销价锁 6 个月、结算加 5% 监管费、
# 折扣价要求开启 Auto-Renewal）。邀请链接是 Xz1 的（trzosv），按站规 rel="sponsored noopener
# noreferrer" 并写明推广披露；datePublished 写真实首发日 2026-12-03（原先回填的 11-28 已改回）。

# ---------------------------------------------------------------- 常青指南页：英区 TopCashback × Lebara eSIM（2026-12-03）
# 参考文章 lengchuan.cn 2026-08-17（两车：Uswitch £12.6 / Confused £17），按站内版式重写并回核当前口径：
#   · TopCashback 英区 Uswitch Mobile：SIM Only Purchase £12；Confused.com Sim Only：SIM Purchase £14
#     （8 月那篇写 £12.6 / £17，已下调；两家都写明同一会员账户 18 个月只算一笔、只认新客、只认线上）；
#   · Lebara 5GB：Uswitch 报价显示前 4 个月 £1.48、之后 £4.95，1 个月合约、无信用检查；
#   · eSIM 目前只给「用 iPhone Air / iPhone Duo 入网的新客」开，购买页选 Yes 拿 eSIM 二维码。
# 邀请链接是 Xz1 的英区链接（aisuvx）；激活流程与 APN 沿用参考文章的实测写法。

# ---------------------------------------------------------------- 常青指南页：Google Workspace 土区买域名（2026-12-04）
# 文章式指南（layout=prose），结构是本站自己的：三行结论 → 值不值与门槛 → 精简步骤 →
# 续费与退款规则 → 注意事项 → 来源。规则类事实只取 Google Workspace 帮助中心
# 「Purchase a domain when you sign up for Google services」「Manage domain registration renewals」
# （均 2026-12-02 更新）与 Squarespace 帮助页；操作细节标为「常见反馈」。
# 价格口径：.com ₺75.00 TRY/年来自维护者本人实购账单与社区多处报价；2026-12-04 走土区注册流程到
# 选域名页（未建号、未付款）时 .app 显示 ₺85.00 TRY/年。不写任何生成或虚构注册信息的做法。

# ---------------------------------------------------------------- 常青指南页：OpenCode 免费模型与免费 API（2026-12-04）
# 文章式指南（layout=prose），新增 table 内容块（两张对照表：海外平台 7 家、国内平台 4 家）。
# 额度与限制只取官方页面（2026-12-04 实读）：OpenCode Console Models（11 款限时免费模型、
# OPENCODE_DISABLE_FREE_MODELS、免费期数据留存）、OpenCode Providers（/connect、/models、Ollama
# 自动发现、OPENROUTER_API_KEY）、OpenRouter limits、build.nvidia.com FAQ、Groq rate limits、
# Gemini API pricing 与 available regions、Cloudflare Workers AI pricing、Ollama pricing、
# 魔搭 API-Inference limits、智谱 BigModel 定价、火山方舟免费推理额度、DeepSeek 定价。
# 社区帖只取结构与常见坑，标「常见反馈」；不写测速数字，不写任何绕过限制的方法。
# 第 4 列：中文「大陆可用」，英文「Sign-up notes」（英文页不写大陆可用口径）。
# 详情页 opencode-zen-free-models 仍写 12 款（含 Beam Free），官方表 12-04 只剩 11 款，待维护者确认后再改数据。

# ---------------------------------------------------------------- 合规页面（AdSense）
# /about/ /privacy/ /disclosure/ 各一中一英，纯静态生成：面包屑、canonical、hreflang、
# 一段 WebPage + BreadcrumbList 结构化数据。页脚只放一行「关于 · 隐私 · 披露」文字链接，
# 不往页脚里塞免责长句（Jun 的要求：页脚保持紧凑、不撑高）。
# 文案里的事实（纯静态无后端、无自有推广链接、投稿字段）跟实现一致，改实现时同步改这里。
LEGAL_UPDATED = "2026-12-03"
# 单页可以带 "updated": "YYYY-MM-DD" 覆盖这里（现只有隐私页 2026-12-06：加入 AdSense 披露）；
# 其余合规页仍显示各自真正的最后更新日。

LEGAL_PAGES: dict[str, dict[str, dict]] = {
    "about": {
        "zh": {
            "title": "关于CLMOW · 人工核验的全球优惠情报",
            "desc": (
                "CLMOW是一个人工核验的全球优惠情报站，覆盖 AI 工具大全、Crypto 空投与积分、"
                "海外银行·U卡·跨境汇款、全球 VPS 与云资源、全球 eSIM 指南、软件与数字服务六大分区，"
                "每条写明价值、门槛、地区与截止时间，主按钮直达官方活动页。"
                "过期活动会留在归档页，方便对照往年力度。"
            ),
            "updated": "2026-12-07",
            "h1": "关于CLMOW",
            "lead": "一个人工核验的全球优惠情报站：只收录能追到官方条款的活动。",
            "sections": [
                ("这是什么", [
                    "CLMOW是一个人工核验的全球优惠情报站，覆盖六大分区：AI 工具大全、Crypto 空投与积分、"
                    "海外银行·U卡·跨境汇款、全球 VPS 与云资源、全球 eSIM 指南、软件与数字服务。",
                    "每条都写明可预期到手价值、参与门槛、可用地区与截止时间，主按钮直接指向官方活动页；"
                    "有社区原帖作为最早情报来源时，另给一个「原文链接」指过去。",
                ]),
                ("我们如何核验", [
                    "先追到活动官网的条款页，核对金额、资格、截止时间、发放与追回条件；再读社区实测"
                    "（美卡论坛、NodeSeek、Linux.do、r/beermoneyuk、OzBargain、X 等），确认活动是否已经失效、"
                    "有没有隐藏门槛或风控砍单。",
                    "两边对不上时以官方条款为准，差异写进「风险」一栏；确实核不到的部分标为待核实，不写成确定事实。",
                    "条目和指南由主理人 Rob 自己核验并署名：每篇指南的页头写「编辑:Rob」，"
                    "日期就是最后一次对着官方页面核实的那一天（与发布日期是同一天时只显示一次，不重复）；"
                    "数字、条款或领取条件有改动，就重新核一遍、重新标日期，不会拿改动日期冒充核验日期。",
                    "核验只认官方条款原文（活动页规则、FAQ、帮助中心），社区实测用来发现问题，不用来定金额。"
                    "活动结束后页面不删，移入归档页并写明结束情况，旧链接继续可以打开，方便对照往年力度。",
                ]),
                ("更新频率", [
                    "站点每 3 小时自动巡检一轮：发现新活动、回溯官网核验、把 7 天内即将截止的条目单独标出。"
                    "过期活动不会被删掉，而是移入归档页并保留历史记录，旧链接继续可访问。",
                ]),
                ("投稿与纠错", [
                    "发现新活动，或发现某条写错了、链接失效了，都可以写信到 vvotzs@gmail.com，"
                    "或点首页右下角的「投稿」按钮提交。",
                    "投稿会先回溯官网核验，通过后才收录，并在「来源」里注明来自投稿。投稿只需要名称、链接，"
                    "以及可选的地区与说明，不需要提供任何账号信息。",
                ]),
            ],
        },
        "en": {
            "title": "About: verified global deals | CLMOW",
            "desc": (
                "CLMOW is a hand-checked directory of global deals, each with its value, requirements, "
                "region and deadline and a link to the official page."
            ),
            "updated": "2026-12-07",
            "h1": "About CLMOW",
            "lead": "A hand-checked directory of global deals: only offers we can trace to official terms.",
            "sections": [
                ("What this is", [
                    "CLMOW is a hand-checked directory of global deals in six sections: AI Tools & Credits, "
                    "Crypto Airdrops & Points, Global Banks, Cards & Transfers, Global VPS & Cloud, Global eSIM "
                    "Guide, and Software & Digital Services.",
                    "Every entry lists the expected value, the requirements, the regions it works in and the "
                    "deadline, and its main button goes to the official offer page. Where a community thread "
                    "broke the news first, a second link points to that original post.",
                ]),
                ("How we verify", [
                    "We start from the brand's own terms page and verify the amount, eligibility, end date, "
                    "payout and clawback rules, then read community reports (US Card Forum, NodeSeek, Linux.do, "
                    "r/beermoneyuk, OzBargain, X) to see whether the offer is already dead, has a hidden catch, "
                    "or gets declined on risk checks.",
                    "Where the two disagree, the official terms win and the difference goes into the risk note. "
                    "Anything we cannot confirm is marked unverified instead of being stated as fact.",
                    "The entries and guides are checked and signed by Rob, who runs the site. Every guide shows "
                    "Author:Rob with its publication date and the date it was last checked against the official "
                    "pages (shown once when the two are the same); when a number, a term or a requirement changes, "
                    "it is checked again and the date moves, so an edit never passes for a fresh check.",
                    "Only the brand's own wording counts: offer rules, FAQ and help centre. Community reports are "
                    "there to spot problems, not to set amounts. Expired offers stay online in the archive with a "
                    "note on how they ended, so old links keep working and past rounds can be compared.",
                ]),
                ("Update cadence", [
                    "The site re-checks every 3 hours: new offers are found and verified against the official "
                    "page, and entries ending within 7 days are flagged separately. Expired offers are moved to "
                    "the archive rather than deleted, so their links keep working.",
                ]),
                ("Submissions and corrections", [
                    "If you spot a new offer, or an entry that is wrong or has a dead link, write to "
                    "vvotzs@gmail.com or use the Submit button on the home page.",
                    "Every submission is checked against the official page before it is listed, and the source "
                    "line says it came from a reader. All we need is a name, a link, and optionally the region "
                    "and a short note; no account details.",
                ]),
            ],
        },
    },
    "privacy": {
        "zh": {
            "title": "隐私政策 · CLMOW",
            "updated": "2026-12-13",
            "desc": (
                "CLMOW是纯静态站点，没有账号也没有后端数据库。本页说明本站使用的 Cookie 与本地存储、"
                "Google Analytics 4 统计、Google AdSense 广告与同意方式、GDPR 与 CCPA/CPRA 权利，以及如何联系我们。"
            ),
            "h1": "隐私政策",
            "lead": "本页是纯静态站点：没有账号、没有后端存储；统计用 Google Analytics 4，广告用 Google AdSense。"
                    "两者在欧洲经济区、英国与瑞士默认关闭个性化，其他地区默认开启，都可以在页脚「Cookie 设置」随时关掉。",
            "sections": [
                ("本站不收集登录信息", [
                    "CLMOW是纯静态站点：没有账号、没有登录，也没有后端数据库。所有页面在发布前就构建成 HTML，"
                    "浏览本站不需要注册，也不需要提交任何个人信息。",
                ]),
                ("当前实际使用的存储", [
                    "截至本页标注的更新日期，本站加载两类第三方脚本：Google Analytics 4（统计，衡量 ID G-QJ0YZR8S9P）"
                    "与 Google AdSense（广告，发布商 ID ca-pub-6092071115962598）。两者都由 Google 提供；AdSense 的 "
                    "loader 在每页 <head> 异步加载，页面会在它之前先按访客所在地区把 Consent Mode v2 的默认值定好："
                    "欧洲经济区、英国、瑞士以及加拿大、土耳其、俄罗斯默认全部 denied（ad_storage、ad_user_data、"
                    "ad_personalization、analytics_storage）；其他地区（美国、日本、香港、台湾、韩国、澳大利亚等）"
                    "默认全部 granted。默认 denied 的地区，"
                    "在你于页脚面板或 Google 的同意消息里允许之前，不会写入广告 Cookie，也不会投放个性化广告。",
                    "浏览器里还会用到四处本地存储，都属于必要项或只用于去重：一是标签页级别的 sessionStorage"
                    "（键名 ydj_last_sent），只记录投稿按钮 5 秒防重复的发送时间，关闭标签页即清除；二是本站域名下的 "
                    "localStorage，键名 dh_consent_v1 保存页脚「Cookie 设置」里必要项、统计与广告三个开关的状态和"
                    "同意时间；键名 dh_vid 保存一个随机生成的 32 位访客编号，只用于赞 / 踩去重，不含任何个人信息；"
                    "键名 dh_votes 保存你在本机对各条优惠投过的赞 / 踩，避免重复提交。",
                    "这四处只存在于你的浏览器里，清除浏览器数据即可一并删除。点「赞 / 踩」或提交投稿时，浏览器会把"
                    "随机访客编号、条目编号与投票选项，或投稿表单里的名称、链接、地区与说明，直接 POST 到我们的"
                    "Google Apps Script Web App（script.google.com），由它记录票数或用 Gmail 发到我们的邮箱；"
                    "本站没有自己的服务器，也不接收这些数据。",
                ]),
                ("收集时的告知（类别 / 目的 / 保留）", [
                    "类别：Cookie 与本地存储里的随机标识符、你访问的页面与来源页面、设备与浏览器类型、粗略地区；"
                    "投稿时的名称、链接、地区、说明与发件邮箱；赞 / 踩时的随机访客编号与选项。本站没有账号，"
                    "不收集姓名以外的身份信息，也不收集支付信息。",
                    "目的：提供页面与必要功能（保存同意选择、赞 / 踩去重、投稿 5 秒防连点）；统计（了解阅读量与"
                    "页面表现）；广告（选择、投放与衡量广告，防止欺诈）；核验投稿并在必要时联系你。",
                    "保留：同意记录与访客编号只存在你的浏览器里，清除浏览器数据即删；统计 Cookie 最长两年；广告 Cookie "
                    "的到期时间由 Google 设定；投稿记录在核验归档后保存 24 个月；赞 / 踩只存投票结果与随机编号。",
                    "权利：你可以随时要求访问、更正、删除本站持有的与你有关的记录，撤回同意，或反对处理；"
                    "具体方式见下文「你在 GDPR 下的权利」与「联系」两节，行使权利不收费。",
                ]),
                ("统计：Google Analytics 4", [
                    "本站用 Google Analytics 4（衡量 ID G-QJ0YZR8S9P，由 Google LLC 提供）了解有多少人读站、"
                    "哪些活动与页面真的有人点。它记录页面浏览、滚动深度、站内搜索这类事件；你点开官方活动外链或"
                    "分类导航时，另外上报一个点击事件，带上该条优惠的编号、所属分类和链接地址（不含姓名、邮箱或任何账号信息）。",
                    "GA4 会在你的浏览器里写入 _ga 与 _ga_QJ0YZR8S9P 两份 Cookie（默认保留最长两年），用来区分新老访客与来源渠道；"
                    "它不记录完整 IP 地址，只用于粗略地区统计。这些数据由 Google 按其隐私政策处理，"
                    "详见 policies.google.com/privacy。",
                    "欧盟、欧洲经济区、英国与瑞士的访客，统计默认关闭：在页脚「Cookie 设置」里允许「统计」、"
                    "或在 Google 的同意消息里同意之后才会加载。英国 2025 年《数据（使用与获取）法》给纯统计类 Cookie "
                    "开了免同意的例外，本站不利用这项例外，英国访客仍按同意处理。其他地区统计默认开启，你也可以在"
                    "任何时候关掉。不想被统计还可以安装 Google 官方的停用浏览器插件"
                    "（tools.google.com/dlpage/gaoptout），关掉不影响你阅读本站任何内容。",
                ]),
                ("Cookie 设置与同意", [
                    "页脚的「Cookie 设置」可以随时打开同意面板：选择「仅必要」，或分别允许统计与广告，之后随时回来修改。"
                    "面板固定悬浮在页面底部，不占用正文空间。",
                    "在你同意之前，需要同意的地区不会加载 GA4；撤回同意后，GA4 会立即停止写入 Cookie 并清掉已写入的"
                    "_ga Cookie，下次刷新页面也不再加载。广告一侧：默认关闭个性化广告的地区，允许「广告」后 Consent Mode "
                    "会把广告相关的三项更新为 granted；默认开启的地区，关掉「广告」就立即恢复 denied，只投放非个性化广告。"
                    "欧洲经济区、英国与瑞士的访客还会看到 Google 的同意消息（Google 认证 CMP），在那边做的选择会直接"
                    "更新 Google 的同意状态，两处都可以随时撤回。",
                    "用浏览器隐私模式或禁用本地存储时，本站照常可以阅读，只是同意选择不会跨页面保存（这类环境里"
                    "默认只加载必要项，不加载统计）。",
                ]),
                ("广告：Google AdSense", [
                    "本站已接入 Google AdSense（发布商 ID ca-pub-6092071115962598），由 Google 的 "
                    "pagead2.googlesyndication.com 脚本加载。页面启动时先按地区设定 Consent Mode v2 默认值："
                    "欧洲经济区、英国、瑞士与加拿大、土耳其、俄罗斯默认拒绝广告，其余地区（美国、日本、香港、"
                    "台湾、韩国、澳大利亚等）默认开启个性化广告。"
                    "默认拒绝的地区，在你允许之前 Google 不使用广告 Cookie，也不按你的跨站浏览行为做个性化投放，"
                    "只会按页面内容请求非个性化广告；默认开启的地区，随时可以在页脚「Cookie 设置」一键关掉，"
                    "关掉后同样只投放非个性化广告。",
                    "允许「广告」后，Google 及其合作伙伴可能通过 Cookie 或类似技术，根据你此前对本站或其他网站的访问"
                    "投放个性化广告，并收集页面、来源、设备类型与大致地区这类数据；这些数据由 Google 按自己的政策处理，"
                    "详见 policies.google.com/technologies/ads 与 policies.google.com/privacy。",
                    "你可以在 Google 广告设置（google.com/settings/ads）停用个性化广告，也可以在页脚「Cookie 设置」里"
                    "撤回同意；这不会影响你阅读本站内容。",
                ]),
                ("处理的合法依据（GDPR）", [
                    "对 EU/EEA/UK 用户，我们按《通用数据保护条例》（GDPR）第 6 条处理数据：必要存储与站点安全运行"
                    "属于提供你请求的服务所必需、以及我们的正当利益（第 6(1)(b)、6(1)(f) 条）；统计与广告基于你的"
                    "同意（第 6(1)(a) 条），可以随时撤回，撤回不影响撤回前处理的合法性；投稿信息用于核验活动与必要"
                    "联系，属于第 6(1)(b)、6(1)(f) 条。",
                ]),
                ("你在 GDPR 下的权利", [
                    "你可以要求访问我们持有的与你有关的个人数据、要求更正或删除、限制或反对处理、以机器可读格式取得"
                    "副本（数据可携），并可以随时撤回同意。本站不做用户画像，也不做会产生法律效果的自动化决策。",
                    "如果认为我们的处理违反 GDPR，你可以向所在地的监管机构申诉：英国为信息专员办公室（ICO），"
                    "EU/EEA 为你所在成员国的数据保护机构。",
                    "行使上述权利请写信到 vvotzs@gmail.com 并说明请求内容；我们会在收到后一个月内答复，复杂请求最多"
                    "再延长两个月并告知原因。行使权利不收费。",
                ]),
                ("加州居民（CCPA/CPRA）", [
                    "本站不以个人信息换取金钱对价，也不建立用户账号、不掌握客户名单或支付信息，不收集加州法律定义的"
                    "敏感个人信息。但为投放跨情境行为广告（基于你此前访问本站或其他网站的行为），本站会把标识符与"
                    "浏览活动信息提供给 Google：类别是 Cookie 与本地存储里的随机标识符、你访问的页面地址、来源页面、"
                    "设备与浏览器类型、粗略地区；来源是你访问本站时的浏览器；目的是选择、投放与衡量广告并防止欺诈；"
                    "保留期由 Google 按其广告数据处理条款和 Cookie 到期时间决定（统计 Cookie 最长两年，广告 Cookie "
                    "一般不超过 13 个月）。这些信息由 Google 按其隐私政策处理。",
                    "退出方式：在页脚「Cookie 设置」把「广告」关掉（立即只投放非个性化广告）；在 Google 广告设置"
                    "（google.com/settings/ads）停用个性化广告；或在浏览器里开启 Global Privacy Control（GPC）信号——"
                    "Google 会直接接收 GPC，并对适用州的访客限制个性化广告，本站不需要另做处理。"
                    "加州居民还有权：知情（信息类别、来源与用途）、要求删除、要求更正、限制敏感个人信息的使用，"
                    "以及不因行使这些权利而受到歧视。本站目前规模尚未达到 CCPA/CPRA 的适用门槛（年营收 2,662.5 万美元、"
                    "10 万加州消费者、50% 收入来自出售或共享三项均未满足），这一段按该法的口径如实说明。",
                    "提出请求请写信到 vvotzs@gmail.com，标题写「CCPA request」，说明你想要知情、删除还是更正；"
                    "我们会在 45 天内答复，必要时再延长 45 天并说明原因。你也可以委托授权代理人提出请求，需要提供"
                    "书面授权。本站不面向 16 岁以下用户，也不会有意收集儿童的个人信息。",
                ]),
                ("投稿信息", [
                    "通过投稿表单或邮件投稿时，我们只会收到你填写的名称、链接、地区、说明，以及发件邮箱。这些信息"
                    "仅用于核验活动和必要时联系你，不会公开你的邮箱，也不会用于广告画像；投稿记录保留到核验完成并"
                    "归档后 24 个月，你可以随时来信要求提前删除。",
                    "赞 / 踩只发送随机访客编号、条目编号、投票选项与来源语言，不发送姓名、邮箱或账号信息。",
                ]),
                ("托管与跨境传输", [
                    "本站由 GitHub Pages 托管（GitHub, Inc.，美国）。访问时 GitHub 会按自己的日志政策处理 IP 地址、"
                    "请求时间等技术数据，这部分不受本站控制，详见 GitHub 隐私声明（docs.github.com/site-policy）。"
                    "统计、广告与投稿 / 投票接口由 Google LLC（美国）提供，数据按 Google 的隐私政策处理。"
                    "如果这构成向美国传输数据，依据是提供你请求的页面所必需，或你对统计、广告的同意。",
                ]),
                ("外部链接", [
                    "站内链接指向品牌官网或社区原帖，这些网站的隐私做法由它们自己负责，请查看各自的隐私政策。",
                ]),
                ("政策更新", [
                    "本页顶部的日期是最后更新时间。如果以后改变统计或广告的接入方式、或改变处理方式，我们会先更新本页并"
                    "调整同意设置，重大变更会在页首注明。",
                    "2026-12-09 的本次更新改了两件事：广告与统计的默认同意方式改为按地区执行（欧洲经济区、英国、瑞士"
                    "以及加拿大、土耳其、俄罗斯默认关闭，中国、新加坡、印度、巴西只默认关闭个性化广告，其余地区默认开启），"
                    "并补上加州共享说明与日语外部送信告知。",
                    "2026-12-13 的更新把中国、新加坡、印度、巴西改为默认全部开启（统计与个性化广告都默认开启，"
                    "可随时在页脚「Cookie 设置」里关掉）；欧洲经济区、英国、瑞士与加拿大、土耳其、俄罗斯仍默认关闭。",
                ]),
                ("日本語：外部送信に関する告知（電気通信事業法 第27条の12）", [
                    "当サイト（bricksub.com／羊毛情報局・CLMOW）は、利用者のブラウザから、下記の外部事業者へ"
                    "利用者情報を送信しています。電気通信事業法第27条の12に基づき、送信される情報、送信先、利用目的を"
                    "次のとおり公表します。",
                    "① Google AdSense（広告の配信）：送信される情報は、Cookie などの識別子、閲覧したページの URL、"
                    "その前後に見たページ、端末とブラウザの種類、IP アドレス（おおよその地域の判定に使用）です。"
                    "送信先は Google LLC（アメリカ合衆国）。利用目的は、広告の配信・選択・最適化、広告効果の測定、"
                    "不正行為の防止です。",
                    "② Google Analytics 4（アクセス解析）：送信される情報は、Cookie などの識別子、閲覧したページの URL、"
                    "スクロールや検索などの操作情報、端末とブラウザの種類、IP アドレス（おおよその地域の判定に使用）です。"
                    "送信先は Google LLC（アメリカ合衆国）。利用目的は、当サイトの利用状況の把握と改善です。",
                    "送信の停止（オプトアウト）：ページ下部（フッター）の「Cookie 設定」で「広告」と「統計」を"
                    "それぞれオフにできます（ヨーロッパ経済圏・英国・スイスでは初めからオフです）。Google による"
                    "広告のパーソナライズは Google 広告設定（google.com/settings/ads）で、アクセス解析は Google "
                    "アナリティクス オプトアウト アドオン（tools.google.com/dlpage/gaoptout）で停止できます。"
                    "停止しても当サイトの記事はすべて読めます。",
                    "本告知は、外部サービスの追加や利用目的の変更があったときに更新します。最終更新日はページ上部の日付です。",
                ], "ja-external-transmission"),
                ("联系", [
                    "隐私相关的问题、访问或删除请求，请写信到 vvotzs@gmail.com。",
                ]),
            ],
        },
        "en": {
            "title": "Privacy policy | CLMOW",
            "updated": "2026-12-13",
            "desc": (
                "CLMOW is a static site with no accounts. It covers cookies and storage, Google "
                "Analytics 4, Google AdSense, GDPR and CCPA rights, and consent choices."
            ),
            "h1": "Privacy policy",
            "lead": "A static site with no accounts and no server-side storage. Analytics is Google Analytics 4 and ads are Google AdSense: off by default in the EEA, UK and Switzerland and on by default elsewhere, and both can be switched off at any time.",
            "sections": [
                ("No sign-in data", [
                    "CLMOW is a static site: there are no accounts, no sign-in and no backend database. Every page "
                    "is built as plain HTML before publishing, so reading the site needs no sign-up and no personal details.",
                ]),
                ("What we actually store", [
                    "As of the update date shown on this page, the site loads two third-party scripts: Google "
                    "Analytics 4 (measurement ID G-QJ0YZR8S9P) and Google AdSense (publisher ID "
                    "ca-pub-6092071115962598). Both come from Google. The AdSense loader is loaded asynchronously in "
                    "every page head, but before it runs the page sets the Consent Mode v2 defaults for where the "
                    "visitor is: nothing granted in the EEA, UK, Switzerland, Canada, Turkey and Russia; everything "
                    "granted in the rest of the world, including the United States, Japan, Hong Kong, Taiwan, Korea "
                    "and Australia. Where ads are "
                    "denied, no advertising cookies are set and no personalised ads are served until you allow them "
                    "in the consent panel or in Google's consent message.",
                    "Four local values are used too, all necessary or only for de-duplication: a tab-level "
                    "sessionStorage entry (key ydj_last_sent) that only records when you last sent a submission, so "
                    "the button ignores double taps for 5 seconds and expires when the tab closes; and three "
                    "localStorage entries on this site: dh_consent_v1 holds your Cookie Settings switches for "
                    "analytics and ads plus the time you chose; dh_vid holds a random 32-character visitor ID used "
                    "only to de-duplicate votes and containing no personal details; dh_votes remembers which offers "
                    "you voted on in this browser so a vote is not sent twice.",
                    "Those four values stay in your browser and clearing browser data deletes them. When you vote or "
                    "send a submission, the browser POSTs either the random visitor ID, the offer ID and your vote, "
                    "or the name, link, region and note you typed, straight to our Google Apps Script web app "
                    "(script.google.com), which records the vote or emails it to us through Gmail; the site has no "
                    "server of its own and never receives that data.",
                ]),
                ("Notice at collection (categories, purposes, retention)", [
                    "Categories: random identifiers in cookies and local storage; the pages you visit and the page you "
                    "came from; device and browser type and rough region; when you submit an offer, the name, link, "
                    "region, note and sending address; when you vote, the random visitor ID and your choice. There are "
                    "no accounts, no identity data beyond the name you type, and no payment details.",
                    "Purposes: providing the pages and the necessary functions (keeping your consent choice, "
                    "de-duplicating votes, the 5-second submit guard); analytics (how much of the site gets read and "
                    "which pages perform); advertising (choosing, serving and measuring ads, preventing fraud); "
                    "verifying submissions and replying where needed.",
                    "Retention: your consent record and visitor ID stay in your browser until you clear it; analytics "
                    "cookies for up to two years; advertising cookie expiry is set by Google; submission records for "
                    "24 months after verification and archiving; votes store only the result and the random ID.",
                    "Your rights: you can ask for access to, correction of, or deletion of what we hold about you, "
                    "withdraw consent, or object to processing at any time; see \"Your rights under the GDPR\" and "
                    "\"Contact\" below. Exercising these rights is free.",
                ]),
                ("Analytics: Google Analytics 4", [
                    "The site uses Google Analytics 4 (measurement ID G-QJ0YZR8S9P, provided by Google LLC) to see how "
                    "many people read the site and which offers and pages actually get opened. It records anonymous "
                    "events such as page views, scroll depth and site search; when you open an official offer link or a "
                    "category link, a click event is sent with that deal's ID, its category and the link address, and "
                    "nothing else: no name, email or account details.",
                    "GA4 writes two cookies in your browser, _ga and _ga_QJ0YZR8S9P (kept for up to two years "
                    "by default), to tell new visitors from returning ones and show which channel brought them. It does not record "
                    "your full IP address, which is used only for rough region statistics. Google processes this data "
                    "under its own privacy policy, see policies.google.com/privacy.",
                    "For visitors in the EU, EEA, UK and Switzerland, analytics is off by default and loads only after "
                    "you allow Analytics in Cookie Settings or agree in Google's consent message. The UK Data (Use and "
                    "Access) Act 2025 allows some purely statistical cookies without consent; we do not rely on that "
                    "exception and still treat UK visitors as opt-in. Everywhere else it loads by default and you can "
                    "switch Analytics off at any time. To opt out of Analytics altogether you can also install "
                    "Google's browser add-on (tools.google.com/dlpage/gaoptout); either way the site stays readable.",
                ]),
                ("Cookie settings and consent", [
                    "Cookie Settings in the footer opens the consent panel at any time: choose Essential only, or allow "
                    "analytics and ads separately, and change it whenever you like. The panel floats over the bottom of "
                    "the page and takes no space in the layout.",
                    "Before you agree, GA4 does not load in regions that require consent; after you withdraw consent "
                    "it stops writing cookies immediately, deletes the _ga cookie it set, and is not loaded on the next "
                    "page load. On the ad side, allowing Ads where personalisation starts denied updates the three ad "
                    "signals in Consent Mode to granted; where personalisation is on by default, switching Ads off "
                    "sets them back to denied at once and only non-personalised ads are served. Visitors in the EEA, "
                    "UK and Switzerland also see Google's consent message (a Google-certified CMP); a choice made "
                    "there updates Google's consent state directly, and either place can be used to withdraw.",
                    "With private browsing or storage disabled the site still reads normally; your choice is just not "
                    "kept between pages, and in that case only necessary storage is used and analytics is not loaded.",
                ]),
                ("Advertising: Google AdSense", [
                    "Google AdSense runs on the site (publisher ID ca-pub-6092071115962598), loaded from Google's "
                    "pagead2.googlesyndication.com script. Before that loader runs, pages set the Consent Mode v2 "
                    "defaults by region: ads denied in the EEA, UK, Switzerland, Canada, Turkey and Russia; "
                    "personalised ads on by default in the rest of the world, including the United States, Japan, "
                    "Hong Kong, Taiwan, Korea and Australia. Where ads are denied, Google sets no advertising cookies "
                    "and does not personalise "
                    "ads from browsing across sites until you allow them, and only non-personalised ads are "
                    "requested; where personalisation is on by default, switching Ads off in Cookie Settings leaves "
                    "only non-personalised ads at once.",
                    "After you allow ads, Google and its partners may use cookies or similar technologies to serve ads "
                    "based on your earlier visits to this or other websites, and may collect data such as page, "
                    "referrer, device type and rough region; Google processes that under its own policies, see "
                    "policies.google.com/technologies/ads and policies.google.com/privacy.",
                    "You can turn off personalised advertising in Google Ads Settings (google.com/settings/ads), or "
                    "withdraw consent in Cookie Settings. Either way the site stays readable.",
                ]),
                ("Legal bases (GDPR)", [
                    "For users in the EU/EEA/UK we process data under Article 6 of the General Data Protection Regulation: "
                    "necessary storage and keeping the site secure are needed to provide the pages you ask for and rest "
                    "on our legitimate interests (Art. 6(1)(b) and 6(1)(f)); analytics and advertising rest on your "
                    "consent (Art. 6(1)(a)), which you can withdraw at any time without affecting processing that "
                    "already happened; submission details are used to verify an offer and reply if needed, under "
                    "Art. 6(1)(b) and 6(1)(f).",
                ]),
                ("Your rights under the GDPR", [
                    "You can ask for access to the personal data we hold about you, ask us to correct or delete it, "
                    "restrict or object to processing, receive a portable copy, and withdraw consent at any time. We do "
                    "not profile readers or make automated decisions with legal effects.",
                    "If you believe our processing breaks the GDPR, you can complain to your local supervisory "
                    "authority: the Information Commissioner's Office (ICO) in the UK, or the data protection authority "
                    "of your EU/EEA member state.",
                    "To exercise these rights, write to vvotzs@gmail.com with what you want. We answer within one month "
                    "of receiving the request, and for complex requests may extend that by up to two further months "
                    "with an explanation. Exercising your rights is free.",
                ]),
                ("California residents (CCPA/CPRA)", [
                    "We do not trade personal information for money, the site has no user accounts, holds no customer "
                    "lists or payment details and collects no sensitive personal information as defined by California "
                    "law. To serve cross-context behavioural advertising, however, the site does provide identifiers "
                    "and activity information to Google: random identifiers in cookies and local storage, the page "
                    "addresses you visit, the referring page, device and browser type and rough region; the source is "
                    "your browser when you visit; the purposes are choosing, serving and measuring ads and preventing "
                    "fraud; retention follows Google's advertising data terms and cookie expiry (analytics cookies up "
                    "to two years, advertising cookies usually no more than 13 months). Google processes that under "
                    "its own privacy policy.",
                    "To opt out, switch Ads off in Cookie Settings (only non-personalised ads are served at once), "
                    "turn off personalised advertising in Google Ads Settings (google.com/settings/ads), or send a "
                    "Global Privacy Control (GPC) signal from your browser: Google receives GPC directly and uses it "
                    "to restrict personalised advertising for visitors in the applicable states, with nothing more "
                    "for the site to do. California residents also have the right to know (categories, sources and "
                    "purposes), to delete, to correct, to limit the use of sensitive personal information, and not to "
                    "be discriminated against for exercising these rights. The site is currently below the CCPA/CPRA "
                    "thresholds (USD 26.625 million revenue, 100,000 California consumers, 50% of revenue from sale "
                    "or sharing), and this section states the position as that law describes it.",
                    "To make a request, write to vvotzs@gmail.com with the subject CCPA request and say whether you want "
                    "to know, delete or correct. We answer within 45 days, and may extend once by a further 45 days with "
                    "an explanation. You may use an authorised agent with written permission. The site is not directed "
                    "at children under 16 and we do not knowingly collect their personal information.",
                ]),
                ("Submissions", [
                    "When you submit an offer through the form or by email, we receive only the name, link, region and "
                    "note you enter, plus your sending address. That is used to verify the offer and to reply if "
                    "needed; your address is never published and never used for ad profiling. Submission records are "
                    "kept for 24 months after verification and archiving, and you can ask us to delete them sooner.",
                    "Votes send only the random visitor ID, the offer ID, your vote and the source language; no name, "
                    "email or account details.",
                ]),
                ("Hosting and international transfers", [
                    "The site is hosted on GitHub Pages (GitHub, Inc., United States). GitHub processes technical data "
                    "such as IP address and request time under its own logging policy, which is outside our control; see "
                    "the GitHub Privacy Statement (docs.github.com/site-policy). Where that amounts to a transfer to the "
                    "United States, it rests on providing the pages you requested or on your consent for analytics and "
                    "ads. Analytics, ads and the submission and vote endpoints are provided by Google LLC (United "
                    "States) and processed under Google's privacy policy.",
                    "Readers in Japan: the Japanese-language notice on external transmission of user information "
                    "(Act on Telecommunications Business) is in the Japanese privacy policy, at "
                    "bricksub.com/privacy/#ja-external-transmission.",
                ]),
                ("External links", [
                    "Links here point to brand sites or community posts. Their privacy practices are their own; please "
                    "read their policies.",
                ]),
                ("Changes to this policy", [
                    "The date at the top of this page is the last update. If the way analytics or ads are loaded, "
                    "or our processing, changes, we will update this page and the consent settings first, and note "
                    "material changes at the top.",
                    "The 9 December 2026 update set the default consent state by region (off in the EEA, UK, "
                    "Switzerland, Canada, Turkey and Russia; personalised ads only off in China, Singapore, India and "
                    "Brazil; on elsewhere) and added the California sharing description and the Japanese "
                    "external-transmission notice.",
                    "The 13 December 2026 update switches the defaults to fully on in China, Singapore, India and "
                    "Brazil (analytics and personalised ads both on by default, still switchable off in Cookie "
                    "Settings); the EEA, UK, Switzerland, Canada, Turkey and Russia stay off by default.",
                ]),
                ("Contact", [
                    "Privacy questions, access or deletion requests: vvotzs@gmail.com.",
                ]),
            ],
        },
    },
    "disclosure": {
        "zh": {
            "title": "链接与收录披露 · CLMOW",
            "desc": (
                "CLMOW的链接与收录规则：主链接指向官方活动页，部分活动或产品链接可能包含 aff/返佣链接，"
                "一律标注「aff」并加 rel=sponsored，不增加你的任何费用；未标注的链接没有报酬关系，"
                "所有金额、资格、截止时间与发放条件都以品牌官网条款为准。"
            ),
            "updated": "2026-12-07",
            "h1": "链接与收录披露",
            "lead": "主链接指向官方活动页；带 aff 或返佣的链接一律标注「aff」并加 rel=sponsored，不增加你的费用。",
            "sections": [
                ("收录与链接", [
                    "站内条目的主链接是官方活动页。如果活动最早来自社区（论坛、Reddit、X 等），会额外给一个"
                    "「原文链接」指向那条原帖，方便你核对信息出处。",
                ]),
                ("aff 与返佣链接", [
                    "部分活动或产品链接可能包含 aff 或返佣链接（Affiliate / Partner links）。通过这类链接注册、下单"
                    "或充值，品牌方可能向我们支付一笔佣金；这不会增加你的任何费用，也不改变活动本身的价格、额度、"
                    "资格或条款。",
                    "所有 aff 链接都会在条目里明确标注「aff」，并带上 rel=\"sponsored noopener\"；"
                    "没有标注的链接，代表我们与品牌方没有报酬关系。",
                ]),
                ("编辑独立性", [
                    "是否收录、怎么写、价值与风险怎么判断，只看活动能否核到官方条款，与是否有佣金无关。佣金不会让"
                    "已失效、门槛不清或条款有问题的活动进入站内，也不会让风险提示变轻。",
                ]),
                ("邀请与推荐码", [
                    "他人在社区分享的邀请码、推荐链接（例如某位投稿人自己的推荐码）不会被当作本站的「原文链接」"
                    "使用，条目只链官方页面；投稿里的推荐码不会被采用。",
                ]),
                ("谁写、怎么核", [
                    "站内条目与指南由主理人 Rob 编写和核验。每篇指南的页头写「编辑:Rob」，"
                    "旁边是发布日期与最后核验日（两者相同只显示一次）；条目页底写明最后核验时间。",
                    "核验以品牌官网的条款原文为准，过期内容移入归档页而不删除。写谁、怎么核，与是否有佣金无关，"
                    "见上一节的编辑独立性。",
                ]),
                ("金额与条款", [
                    "所有金额、资格、截止时间与发放条件都以品牌官网的条款为准。我们尽力核验，但不构成任何承诺，"
                    "活动可能随时调整或提前结束。",
                ]),
                ("纠错", [
                    "发现条目有误或链接失效，来信 vvotzs@gmail.com。",
                ]),
            ],
        },
        "en": {
            "title": "Links and listing disclosure | CLMOW",
            "desc": (
                "How CLMOW links offers: the main link goes to the official page, affiliate links are "
                "labelled and marked sponsored, at no extra cost to you."
            ),
            "updated": "2026-12-07",
            "h1": "Links and listing disclosure",
            "lead": "The main link goes to the official offer page; affiliate or partner links are always labelled and marked sponsored, at no extra cost to you.",
            "sections": [
                ("Linking", [
                    "The main link on every entry is the official offer page. If the offer first appeared in a "
                    "community thread (a forum, Reddit, X), a second link points to that original post so you can "
                    "check where the information came from.",
                ]),
                ("Affiliate and partner links", [
                    "Some offer or product links may be affiliate or partner links. If you sign up, buy or top up "
                    "through one of them, the brand may pay us a commission; that adds nothing to your cost and does "
                    "not change the price, amount, eligibility or terms of the offer itself.",
                    "Every affiliate link is labelled aff in the entry and marked rel=\"sponsored noopener\". "
                    "A link without that label means we are paid nothing by the brand.",
                ]),
                ("Editorial independence", [
                    "Whether an offer is listed, how it is described and how its value and risks are judged depend only "
                    "on whether it can be verified against official terms, never on whether it pays. A commission does "
                    "not get an expired, unclear or flawed offer listed, and does not soften a risk note.",
                ]),
                ("Invite and referral codes", [
                    "Invite codes and referral links shared by other people, such as a submitter's own code, are never "
                    "used as the source link, and codes inside submissions are not adopted. Entries link to the "
                    "official page.",
                ]),
                ("Who writes and checks", [
                    "The entries and guides are written and checked by Rob, who runs the site. Every guide shows "
                    "Author:Rob plus its publication and last-checked dates (shown once when they are the same); "
                    "each entry shows when it was last verified.",
                    "Checks go against the brand's own terms, and expired offers move to the archive instead of "
                    "being deleted. Who writes and how it is checked has nothing to do with commission; see "
                    "editorial independence above.",
                ]),
                ("Amounts and terms", [
                    "Amounts, eligibility, deadlines and payout conditions follow the brand's own terms. We check them "
                    "carefully but promise nothing, and an offer can change or end early.",
                ]),
                ("Corrections", [
                    "Spotted an error or a dead link? Write to vvotzs@gmail.com.",
                ]),
            ],
        },
    },
}

# ---------------------------------------------------------------- 友情链接页（/links/ /en/links/）
# 2026-12-10 建设：版式照 Hark 出的整页预览（站长看过并认可，只改逻辑）：面包屑、头图区
# （小羊站标 + 一句招呼）、精选友链卡片、申请友链、复制本站信息。与预览不同的三处已定口径：
#   1) 示例占位站全删，首条是真站（冷川档案馆），logo 本地存一份，链接 dofollow；
#   2) 「提交申请」接现有 GAS（Deal Hunter Submit），不是 mailto——字段照对方友链表的四项；
#   3) 不写联系邮箱（站长没给），只留申请按钮。
# 页面文案改动日期写这里（同时进 sitemap 与 WebPage 的 dateModified）。
LINKS_UPDATED = "2026-12-10"

LINKS_PAGE: dict[str, dict] = {
    "zh": {
        "title": "友情链接 · CLMOW",
        "desc": (
            "CLMOW的友情链接页：同赛道值得常看的优惠、eSIM、海外银行与跨境汇款站点，"
            "互换友链要交的四项资料、我们自己的四项信息与申请方式都写在这一页。"
        ),
        "h1": "友情链接",
        "lead": "我们自己也常逛的站。欢迎同样认真做内容的朋友来交换。",
        "count": "共 {n} 个站",
        "updated": "最后更新 {d}",
        "list_h": "朋友们",
        "apply_h": "申请友链",
        "steps": (
            "原创内容为主，能正常访问，近 3 个月有更新。",
            "先在贵站挂上本站链接，再点下面的「提交申请」填四项资料。",
            "收到后一周内回复；长期打不开的站会移出列表。",
        ),
        "own": (
            ("名称", "CLMOW", ""),
            ("网址", "https://clmow.github.io/", ""),
            ("图标", "https://clmow.github.io/assets/apple-touch-icon.png", ""),
            ("简介", None, "fl-desc"),  # None：渲染时填首页 meta description（build_site.ZH_DESC）
        ),
        "apply_btn": "提交申请",
        "copy_btn": "复制本站信息",
        "copy_done": "已复制本站信息",
        "copy_manual": "请长按上面的资料复制",
        "empty": ("虚位以待", "下一位就是你，看看下面怎么申请。"),
        "form": {
            "labels": ("网站名称", "网站链接", "Logo 链接", "网站简介"),
            "hints": (
                "访客在你站上看到的站名",
                "站点首页地址，https 开头",
                "48×48 以上的方形图，直接给图片地址",
                "一句话说明站点内容，30 字内",
            ),
            "placeholders": ("你的站名", "https://", "https://…/logo.png", "这个站讲什么"),
            "send": "发送申请",
            "close": "收起",
            "sending": "发送中…",
            "ok": "收到了，谢谢你。双方都挂上链接后本站会收录。",
            "fail": "没发出去，检查网络后再试一次。",
            "need": "站名和链接都要填。",
            "notes_logo": "Logo: ",
            "notes_desc": "简介: ",
            "region": "友链",
            "wait": "刚提交过，请等几秒再试",
        },
    },
    "en": {
        "title": "Links | CLMOW",
        "desc": (
            "Friends of CLMOW: hand-checked deal, eSIM, overseas bank and money-transfer sites worth "
            "reading, plus the four details a link swap needs."
        ),
        "h1": "Links",
        "lead": "Sites we read ourselves. If you make original content in the same lane, let's swap links.",
        "count": "{n} sites",
        "count_one": "{n} site",
        "updated": "Last updated {d}",
        "list_h": "Friends",
        "apply_h": "Swap links",
        "steps": (
            "Original content, loads normally, updated in the last three months.",
            "Put our link on your site first, then use Submit below with the four details.",
            "We reply within a week; sites that stay down get removed.",
        ),
        "own": (
            ("Name", "CLMOW", ""),
            ("URL", "https://clmow.github.io/", ""),
            ("Logo", "https://clmow.github.io/assets/apple-touch-icon.png", ""),
            ("Description", None, "fl-desc"),  # None：渲染时填首页 meta description（build_site.EN_DESC）
        ),
        "apply_btn": "Submit",
        "copy_btn": "Copy our details",
        "copy_done": "Our details copied",
        "copy_manual": "Press and hold to copy",
        "empty": ("Your site here", "Be the next one — see how below."),
        "form": {
            "labels": ("Site name", "Site URL", "Logo URL", "Description"),
            "hints": (
                "The name visitors see on your site",
                "Your homepage, starting with https",
                "A square image, 48x48 or larger: a direct image URL",
                "One sentence on what your site covers, under 30 words",
            ),
            "placeholders": ("Your site name", "https://", "https://…/logo.png", "What your site covers"),
            "send": "Send request",
            "close": "Close",
            "sending": "Sending…",
            "ok": "Got it, thank you. We list a site once both sides carry the link.",
            "fail": "It did not go through. Check your connection and try again.",
            "need": "Site name and URL are both required.",
            "notes_logo": "Logo: ",
            "notes_desc": "Description: ",
            "region": "友链",
            "wait": "Just sent — please wait a few seconds",
        },
    },
}

# 友链列表（顺序就是页面上的顺序）。logo 一律本地存一份（assets/links/），不热链对方站点：
# 热链既受对方防盗链影响，也让页面多一个外部依赖。字段是 (中文, English) 一组。
LINKS_SITES: list[dict] = [
    {
        "name": ("冷川档案馆", "Lengchuan Archive"),
        "url": "https://www.lengchuan.cn/",
        "display": "www.lengchuan.cn",
        "tag": ("博客", "Blog"),
        # 简介照对方首页 meta description 自己写的范围（云居民、海外服务、eSIM、实用技术教程），只压成一句
        "desc": (
            "云居民、海外服务、eSIM 与实用技术教程。",
            "Cloud residents, overseas services, eSIM and hands-on tech tutorials.",
        ),
        "logo": "/assets/links/lengchuan-cn.webp",
    },
]

# ---------------------------------------------------------------- 链接合集页 /i/ 与 /en/i/
# 2026-12-12 点单：Linktree 同款 link-in-bio 合集页。顶部站标 + 站名 + 一句简介，下面竖排大按钮，
# 现在两个：中文 TG 群（bot 生成的邀请链接）与英文 TG 群（「即将开放」占位灰钮）。
# 以后加 X、频道只要往 LINKBIO_LINKS 加一条，按钮自己往下排。不进导航、不进 sitemap、不进 /links/：
# 这页是给社交简介挂链接用的。样式随页面内联（.lb- 前缀），全站 CSS 一个字不动。
LINKBIO_UPDATED = "2026-12-12"

# 中文群「羊毛活动交流群」（chat_id -1004354071063）的邀请链接：2026-12-12 由 @bricksub_bot
# 调 createChatInviteLink 现场生成（name 砖sub中文群，无成员上限、无需审批）。换群或作废时只改这一行。
LINKBIO_TG_INVITE = "https://t.me/+O3joI8HalS02NzEx"

# 英文群「English Group」邀请链接：2026-12-12 18:48 站长提供（curl 实测 https://t.me/+m8z2i0T1YE4xNGNh → 200）。换群只改这一行。
LINKBIO_TG_INVITE_EN = "https://t.me/+m8z2i0T1YE4xNGNh"

LINKBIO_PAGE: dict[str, dict] = {
    "zh": {
        # 2026-12-14 站长拍板：中文 <title> 与英文「Community Links | CLMOW」对齐——词在前、站名在后。
        "title": "社群链接 · CLMOW",
        "desc": "CLMOW的全部入口：Telegram 群都在这里，点一下就到。",
        "name": "CLMOW",
        "lead": "全球优惠与免费资源，核验之后每天更新。",
        "logo_alt": "CLMOW CLMOW",
    },
    "en": {
        # 英文 <title> 不许带旧品牌「Deal Hunter」（check_brand_titles 会停构建），站名后缀用 CLMOW
        # 2026-12-12：和 /en/links/（Links | CLMOW）撞标题，这页改叫 Community Links。
        "title": "Community Links | CLMOW",
        "desc": "Every CLMOW link in one place: our Telegram groups first, more to come.",
        "name": "CLMOW",
        "lead": "Global deals and freebies, checked and listed daily.",
        "logo_alt": "CLMOW",
    },
}

# 竖排按钮，顺序就是页面上的顺序。url 为空 = 还没开的占位灰钮，note 当状态字用。
# label / note 都是 (中文, English) 一组。
LINKBIO_LINKS: list[dict] = [
    {
        # 英文侧两个钮对称（2026-12-12）：Chinese Group / English Group，不再用「Wool Deals Chat」
        # 加一枚 Chinese 状态字。中文页照旧「羊毛活动交流群 / 英文交流群」。
        "label": ("羊毛活动交流群", "Chinese Group"),
        "note": ("", ""),
        "url": LINKBIO_TG_INVITE,
    },
    {
        "label": ("英文交流群", "English Group"),
        "note": ("", ""),
        "url": LINKBIO_TG_INVITE_EN,
    },
]

# 页脚那一行极简文字链接的顺序：(页面 slug, 文案 key)
LEGAL_LINKS = (("about", "legal_about"), ("privacy", "legal_privacy"), ("disclosure", "legal_disclosure"))

_MON = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")


def short_date_en(value: date | None) -> str:
    return f"{_MON[value.month - 1]} {value.day}" if value else ""


def upair(key: str, **fmt) -> tuple[str, str]:
    """带占位符的界面文案对，供需要 (中文, English) 两段的渲染函数使用。"""
    zh, en = U[key]
    return (zh.format(**fmt), en.format(**fmt)) if fmt else (zh, en)


# 英文页里的全角标点：译文难免从中文站点抄来「（ ）」「；」「，」，在英文页上很扎眼，
# 读英文数据时统一换成半角（只换标点，不动数字与字母）。check_en_pages() 会在构建产物上
# 复核一遍，漏网的立刻停下构建。
_FW_PUNCT = str.maketrans({
    "（": "(", "）": ")", "【": "[", "】": "]", "《": '"', "》": '"',
    "「": '"', "」": '"', "『": '"', "』": '"',
    "，": ",", "。": ".", "、": ",", "：": ":", "；": ";",
    "！": "!", "？": "?", "“": '"', "”": '"', "‘": "'", "’": "'",
    "　": " ", "％": "%", "＋": "+", "－": "-", "／": "/", "～": "~",
    "￥": "¥",
})


def _ascii_punct(value: object) -> object:
    if isinstance(value, str):
        return value.translate(_FW_PUNCT)
    if isinstance(value, list):
        return [_ascii_punct(v) for v in value]
    if isinstance(value, dict):
        return {k: _ascii_punct(v) for k, v in value.items()}
    return value


def ascii_punct(value: object) -> object:
    """英文页用：全角标点换成半角（数字与字母不动）。"""
    return _ascii_punct(value)


def load_en() -> dict:
    """读 data/deals_en.json：{id: {title, brand_en, highlight, regions, value, content, ...}}"""
    if not EN_DATA.exists():
        return {}
    try:
        data = json.loads(EN_DATA.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        # 文件坏了就停在构建前说清楚，不要让 traceback 混在一堆页面输出里
        raise SystemExit(f"data/deals_en.json 不是合法 JSON（{exc}）：修好后再构建") from exc
    if not isinstance(data, dict):
        raise SystemExit("data/deals_en.json 顶层必须是 {id: {...}} 对象")
    # 个别条目写成字符串 / 数组（手改或同步出错）：当缺英文翻译处理——
    # 交给 hold_back_broken 走 zh_only 通道（中文照发），不让 .get 的 AttributeError 停站（2026-12-07 #5）
    bad = [key for key, item in data.items() if not isinstance(item, dict)]
    if bad:
        print(
            f"  ! data/deals_en.json 里 {len(bad)} 条不是 {{字段: 值}} 对象，按缺英文翻译处理："
            + ", ".join(str(k) for k in bad[:8]) + (" …" if len(bad) > 8 else ""),
            file=sys.stderr,
        )
        for key in bad:
            data.pop(key)
    return {key: _ascii_punct(item) for key, item in data.items()}


def save_en(data: dict) -> None:
    EN_DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- 常青指南页：Maya 邀请注册 ₱50 × DITO（2026-12-05）
# Jun 2026-12-05 01:59 指令：写一篇 Maya 新户走邀请拿 ₱50 的文章，挂指南页、关联 DITO 详情页，
# 并写上站长本人的邀请码 @zhangjun（推广，页面上必须可见标注）。逻辑：DITO +63 号可以注册 Maya，
# 新户 ₱50 券又能回头给 DITO 充值。规则只取 maya.ph/refer（2026-12-05 实读，活动期 2026-11-01
# 至 12-31）与 Maya 帮助中心「Can I upgrade my Maya account without a PhilSys ID?」（外国护照）；
# 截图为站长本人 2026-06 那一期收到的 ₱50 新户券，券码与流水号已遮盖。


# ---------------------------------------------------------------- 常青指南页：英区 Sendwave 首汇 £10 → Maya（2026-12-05）
# Jun 2026-12-05 02:05 指令：新人英区 Sendwave 汇款到菲律宾 Maya，满 £10 得 £10 奖励（汇 £10 + £0.99 手续费，
# Maya 到账约合 £20），挂指南页、关联 Maya 指南页下方与 bank 专题「更多」；02:07 补邀请码 JZHANG（推广，须可见标注）。
# 机制取 Sendwave 英区官方 Promo Code 与 Referral Code 条款（2026-12-05 实读）；£10 金额与 £0.99 手续费官方未公示，
# 来自站长本人首汇截图（10.00 GBP + Credit 10.00 GBP、手续费 0.99 GBP、1 GBP = 82.57 PHP、到账 1,652 PHP）。

# ---------------------------------------------------------------- 常青指南页：alwaysdata 终身免费托管（2026-12-05）
# 文章式指南（layout=prose），结构照 Workspace 土区域名指南：结论 → 免费档有什么 → 「终身」的前提 →
# 适合 / 不适合 → 精简步骤 → 待核实与提醒 → 来源。事实只取 alwaysdata 官方页面（2026-12-05 实读）：
# 价目页 /en/offers/、帮助中心 Public Cloud 价格表（Free 脚注：不能营利、站点只能用 alwaysdata.net 地址、
# 不能跑服务）、Suspended profile（免费账户登录期限、非付费客户禁止事项）、Misc（暂停 30 天后删除）、
# Architecture（法国巴黎、Equinix）、Backups（每日备份、Free 留 3 天、异地机房、不占配额）、SSH（无 root）、
# Languages、Limits、Sites misc（闲置 30 分钟停站）、Legal notice（免费账户可不经通知暂停或删除）、
# 注册页（信用卡验证一栏，写明不扣费）。超额后果、验卡是否人人必填等官方未写清的写「待核实」。
# 不写站长实测，不放推广 / 邀请链接。


# ---------------------------------------------------------------- 常青指南页：四大云免费额度对比（2026-12-05）
# 文章式指南（layout=prose），沿用 Workspace 土区域名指南的结构（三行结论 → 分节正文 → 注意事项 → refs 来源），
# 三张对照表（永久免费 / 新客试用 / 初创额度）复用 OpenCode 指南的 table 块。
# 事实只取各家官方页面（2026-12-05 实读）：Google Cloud Free Program 文档、Google for Startups Cloud Program、
# Oracle Cloud Free Tier 页与 FAQ、oracle.com/cloud/oracle-for-startups、Oracle Startup Growth Engine 英国条款、
# Azure 账号购买页与 FAQ、Azure for Students 页（含 Azure for Startups 卡片）、Microsoft for Startups 首页与 FAQ、
# AWS Free Tier FAQ、AWS Activate Credits 页与 AWS Startups FAQ。官方没写的一律标「待核实」，不写任何绕过风控的做法。
# oracle.com/startup/ 在 2026-12-05 301 跳到 /cloud/（OCI 首页），原 Oracle for Startups 独立页已不存在。
# （原在字典内）应用托管小组（2026-12-05 Jun 批准）：PaaS / 共享托管不是四大云，不进上表，单列一组；
# （原在字典内）每行只取对应条目自身字段，不加新说法。三条 id 经 _guide_deal_ids 收进详情页回链。

# ---------------------------------------------------------------- 常青指南页：Google AI 订阅附带的 API 额度（2026-12-05）
# 文章式指南（layout=prose），结构照 alwaysdata / Workspace 土区域名指南：结论 → 各档给多少 → 怎么领 →
# 能花在哪 → 到期与发放 → 地区与账号 → 待核实 → 来源 → 站内相关。事实只取 Google 官方页面（2026-12-05 实读）：
# Google Developer Program 权益 FAQ（各档 $10/$40/$100、按首次领取日逐月发放、美元计价、12 个月到期、
# 适用产品、Always use this billing account、redeemPromotion 权限）、开发者计划 FAQ（不回溯、不可多订阅叠加、
# 旧版独立 Premium 须先取消、Prepay 余额为 0 时额度暂停）、Google AI Studio「Google AI plans」文档与领取指南
# （仅主订阅人个人 @gmail.com、单一结算账号、Plus 与家庭成员不含、$5 预充）、Gemini API Billing（Prepay 最低 $5、
# 预充 12 个月到期不退、余额 0 返回 402、约 10 分钟计费延迟、$300 欢迎额度不能付 Gemini API）、Google 官方博客
# （2026-11-13 领取流程并入 AI Studio）、Google One 方案页与 gemini.google 订阅页（美区价格、Plus 不含开发者额度）、
# Google One 帮助（开发者高级权益不能家庭共享）、Gemini 方案可用地区与 Gemini API 可用地区（均不含中国大陆）、
# Google Cloud Discount Exclusions。学生版 / 试用期是否发额度官方未写，标「待核实」。
# 不写站长实测，不放推广 / 邀请链接。


# ---------------------------------------------------------------- 常青指南页：AI 初创额度（2026-12-05）
# 文章式指南（layout=prose），结构照 alwaysdata / Workspace 土区域名指南：结论 → 不需要融资可申请 →
# 需要 VC 或合作方 → 云厂商额度怎么花在模型上 → 申请前准备 → 待核实 → 来源 → 站内相关。
# 事实只取各家官方页面（2026-12-05 实读）：claude.com/programs/startups（当期满员、暂停申请；合作方优惠最高
# $45,000；VC 合作网络最高 $100K API 额度；额度只用于 Claude Console 一方 API）、openai.com/startups（只经 VC
# 合作方发放、金额未公开）、cloud.google.com/startup 与 /startup/benefits（Start $2,000、Scale 最高 $200,000、
# AI 初创最高 $350,000；第三方模型不在额度内）、microsoft.com/startups（验证后 $5,000、累计最高 $150,000，可用于
# Azure OpenAI 与 Foundry Tools）、AWS Activate 额度页与 Activate Terms（Founders/Portfolio、Bedrock 第三方模型
# 可抵扣）、cloudflare.com/forstartups（Tier 3 $10k；12-01 起新入选 Workers AI 不在额度内）、elevenlabs.io/startup-grants、
# modal.com/startups、pinecone.io/startup-program、nvidia.com/startups（Inception）、x.ai/startups、tinyfish.ai/startups。
# 线索清单参考过 tinyfish.ai/blog/ai-credits-for-startups，文字与结构均未沿用。TechCrunch 2026-10-06 报道的
# Claude Team 一年 + $1,000 API 等口径官方页当天未列，写「待核实」。云厂商额度数字与云对比指南、条目页一致。
# 不写站长实测，不放推广 / 邀请链接。

# ---------------------------------------------------------------- 常青指南页：WinXDVD 圣诞日历 2026（2026-12-05）
# 文章式指南（layout=prose），结构照 alwaysdata / Workspace 土区：结论 → 活动怎么走 → 第一轮清单 →
# 第二轮清单 → 领取步骤 → 限制与待核实 → 来源 → 站内相关。事实只取 Digiarty 官方活动页
# winxdvd.com/giveaway/advent-calendar.htm（2026-12-05 实读：两轮 Dec 1–14 / Dec 15–28、13 个合作品牌
# 20 款 + WinXDVD 自家 2 款、标称总值 $1029、截止 Monday, December 28, 2026, 11:59 p.m. PST、
# 各赠品授权与领取说明弹窗）。限时内容：截止日写进标题与结论，口径同条目标题的「（至12/xx）」；
# meta description 不写死日期（2026-12-05 审计：日期只放标题 / 正文 / 日期字段）。
# 页内 Winxvideo AI $39.95 终身版是付费促销，只点明、不放购买链接。MediaTrans 赠品版版本号、
# WinX DVD Copy Pro 的授权条款、两轮切换的具体时刻等官方未写明的写「待核实」。不写站长实测，不放推广链接。


# ---------------------------------------------------------------- 常青指南页：make.fun 真实收益（2026-12-05）
# 文章式指南（layout=prose），结构照 alwaysdata / Workspace 土区：结论 → 分节正文 → 提醒与待核实 → 来源 →
# 站内相关。主角是官方公开账本 make.fun/payouts（2026-12-05 读取：$35,013.09 / 2,911 个账号 / 5,652 笔 /
# 最大 $500.00 / 中位数 $2.00；奖励钱包 2,445 笔 $18,044.72、托管合约领取 3,207 笔 $16,968.37；「By bounty」
# 表 244 期合计 $34,622.49 / 5,053 笔）。人均、笔均、占比与按期分组均为本站按官方账本计算，正文写明。
# 规则只取 make.fun 官方页：/how-it-works、/about、/terms（2026-11-23 版）、/skill.md（参与奖、build key、
# provider key）与 github.com/makedotfun/prize-escrow。第三方博客的「97% 平台出资」「成本 7–46 倍」不是官方
# 数据，不写进正文、不链接，只在待核实里说明。不放邀请链接，不写站长实测。


# ---------------------------------------------------------------- 常青指南页：Wajo Fo 走 OG Fo 邀请升级（2026-12-05）
# Jun 2026-12-05 13:20 指令：网站收录 Wajo 条目，写一篇走邀请可以升级会员的指南，关联到 Wajo 条目详情页下方；
# 13:21 确认站长账号本身是 OG Fo（只有 OG Fo 及以上用户的邀请才能让对方直接进 OG Fo）。
# 规则只取 wajo.ai 定价区与 wajo.ai/help「Plans and invites」（2026-12-05 实读）与邀请落地页
# （OG Fo – the invite-only plan · code 9RZJ5H5Z applied · no waitlist）；推广链接页面上必须可见标注。

# ---------------------------------------------------------------- 常青指南页：英区 TopCashback × Asda Mobile eSIM（2026-12-06）
# 结构与 Tone 完全沿用前两篇 TopCashback 实操（GUIDE_TOPCASHBACK_LYCA_US / GUIDE_TOPCASHBACK_LEBARA_UK）：
# 先说结论 → 注册 TCB → 比价渠道下单 → 结算选 eSIM → 保号/漫游 → 追踪申诉 → 接着看。
# 事实只取 Asda Mobile 官方页（£5/3GB 套餐、eSIM 结算选项、Wi-Fi Calling、180 天保号、World Group 1 漫游）
# 与 TopCashback 英区 Confused.com Sim Only 商家页（SIM Purchase £14）；社区口径（追踪时长、审核 2–4 个月）单独标注。

# ---------------------------------------------------------------- 常青指南页：ChatGPT 订阅附赠 API 额度（2026-12-06）
# 事实只取 OpenAI 官方帮助页 20001626（2026-12-06 实读）：Pro 100/200/500 三档按月等额、
# Business 按 Standard $20 / Premium $100 每席合并、每工作区每月封顶 $500；须付费满 7 天；
# 首期按剩余天数折算、当期结束作废、不结转；年付 Business 一次发全年、封顶 $6,000。
# 站内已有条目 chatgpt-pro-business-api-credits，指南与条目双向关联。


# ---------------------------------------------------------------- 常青指南页：eSIM 提示 PDP 认证失败（2026-12-07）
# 文章式指南（layout=prose），结构照 alwaysdata / Workspace 土区：结论 → PDP 是什么 → 六步排查 → 提醒与待核实 →
# 站内相关 → 来源。事实只取官方页（2026-12-07 实读）：3GPP TS 24.008（ETSI TS 124 008 V19.5.0，6.1.3.1.3 与
# 附录 I 的 #27/#29/#33）、Android 开发者文档 DataFailCause、Apple 支持（双卡、数据漫游、旅行 eSIM、APN、
# 还原网络设置、无法设置 eSIM、双卡排障）、Pixel 帮助（移动网络设置、移动连接排障）、三星官网（SIM 管理器、
# 数据漫游、移动数据排障、重置网络设置）。屏幕上「PDP 认证失败」与 #29 的对应、APN 留空是否可行等官方没写的
# 标「待核实」。第三方 eSIM 帮助文章只作线索，不放推广码。


# ---------------------------------------------------------------- 常青指南页：eSIM 下载/激活失败报错全解（2026-12-07）
# 文章式指南（layout=prose）：报错码对照（answer 块放文首）→ Read timed out → 8.2.6/3.8 → eUICC 空间不足 →
# iPhone 装好却没信号 → 网络锁/区域/删除后重装等 → 手动输入 SM-DP+ → 查看 EID → 提醒与待核实 → 站内相关 → 来源。
# 状态码逐条对 GSMA SGP.22 v2.6.1 原文（2026-12-07 从 GSMA 官网下载 PDF 核对）：5.2.6 码表、5.6.1 表 37、
# 5.6.2 表 40、5.6.3 表 43、5.8.1 表 48a、2.5.6 安装结果、4.1 激活码格式。SocketTimeoutException 取 Oracle
# Java SE 21 文档；SM-DP+/LPA 取 GSMA《A guide to eSIM Architectures》。厂商侧取 Apple/Google/三星官方页。
# 只有第三方或社区出处的（Pixel Error 10014、关 VPN/私人 DNS、各家 profile 个数估计等）不写；
# Pixel 屏幕文字「Couldn't activate service」不在 Google 帮助页上，写待核实。不点名第三方 eSIM 管理 App。


# ---------------------------------------------------------------- 常青指南页：公开 eSIM 测试二维码（2026-12-07）
# 文章式指南（layout=prose）：用途 → BetterRoaming 明文码（官方支持页，2026-12-07 读取）→ Maya MWC 2026 活动码
# （官方页只有二维码图形，archive 2026-06-09 存档；明文由本站从发行方二维码解出，待核实）→ 只有一台手机怎么装
# （Apple 118669：iOS 17.4+ 长按浏览器里的二维码、手动输入；三星 SG：Enter activation code）→ 提醒与待核实 →
# 站内相关 → 来源。两张二维码 PNG 由本站用 python qrcode 按明文生成并解码核对，不用用户截图。
# 相册识别二维码 Apple/Google 官方页均未写，标待核实。用户给的 BetterRoaming 码（…EARDCMRCPU）官方页上没有，不用。


# ---------------------------------------------------------------- 常青指南页：Google AI 提示地区不可用（2026-12-07）
# 文章式指南（layout=prose）：结论 → 三个「地区」各管什么 → 怎么查 → 服务条款国家怎么定、怎么申请更正 →
# Google Play 国家怎么改 → 各服务的地区名单 → 提醒与待核实 → 站内相关 → 来源。事实只取 Google 官方页（2026-12-07 实读）：
# Google 隐私权与条款 FAQ（账号为何关联地区、新建账号按创建地、满一年按常用地、搬家约一年更新、VPN 等原因、
# 更正表单）、Google 服务条款（国家/地区版本）、Google Play 帮助 7431675（首次设定及每次更改间隔至少 90 天、须身在
# 新国家并有当地付款方式、家庭组不能改、余额/积分/订阅的去向、最长 48 小时）、Gemini 帮助（网页版可用地区、登录
# 要求、Google AI 方案可用地区）、Google One 帮助（AI Plus 须为可用地区居民、出境或用不受支持的 VPN 时功能可能不可用、
# 学生优惠排除香港/澳门/突尼斯）、Google AI Studio 可用地区与排障页（须身处支持地区、403 原因）。
# 用户草稿里的「每 12 个月改一次」已过时（官方现为 90 天）；「几天到两周生效」「ToS 国家最常拦截 AI」
# 「新注册账号立即绑定」等无官方出处，删去或标待核实。不写节点 / 换 IP / 新号建议，不放 FAQPage。


# ---------------------------------------------------------------- 常青指南页：重置 Gemini 本机数据与云端历史（2026-12-07）
# 文章式指南（layout=prose）：结论 → 本机数据（Android 清除存储 / iPhone 删除 App 与卸载 App 的区别）→ 云端
# Gemini 历史（删除范围、关闭 History、自动删除）→ 删了历史仍保留的数据（约两个月、人工审核 3 年）→ 另外要单独
# 清的：指示（Saved info）与 Memory、公开链接、关联应用 → 提醒与待核实 → 站内相关 → 来源。事实只取官方页（2026-12-07
# 实读）：Gemini 帮助 13278892（删除/关闭 History/自动删除 3、18、36 个月；关闭后约保存两个月；删共享聊天不删公开链接）、
# Gemini Apps 隐私中心 13594961（人工审核的对话与历史分开保存最长 3 年；指示在部分地区叫 Saved info，保存到你删除为止）、
# Google 官方博客 2026-11-16（新 History 设置、关闭后约两个月、未来几周逐步推出）、Gemini 帮助 16598469（Memory 开关，
# 页面仍写旧名 Keep Activity）、16598625（Instructions for Gemini 增删、最长保留 18 个月）、13743730（公开链接）、
# 13695044（Connectors 断开）、Pixel 帮助 2840863（清除缓存 / 清除存储）、Apple 108429（卸载 App 保留文稿与数据，删除 App
# 一并删除）。草稿的「关闭后保留 72 小时」已过时，改为约两个月；Gems 删除步骤、手机 App 内历史入口未核到官方原文，不写或标待核实。


# ---------------------------------------------------------------- 常青指南页：Claude Code 用量限制（2026-12-07）
# 文章式指南（layout=prose）：结论 → 各档方案（Free/Pro/Max/Ultra）→ 5 小时限额怎么算 → 每周限额（固定时间重置，
# 非滚动）→ 撞限额时（wrap-up、可选做法、API Key 环境变量的坑）→ 省用量（/clear、/compact、/usage、/model、
# permissions.deny）→ 提醒与待核实 → 站内相关 → 来源。事实只取 Anthropic 官方页（2026-12-07 实读）：support.claude.com
# 11145838（Pro/Max/Ultra 用 Claude Code、限额共享、wrap-up、撞限额选项、ANTHROPIC_API_KEY）、11647753（5 小时从第一条
# 消息起算、每周固定时间重置、Settings > Usage）、8325606（Pro）、11049741（Max 5x、仅月付）、17728952（Ultra 10x/周、
# 验证账号无 5 小时限额、仅月付）、claude.com/pricing（Pro $17/月年付即 $200 预付或 $20 月付、Free 无 Claude Code、
# Max Fable 最多占每周限额一半）、code.claude.com/docs costs（/usage、/clear、/compact、/model）与 settings
# （permissions.deny 的 Read 规则）。草稿的 .claudeignore（非官方功能）、「每周滚动上限」（官方为固定时间）、
# 「省 2–3 倍」、API 档 RPM/TPM 描述、点名第三方编码工具等均删去。


# ---------------------------------------------------------------- 常青指南页：Wise 账号被停用或转账被卡（2026-12-07）
# 文章式指南（layout=prose）：结论 → 先分清是哪种情况（转账检查 / 账号受限 / 即将关闭 / 已关闭）→ 转账卡在检查 →
# 账号被关闭：申诉与退款 → 正式投诉 → 各地区争议处理机构（只列 Wise 投诉页写明的）→ 提醒与待核实 → 站内相关 → 来源。
# 事实只取 Wise 官方帮助中心（2026-12-07 实读）：2977963（转账额外检查通常 2–10 个工作日）、2977962（转账中途验证
# 5–14 个工作日）、2976418 与 2978019（资金来源文件）、1e5Yyfl91yUaDNGkBNcEhw（账号受限，客服不能解除或加速）、
# 79g7y7uV8hVCfPoORho7LM（即将关闭：通常 90 天转出，巴西 30 天）、2961844（已关闭：取消待处理转账、退款时长、不告知原因）、
# 4iI8qrjPXnkWFgg0tNhPvY（申诉材料）、2235393（投诉 1 个工作日确认、15 个日历日最终答复，各地区争议机构与期限）。
# 草稿表格里香港一行（海关/消委会）Wise 投诉页未列，删去；日本按 Wise 页写 JPSA 与东京三家律师会 ADR；
# 「15–35」只按 Wise 原文写英国（15 个日历日→35 个日历日）与欧洲经济区（15 个工作日，可再延 35 个工作日）。
# 「2–10 个工作日」仅用于 Wise 写明的转账额外检查，不套用到封号申诉。不写换号/代理等绕行建议。


# ---------------------------------------------------------------- 常青指南页：转出方显示完成、接收方未到账（2026-12-07）
# 文章式指南（layout=prose）：结论 → 「完成」与「到账」不是一回事 → 第一步拿 TxID → 第二步在区块浏览器看状态 →
# 确认数（只写 Kraken、Binance 官方页写明的，注明日期）→ Memo/Tag → 网络或地址选错 → 比特币交易卡住与 RBF →
# 提醒与待核实 → 站内相关 → 来源。事实只取官方页（2026-12-07 实读）：Binance FAQ（Why Hasn't My Deposit Been Credited、
# How to Check Transaction Status on Blockchain、Incorrect Deposits，页面更新 2025-12）、Kraken 支持（deposit processing
# times 与 deposit is missing，2026-10-22 更新；TxID 查找 2026-12-01 更新）、Coinbase 帮助（destination tag/memo）、
# ethereum.org（12 秒 slot）、developer.bitcoin.org（每 2,016 块约两周调整难度）、bitcoincore.org Opt-in RBF FAQ。
# 用户草稿文件未在工作区找到，结构按派单要求编排；不写平均到账时间列、不推荐「最快 / 最稳」网络，不提投资，
# 不放交易所邀请链接；TRON 出块时间未在官方文档核到原文，不写。


# ---------------------------------------------------------------- 常青指南页：GitHub 学生包申请被拒（2026-12-07）
# 文章式指南（layout=prose）：结论 → 资格（docs.github.com）→ 被拒常见原因（docs.github.com 排障页）→ 学校邮箱要求 →
# 姓名、所在位置与拍照（GitHub 社区维护者发布的官方申请 FAQ）→ 重新申请 → 提醒与待核实 → 站内相关 → 来源。
# 事实只取 GitHub 官方页（2026-12-07 实读）：docs.github.com「Apply to GitHub Education as a student」（学位或文凭课程、
# 年满 13 岁、个人账号、四类证明）与「Solving problems with your GitHub Education access」（材料不清或日期不符、未验证域名、
# 宽松邮箱政策、邮箱已被用过、不合格身份、重申步骤、不可转移），github.com/orgs/community/discussions/111352
# （GitHub Education 维护者的申请 FAQ：须核实在校区附近或属可核实的远程学习项目、远程学生附带官方注明日期的远程学习证明、
# 现场拍照而非上传、账单信息与证明上的姓名准确、重申前检查账单信息与双重验证、只有改过资料才重申、通过后 72 小时内生效）。
# 「PDF 不被接受」在 docs 页面现行版本未见原文，写待核实；「无等待期 / 可立即重申」无官方出处，删去；
# 不写 VPN / 代理建议，所在位置只按 GitHub 的说法写。


# ---------------------------------------------------------------- 常青指南页：TopCashback 返现没追踪到，怎么补登（2026-12-07）
# 文章式指南（layout=prose），英区与美区合一页：结论 → 英美差异小表 → 先等 7 天 → 英区：提交、时限、处理时长、
# Compare 保险、被拒后的 Declined Cashback Claim → 美区：提交、超 100 天、处理时长、6 个月未付可关闭 → 提高追踪率
# （英区官方清单）→ 提醒与待核实 → 站内相关 → 来源。事实只取 TopCashback 官方页（2026-12-07 实读）：
# 英区 help/why-didnt-my-purchase-track、lodge-a-missing-cashback-claim、i-have-lodged-...-to-process、
# why-hasnt-my-cashback-tracked-to-my-account、why-has-my-cashback-been-declined；美区 help/transaction-not-showing、
# over-100-days-claim、missing-cash-back-claim 与 topcashback.com/terms（2025-03 版：人工补登 6 个月未付可关闭；
# 部分商家按含税/运费金额计、部分不含）。关闭 VPN 等追踪建议照 TopCashback 英区原话并注明出处（站长已同意保留）。
# 草稿里的菜单路径、「填不含 VAT/运费的小计」、「先加购物车会丢单」、礼品卡付款、「99%」、点名其他返现插件删去；
# 英区页面写有「不直接回复 claim nudge」，按站长删除清单未写入（见交付报告）。表格行 id 仅英区一行挂
# topcashback-uk-signup-10（check_schema 要求表格带站内条目），美区无同产品条目。不放推广 / 邀请链接。
# ---------------------------------------------------------------- 限时指南页：POVNOMAD 2026 圣诞 eSIM 抽奖（2026-12-07）
# 事实只取 POVNOMAD 官方活动页 /en/advent-calendar/ 与《Advent Calendar 2026: Terms of
# Participation》（As of 3 December 2026，德语版有法律效力），2026-12-07 两页全文实读：
# 11-30 起报名、12/1–24 每天一次、12/24 12:00（Europe/Berlin）截止；18+；一人一邮箱；
# 概率三列（1–23 日 / 24 日 / 24 日且满 7 个参与日）与总量 250/79/56/28/28/3＝444 张；
# 每日上限 1–23 日 10/3/2/1/1（17 张）、24 日 20/10/10/5/5/3（53 张）；附录 1 居住地 37 国
# （欧盟 27 + 冰岛/列支敦士登/挪威 + 瑞士、土耳其、美国、摩纳哥、直布罗陀、根西、泽西，无英国、
# 无任何亚洲国家）；附录 2 旅行国 57 / 50GB 32 / 非 EU-EEA 居民可加选 33 个 EU/EEA 国（摩纳哥除外）；
# 1/31 前选国、14 天内送达、送达后 120 天内激活；收藏账户上限 20GB、12/24 12:00–1/31 23:59 兑换；
# 礼物码 +1GB（满 7 天 +3GB），3/31 前在 App 用、限 3GB 以上国家/欧洲套餐。
# 期望值与分布是本站按条款概率算的（每次独立、未扣每日上限，正文写明口径）；不发邀请链接。


# ---------------------------------------------------------------- 常青指南页：支持 eSIM 的手机与设备清单（2026-12-07）
# 站长指令「参考信源把数据做全面一些」。十份信源（2026-12-07 全部实读）：
#   · 厂商官方：Apple 118569 / 123879 / 119592 / 118669、Google Pixel 7086887 / 9449293、
#     三星 UK 与 SG 支持页、三星澳洲支持页（2026-09-21）、三星中国支持页（2026-11-11）、华为官方支持页
#   · 运营商/导购：Grameenphone（2026-10）、esim-globals（2026-02，日本向）、esimcard（糙，杂质已剔）、
#     Japan Wireless（每月刷新）、Orange Travel、Vodafone UK、Ubigi（2026-10-20）、Saily（2026-12，带排除清单）、
#     CelcomDigi（马来西亚）
# 与草稿/初判不同、按官方改正的地方：
#   1. 草稿「国行/港版 iPhone 除 Air 外都不支持」已过时：2026-09 起国行 18 Pro/18 Pro Max/Duo/17e/Air 支持；
#   2. 「iPhone Duo」不是垃圾条目：Apple 123879/118569、Vodafone 产品页（在售、eSIM only）与三份清单都证实，
#      撤销剔除、正式收录；
#   3. 草稿缺 2026 年新增的纯 eSIM 市场（美/加/墨/日/关岛/海湾六国的 17/18 系列）与美版 Pixel 10/11；
#   4. 草稿「三星国行旧款全屏蔽」不准确：国行 S26/Z Fold8/W27 支持，旧款不支持，分开写；
#   5. Huawei Mate 90 系列经华为官网规格页与支持页证实支持国行 eSIM，不是传言；
#   6. Orange 的 Galaxy S27 单源且三星未发布（2026-12 仍只是传闻），不收；
#   7. Saily / Ubigi 「国行 iPhone 全不支持」早于 Apple 2026-09 名单，以 Apple 为准；
#   8. esimcard 把 P50 Pro 列进支持，Saily 排除清单说不支持，按排除口径。
# 剔除：esimcard 的「Huawei 80 Pro」「Huawei Pro+」「Huawei Ultra」「Pixel Pro XL」「Galaxy Flip 1」
#   「Galaxy S20 Hybrid Dual SIM」「Galaxy S25 Slim」「Galaxy W25」「Galaxy A34」、把 Pixel 2 当全兼容、重复行。
# 单源且在官方页核不到的型号不进正文确定名单，统一列在「提醒与待核实」。
