# CLMOW / Deal Hunter

全球优惠情报导航：AI 工具大全、Crypto 空投与积分、海外银行·U卡·跨境汇款、全球 VPS 与云资源、全球 eSIM 指南、软件与数字服务。
每个条目都带价值、门槛与截止时间，点击直达官方活动页。

线上地址：

- 中文：<https://bricksub.com/>
- English：<https://bricksub.com/en/>（`https://bricksub.com/?lang=en` 也可直接进英文版）

## 结构

```
index.html              # 中文静态页面（纯中文 DOM，由脚本生成，卡片全部是真 HTML，利于 SEO）
en/index.html           # 英文静态页面（纯英文 DOM，英文 title / description / OG，方便分享到英文社区）
d/<id>/index.html       # 每条优惠的中文独立详情页（含已归档条目，页顶挂归档提示），给外链与搜索长尾一个稳定落脚点
en/d/<id>/index.html    # 每条优惠的英文独立详情页（title / description / canonical / hreflang / og / JSON-LD 各自独立）
category/<slug>/index.html     # 6 大类的中文静态目录页（banner 面包屑 / 导语 / 全部活跃优惠 / 其他分类导航）
en/category/<slug>/index.html  # 同上，纯英文；slug 取 ai / crypto / bank / cloud / esim / software
archive/index.html             # 归档列表页：全部已结束条目按截止时间倒序，可展开卡片 / 翻页 / 进详情页
en/archive/index.html          # 同上，纯英文（与 /archive/ 的 hreflang 互指）
about|privacy|disclosure/index.html     # 合规页（中英各一份，页脚只有一行「关于 · 隐私 · 披露」文字链接）
en/about|privacy|disclosure/index.html  # 同上，纯英文；给 AdSense 审核与投稿说明用
assets/css/style.css    # 视觉与交互样式（唯一手写来源；构建期压成 style.min.css / detail.min.css / consent.min.css）
assets/css/style.min.css    # 构建产物：全站公共 + 首页样式（页面引用这个，不引用 style.css）
assets/css/detail.min.css   # 构建产物：.dp-* / .cat-* / .legal-* 规则，只有详情 / 分类 / 合规页才引用
assets/css/consent.min.css  # 构建产物：Cookie 同意抽屉样式，只有 CONSENT_REQUIRED=1 时页面才引用
assets/js/app.js        # 手风琴 / 搜索筛选 / 移动端分页 / 滑轨高亮 / URL 状态同步 / 语言跳转（构建期压成 app.min.js）
assets/js/votes.js      # 赞 / 踩：只拉一次票数填充显示、只乐观更新本卡数字、永不重排（契约见 docs/votes-api.md）
assets/fav/<domain>.webp # 构建时缓存到本地的站点图标（48×48 WebP，境内直连即可显示，不依赖 google.com）
assets/og-cover.jpg     # 1200×630 中文社交分享封面，线上 og:image 用这张（scripts/make_og_cover.py 生成）
assets/og-cover.png     # 同版式 PNG 无损母版（不对外引用）
assets/og-cover-en.jpg  # 1200×630 英文社交分享封面（/en/ 的 og:image）
assets/og-cover-en.png  # 英文 PNG 母版（不对外引用）
data/deals.json         # 优惠条目（中文 12 项标准字段；抽奖 / 阶梯类另有 value_expected）
                        # ⚠ 表单字段的唯一事实源是 content/deals/<id>.md：直接改 json 会被下次重建盖回，见下文「数据源与 CMS 字段」
data/deals_en.json      # 全部条目的英文翻译，按 id 对应 deals.json（title / highlight / regions / value / content / conditions / steps / risk / source）
data/meta.json          # 统计与最后更新时间
data/sources.json       # 信源分层调度表（P0/P1/P2 + 暂停源 + 关键词组），plan_round.py 读它、回写各源的抓取时间；**2026-12-02 起不进公开仓库**（已 gitignore，正本在私有库 deals-kb，线上 /data/sources.json 保持 404）
data/votes_snapshot.json # 赞 / 踩票数快照（GAS 定时导出；build_site.py 只读一次填进卡片，缺文件按 0 票构建）
scripts/common.py          # 共用常量与函数（北京时间、类别、状态、value_expected）
scripts/i18n.py            # 界面文案的中英对照表、类别 / 门槛英文标签、英文日期格式
scripts/maintain_deals.py  # 去重、状态标记、归档、meta 与 sitemap（索引 + 分片，含 /en/ 与 hreflang）
scripts/build_site.py      # 由 deals.json + deals_en.json 算出全站页面的视图模型（排序 / 打分 / 文案 / 校验），调用 Astro 出全部 HTML，并重建 sitemap.xml（索引）+ sitemap-N.xml（分片），精简诊断版 sitemap-plain.xml 只写 reports/
scripts/view.py            # 视图模型节点：H(组件, 属性…) / R(原文) → 纯 JSON 树（给 Astro）
src/templates/*.astro      # 五类页面（首页 / 分类 / 详情 / 指南合集 / 指南文章）的 Astro 外壳
src/components/parts/*.astro # 其余全部版式（卡片、分区、指南块、页脚……与归档 / 合规 / 友链 / 404 / 跳转 / eSIM 页整页），_meta.json 记每个属性的种类
src/components/H.astro     # 渲染视图模型树；icons.json 是图标 sprite 的图形
src/pages/                 # 路由：[...route].astro（全部页面）+ 404.astro；src/lib/models.ts 读 build/astro/models/
scripts/assemble_site.py   # 构建后把站点收集到 dist/（GitHub Actions 部署用）
scripts/compare_builds.py  # 两次构建逐文件对比（HTML token 级 / JSON 结构 / 其余字节）
scripts/check_schema.py    # 结构化数据体检：每段 ld+json 必须合法 JSON，Offer（价格 / 币种 / 日期格式、validFrom ≤ priceValidUntil）/ HowTo 字段齐全（构建时自动跑，也可单独跑）
scripts/check_brand_titles.py # 英文页 <title> 不许出现旧品牌「Deal Hunter」（应为「| CLMOW」）：构建时自动跑，命中即停；也可单独跑
scripts/make_og_cover.py   # 生成中英两张分享封面（`python3 scripts/make_og_cover.py` 全出，加 `en` 只出英文）
scripts/plan_round.py      # 采集调度器：按轮次挑到期源、轮转关键词、排重核队列、回写抓取时间（--dry-run / --json / --status / --validate）
scripts/eligibility.py     # 参与资格 6 个字段的枚举、默认值、双语标签与 JSON-LD（eligibleRegion / ineligibleRegion）取数
scripts/dedup_audit.py     # dedup_key 巡检：缺失 / 格式错 / 撞键 + 疑似重复清单（--write 顺带写 docs/dedup-audit.md）
docs/scoring.md             # 分类排序的打分规则（只在构建时算分，前端永不重排）
docs/dedup-key.md           # 去重键 dedup_key 的四段格式与生成规则
docs/eligibility-fields.md  # 参与资格 6 个字段的口径、页面渲染与 kyc_level 的对应关系
docs/votes-api.md           # 赞 / 踩接口契约（schema 1，GAS Web App）
docs/workflows-reference/daily-rebuild.yml  # 每日重建工作流模板（2026-12-03 起已复制到 .github/workflows/daily-rebuild.yml 启用，含 pip install rjsmin）
.github/workflows/daily-rebuild.yml         # 每日 06:10（北京时间）跑 md_deals + maintain_deals + build_site（含 astro build），回写数据并用 GitHub Actions 部署 dist/（推送需要带 workflow 权限的凭据）
data/redirects.json            # 改名 / 删除条目的旧 id → 去处（现存条目 id 或站内路径如 "/category/cloud/"）；构建时给旧地址写 noindex + canonical + meta refresh 跳转页，不进 sitemap
.nojekyll                      # 关掉 GitHub Pages 的 Jekyll：/docs/*.md 等不再被渲染成可索引的 HTML 页面
ads.txt                        # AdSense 发布商授权文件（pub-6092071115962598）
robots.txt                     # Sitemap: https://bricksub.com/sitemap.xml（索引）
sitemap.xml                    # sitemap index，只列 sitemap-1.xml …（不进页面、由脚本生成）
sitemap-N.xml                  # 分片（每片 ≤ 450 条 URL，中英两版同片，带 xhtml:link 与 lastmod）
reports/sitemap-plain.xml  # 精简诊断版：同一批 URL，只有 loc + lastmod；只写本地 reports/（.gitignore + robots.txt），不上线
reports/score_explain.csv # 构建时写的内部回测表（不进 sitemap、不被页面链接、.gitignore 忽略，线上不存在）
```

规则文档都在 `docs/`，改口径前先读它们：[分类排序打分](docs/scoring.md) · [去重键 dedup_key](docs/dedup-key.md) · [参与资格字段](docs/eligibility-fields.md) · [赞 / 踩接口](docs/votes-api.md)。

**首页瘦身（2026-11-21）**：首页的分类 module 只内联「四个聚合分区用到的卡 + 每类按 S 前
24 条」（`HOME_CAT_CARDS`，桌面 8 条/页正好 3 满页），其余全部由 `/category/<slug>/` 承接；每个
模块底部有一颗「查看全部 N 条 · 分类名 →」。搜索仍覆盖全库：索引拆成 `t/h/c/p`
四张表（旧版的 `k` 表只在 `app.js` 的兼容代码里保留），搜索或筛时把首页没内联的在效条目补成一行轻量结果行（点进 `/d/<id>/`），
平时不为全库铺 DOM。验收口径：gzip ≤ 250KB、DOM ≤ 1.3 万、CLS = 0。

**首页 DOM 再瘦身（2026-12-01）**：卡片数量随收录一直涨（178 张时 18,279 个节点、超过 1.3 万上限），
根因是每张卡折叠时也把整个展开面板（6 个字段 + 步骤 + 风险 + 页脚，约 66 个节点）铺在首屏 DOM 里。
现在折叠卡的详情写进 `<template class="d-tpl">`（惰性内容，不进文档树、不参与样式计算、也数不进
`querySelectorAll('*')`），第一次展开时由 `app.js` 的 `mountDetail()` 把子树搬进 `.detail-in`，
之后的 DOM 与搬迁前一模一样（展开动画、点按复制、赞踩、优惠内容浮层全部走原选择器）。
`votes.js` 的胶囊改为按需 `querySelectorAll`（不再在首屏缓存节点表），展开后补画票数与已投状态。
实测（无头 Chromium，390×844 与 1280×900）：元素数 **18,279 → 6,267**、`index.html` gzip **224.5KB**、
CLS **0**、零横向溢出、展开 / 复制 / 赞踩 / 浮层全部正常；归档卡的虚线框也改成纯 CSS
`border: 1.5px dashed`（去掉每张卡一个内联 SVG 描边与整卡 `opacity`，安卓 WebView 上不再漏绘）。

**分类页增量（2026-12-01）**：6 个中英文分类页（共 12 页）把 H1 / `<title>` 换成带长尾词的写法
（如「AI 工具免费额度与优惠大全」），整块 `ul.cat-list` 按子主题拆成 `<h2 class="cat-h2">` 小节
（卡片仍是同一个 `a.cat-card`，样式未改），页底补 4 条该分类专属 FAQ（同时输出 `FAQPage`
结构化数据）+「最近收录」，`.cat-arch` 与 `.cat-chips` 保留。新增小节/问答文案在
`scripts/i18n.py` 的 `CAT_SECTIONS` / `CAT_FAQ`，归类规则在 `scripts/build_site.py` 的 `sect_match()`。

## 投稿（原生弹窗 + Apps Script 直邮）

右侧滑轨正上方的「投稿 / Submit」按钮打开**纯原生 `<dialog>` 弹窗**（Gmail 写信式布局：
左上 `←` 关闭、右上「TG 交流群 + 明黄圆发送徽标」、横线分行的名称 / 链接 / 地区 / 亮点说明），
不加载任何第三方脚本，也没有 `Made with …` 水印。

- 接口：Google Apps Script Web App（项目 `Deal Hunter Submit`，账号为维护者接收邮箱），
  地址写在 `scripts/build_site.py` 的 `SUBMIT_ENDPOINT`，换接口只改这一处再重建；
  前端从弹窗的 `data-endpoint` 读取，用 `fetch(..., { method: "POST", mode: "no-cors" })`
  提交 `URLSearchParams`（name / url / region / notes / lang / hp_x7 / elapsed_ms）。
- 邮件：脚本里 `MailApp.sendEmail(接收邮箱, "[羊毛情报投稿] …", …)`（接收地址只在维护者本地 / GAS 项目属性里配置），
  免费额度每天 100 封（个人 Gmail），不占第三方表单名额。
- 必填：名称、链接（链接只要求非空，`http(s)://` 前缀与域名格式都不校验）；地区与亮点选填。
- 防刷：表单里有一个移出屏幕、不占布局、读屏与 Tab 都碰不到的蜜罐字段（`app.js` 读它的 `.value` 当作 `hp_x7`，
  故意不用 `website` / `email` 这类名字，免得密码管理器自动填写把真人误判成机器人），被填入就静默走回执、不发请求；
  提交同时带上 `elapsed_ms`（弹窗打开到点提交的毫秒数）。同一份表单 5 秒内重复提交只发第一次
  （`app.js` 的 `COOLDOWN_MS`），起点存在 `sessionStorage` 的 `ydj_last_sent`，刷新页面或点「再投一条」后仍然生效，
  只有请求失败才清零。
- 服务端参考实现：`docs/apps-script-submit.gs`（蜜罐、`elapsed_ms < 1500`、`CacheService` 每分钟限流、
  `MailApp.getRemainingDailyQuota()` 检查与同链接去重）。线上 Web App 仍是旧版参数，未重新部署，避免中断现有直邮。
- 没有 `<form>`：弹窗内容用 `<div class="sd-form">` 承载，发送按钮（`type="button"`）与单行字段的 Enter
  在 `app.js` 里触发同一段提交逻辑（校验、蜜罐、5 秒冷却、提交中态、回执都不变），多行说明框的 Enter 仍是换行。
  原因：安卓 Chrome 的 Autofill 启发式会忽略 `autocomplete="off"`，只要检测到 `<form>` 加带 `name` / `region`
  这类关键词的输入框，就会在 Gboard 上方弹出钥匙 / 银行卡 / 地址填充条；因此输入框用中性 `id`（`sd-f1`～`sd-f4`）、
  不设 `name` 属性，并带 `autocomplete="nope"` + `data-lpignore` / `data-1p-ignore` / `data-bwignore` / `data-form-type="other"`。
- 三个单行字段（名称 / 链接 / 地区）是 `<textarea rows="1" wrap="off">` 而不是 `<input>`：真机实测那条 🔑💳📍 辅助栏
  只按控件类型判断，对 `<textarea>` 完全不弹（`<input>` 无论换什么 `autocomplete` 值都照弹）。视觉由 `.sd-field-single`
  压成 46px 单行（行高=高度垂直居中、`nowrap`、`overflow:hidden`、`resize:none`），`app.js` 里：`keydown` 拦 Enter 发送，
  `beforeinput` 兜底拦 `insertLineBreak` / `insertParagraph`（Gboard 常常只给 `beforeinput`），输入法组字中与
  `compositionend` 后 200ms 内不发送（拼音选词的回车只算上屏），`input` 事件把粘贴进来的换行折成空格并复位光标。
  多行说明框（`sd-f4`）不受影响，仍是正常换行。
- 蜜罐 `#sd-hp` 同样是 `<textarea rows="1">`，所以 `<dialog id="submit-dialog">` 里的**文本控件全是 `<textarea>`**
  （唯一的 `<input>` 是顶栏两枚 `type="radio"` 的模式开关，radio 不属于 Chrome 的自动填充候选，不会触发下面那条辅助栏）：
  `<dialog>.showModal()` 打开时 Chrome 会扫到弹窗内的文本 `<input>` 并聚焦它，那一瞬间就会闪出键盘上方的
  🔑💳📍 辅助栏（点进任一字段、焦点转走后它又消失）。另给 `<dialog>` 加 `tabindex="-1"`（CSS `.submit-dialog:focus{outline:none}`），
  并在 `app.js` 的 `openDialog()` 里手机端（`max-width:680px`）`showModal()` 后显式
  `submitDialog.focus({preventScroll:true})`，让打开时的焦点落在弹窗自己身上、不落到任何表单控件上；
  桌面端维持自动聚焦名称框。
- 兜底：禁用 JS / 不支持 `showModal()` 时，按钮本身就是 TG 群链接
  （<https://t.me/+aAqP0DbW_YMxMmNh>），不会走进死路。
- 关闭：左上 `←`、ESC、点遮罩都可以；提交成功后同一张卡片就地换成紧凑回执
  （薄荷绿对勾 + 「已收到！核验后会尽快收录 ✨」或反馈模式的「已收到反馈，我们会尽快核实 ✨」+ 关闭 / 再投一条），
  此时表单与右上角发送按钮隐藏。
- 顶栏一行排完（375px 也不折行）：`←` / Pickle 头像 / 标题「投稿/反馈」（EN `Submit/Report`，手机上头像让位）/
  两枚圆点单选「◉ 投稿　○ 反馈」（EN `◉ Submit　○ Report`，原生 `<input type="radio" name="sd-mode">` + `accent-color`，
  点圆点或点文字都能切）/「✈️交流群」（EN `✈️Group`，图标与文字之间不留 gap）/ 黄色发送徽标。
  开关靠 `.sd-seg` 的 `margin-left:auto` 贴到右侧；字号与间距按 375px 实测调过（手机 `12px` 标题、`10.2px` 选项）。
- **投稿 / 反馈两个模式**：默认「投稿」。切到「反馈」时只换占位文案（名称→「失效的活动名称」、链接→「活动页或站内链接」、
  说明→「失效情况：页面 404 / 活动已结束 / 接口报错…」）、说明框 `aria-label` 与名称字数上限（80→74，给前缀留位置），
  已填内容不动；提交时在 `name` 前自动加 `【失效反馈】`，于是 GAS 现有主题变成
  `[投稿] 【失效反馈】活动名 · 地区`——`gog gmail search '【失效反馈】'` 直接可查，**GAS 一行不用改、不用重新部署**。
  回执按模式区分；每次打开弹窗、提交成功后的「再投一条」、以及关闭弹窗都会回到默认「投稿」。
- 手机端位置自适应：平时垂直居中；输入法弹起时加 `.kb-open` 贴到可视区域顶部，
  位置与最大高度由 `visualViewport.offsetTop` / `.height` 写成的 CSS 变量 `--vv-top` / `--vv-max-h` 决定
  （iOS 布局视口不缩、可视区域会平移，只按布局视口定位会被顶出屏幕；Android Chrome 两个高度一起缩，
  所以用「打开弹窗时的 `visualViewport.height`」做基准判断），收起键盘或进入成功页就移除，260ms 缓动平滑回正。

## 中英双语

- **切换**：右下角悬浮小胶囊（中文页显示 `EN`，英文页显示 `中文`），点一下整页跳到另一语言版本，保留当前 `#hash` 与 `?q=` 等筛选参数。
- **渲染方式**：两页各自只输出一种语言。文案仍以 `(中文, English)` 成对维护在 `scripts/i18n.py`，`build_site.py` 渲染 `/` 时取中文、渲染 `/en/` 时取英文，HTML 里不再有 `<span class="t-zh"> / <span class="t-en">` 双份节点。
- **老链接兼容**：`<head>` 最前面有一段极短脚本，`/?lang=en` 立即 `location.replace` 到 `/en/`（`/en/?lang=zh` 跳回 `/`），此前发到 X / Dev.to / Hashnode / Medium 的外链照旧直达。
- **SEO**：两页都带 `hreflang="zh-CN" / "en" / "x-default"`，`x-default` 指向英文首页 `/en/`（详情页、指南、合规页同理指向英文版；只有中文版的页面指向自己），sitemap 与页面 `<head>` 一致；`og:image` 各用自己的封面（中文 `og-cover.jpg` / 英文 `og-cover-en.jpg`，均带 `og:image:type`），并用 `og:locale:alternate` 互相声明另一种语言。
- **搜索**：每页只带自己语言的搜索索引（体积减半），中文页用中文关键词、英文页用英文关键词。
- **新增条目记得补翻译**：英文缺字段时页面会回退中文，但 `build_site.py` 会打印“缺少英文翻译”清单，请补齐 `data/deals_en.json`。

## 热榜 tab：右上角计数角标 + 迷你日历

- 四个分区（新收录 / 高价值榜 / 即将截止 / 抽奖）的数量不再写在文字后面，而是绝对定位到 tab 自己的右上角
  （`.hot-tab b`）：数字不占行内宽度，360px 上四个 tab 也不会再出现「高价值榜 1」这种被挤掉末位的裁切。
  选中态是暖橙实心角标，未选中是白底细描边；角标靠 `.hot-tablist` / `.hot-tabs-mobile` 的 `padding-top`
  留出上浮余量，父容器不会裁到它。
- 「即将截止」文字右侧只留一颗 15×16 的内联 SVG 迷你日历（`scripts/build_site.py` 的 `calendar_badge()`），
  日历里直接印这批用到的窗口天数：全部落在 `EXPIRING_DAYS` 天内 → 暖橙 `7`；用到 `CLOSING_WINDOW_DAYS`
  窗口补足 → 薄荷绿 `30`。它本身就是按钮（`button.closing-cal`），点一下弹口径吐司，不再额外写
  「30天 / 30d」或单独一颗 ⓘ。中文英文都是同一个数字写法，不带单位。
- 两个断点只调字号与留白：≤768px 手机四个 tab 一行均分，≤379px 再收半号；行内不换行、不产生横向滚动。

## 首屏 TG 徽标 + 右侧滑轨的一个发现锚点

- `.hero` 行内（标语与更新时间之间的空档）加了一颗 Telegram 群徽标 `a.hero-tg`，指向与投稿弹窗同一个群
  `https://t.me/+aAqP0DbW_YMxMmNh`（`target="_blank" rel="noopener noreferrer"`）。
  徽标是纯 SVG、没有可见文字（`hero_tg_badge()`）：按设计参考图原样复刻的群聊图形（`viewBox="0 0 12 12"`），
  两个 `#191919` 实心圆角气泡，右下那枚带一个小尾巴点出「群聊」，没有底色、没有刻度线；
  原文件的 `<clipPath id="clip0">` 改成页面里唯一的 `id="hero-tg-clip"`（clipPath 的 id 是全文档作用域，
  撞名会把其中一枚裁没）；语义走 `aria-label` + `title`
  （中英各自输出，复用 `submit_tg_aria`）。桌面 20×20px、≤768px 18×18px，盒子只占标语行高
  （18.2px / 15.9px）并让图形绝对居中溢出约 1px，所以 `.hero` 行高与改动前逐像素一致，不撑行、不换行。
  徽标与 `.hero-meta` 两个 `margin-left:auto` 平分空档，图形正好落在空位中间；另挂一圈透明点击热区。
- 右侧滑轨里「新收录 / 高价值榜 / 即将截止」本来就同属页面顶部的一块聚合看板，三格锚点合成一格
  「发现 / Discover」（`href="#hot"`，即 `.hot-board` 的 `id`），位置就是原来「新收录」那一格；
  点它平滑回到看板顶部，看板里当前看的哪块板保持不变。滑轨高亮只要停在看板内任一块板就点亮这一格。
  这一格的图标是 Google Trends 风格的四色上升折线箭头（`i-trends`：蓝 `#4285F4` 上升 → 红 `#EA4335` 下折 →
  黄 `#FBBC05` 上升 → 绿 `#34A853` 实心箭头，颜色走 `--tr-1…--tr-4`）；选中态在实心薄荷绿底上整枚切成纯白。
  最底部的「顶部 / Top」原位置、原文案不变。

## 手绘小徽标（3D 蓝盾 / 3D 沙漏 / AI 芯片 / 明黄发送）

这四枚都是按设计参考图手绘 / 原样落地的，全部是内联矢量，没多一个请求。

- **3D 蓝盾白勾**（`<symbol id="i-verified-shield">`，24×24）：厚盾面 `vs-face` 渐变（`#8FBEFF` → `#6399FF` →`#4C7DF2`），
  右下方一块 `vs-side` 深蓝厚边（就是把盾面路径整条 `translate(1.35 .95)` 垫在后面），
  内凹浅描边槽两道 + 居中纯白对勾（自带蓝调投影与上缘高光）。取代了原来的「✓ 已核验」文字勾号：
  展开卡片的 `.dcheck`、独立详情页「核验状态」、搜索弹窗「已核验」筛选 chip。
- **3D 倾斜沙漏**（`<symbol id="i-hourglass">`，24×24）：整体 `rotate(12…)`，上下陶土橙圆角盘 + 两根立柱（`hg-wood` /
  `hg-wood-dark` 渐变），中间玻璃腔（`hg-glass`）里上是未流完的沙、中间细沙流、下是沙堆（`hg-sand`）。
  入位：顶栏「即将截止」胶囊（桌面 12.5px / 手机 11px）、搜索弹窗「最近截止」排序 chip、
  展开卡片行内的截止提示（`.card.open .deadline .dl-hg`，收起态 `display:none`）、详情页「截止时间」。
- **AI 芯片**（`<symbol id="i-ai">`，512×512）：方芯 + 四则引脚 + 芯内「A」「I」，填充色 `var(--ai-ic, #3292FF)`；
  右侧滑轨「AI」一格在 `.active`（薄荷绿实心胶囊）时由 CSS 把 `--ai-ic` 切成纯白。
  `#ai` 分区标题里那枚同 ID 图标没有设 `--ai-ic`，所以一直是默认蓝。
- **明黄发送徽标**（`send_badge()`，40×40）：`#FEE500` 正圆 + `#191919` 折角纸飞机，路径原样保留。
  它就是 `#sd-send` 按钮的脸：按钮仍 34×34、`background:none`，SVG 30×30 居中，禁用态靠 `opacity`/`grayscale`，点击热区与提交中态不变。

图形本身（2026-12-23 起）：sprite 里的 symbol 在 `src/components/icons.json`（每枚的设计说明在 `note`），渐变在 `src/components/parts/VectorDefsVdefs.astro`，发送徽标在 `SendBadgeSvg.astro`。

**渐变必须放在 `.vdefs`**：蓝盾与沙漏的 symbol 在 `display:none` 的精灵里，Chrome/Android 下
`<use>` 的 `url(#id)` 会失效（跟页头精灵那张白脸同源）。所以渐变单独放一个 `position:absolute;width:0;height:0`
的可见 `<svg class="vdefs">`（`vector_defs()`，每页一次），既不复重复也不占位、不影响 CLS。

## 首屏导语：一行静态短句（2026-12-02）

- 文案在 `scripts/i18n.py` 的 `hero_tag`：中文「全球优惠人工核验 · 每日更新」，英文「Verified global deals · updated daily」。
- 构建时 `build_site.py` 只输出 `<p class="hero-tag">文案</p>` 一个真文本节点（SEO 照抓），不再有 `.ht-track` /
  `.ht-copy` 副本与 `.is-long` / `.is-scroll` 标记；app.js 里的暂停点击与宽度测量也一并删除。
- CSS 只保留「单行不折行 + 溢出省略号」：`white-space: nowrap; overflow: hidden; text-overflow: ellipsis`，
  右侧 18px 渐隐遮罩去掉。手机（11.5px）/ 桌面（13px）与 TG 徽标、更新时间仍在同一行，手机 `.hm-long` 已隐藏。
- 旧版是「手机端走马灯」（2026-11-23 上线、11-25 同步到桌面），2026-12-02 按用户反馈整段下线。

## 「直达」按钮指向哪

主按钮默认指向条目自己的 `url`（官方活动页）。
如果条目是从社区原帖抓的（NodeSeek、NodeLoc、linux.do、Reddit、美卡论坛、Doctor of Credit、官方博客公告等），在 `data/deals.json` 里给它加 `source_url`，按钮就改指原帖；也可以在 `source` 字段里直接写原帖链接，构建时会自动识别。
官方活动链接始终保留在展开详情里，不会丢（2026-11-23 起它是一个「点按复制」的按钮，不再跳转：
`button.url-copy` + `data-copy`，跳转仍由上面那颗主按钮负责；详情页顶部按钮下方也加了同样的一行）。

**网址怎么显示**：展示文字一律过 `display_url()`（`urllib.parse.unquote`）还原成中文原字。
像工银环球旅行 Plus 这种中文页面地址，数据里存的就是中文原网址，页面上不会再出现 `%E7%89%A1…` 这种编码长串；
`href`、JSON-LD 与剪贴板写进去的都是 `copy_url()` 出的纯 ASCII 编码形式，粘贴到任何地方都是干净链接。
（英文页的中文 CJK 体检对 `.url-copy` 里的网址文本放行：网址不是待翻译的文案。）

按钮文案跟着去向变：`source_url` 与 `url` 不同时写「原文 ↗ / Source ↗」；确实只有官方活动页可点（包括 `url` 本身就是第三方报道或论坛帖的情形）时写「官网 ↗ / Official ↗」，不再让官方页冒充原帖。构建结束会打印「原文 / 官网」各多少条。

## 推广 / 返佣链接（affiliate）

默认不带推广字段，渲染与以前完全一样。要给某条接推广：

- `data/deals.json` 里加 `"affiliate": true`（或直接加 `"aff_url"`）：有 `aff_url` 时主按钮用它的地址，
  只标 `affiliate` 时退回官方 `url`；
- 卡片主按钮与详情页「前往官方活动页」自动加 `rel="sponsored noopener noreferrer"`，首页卡片「官网 ↗」按钮旁、分类 / 归档目录行的费用胶囊旁、详情页徽标行都挂「aff（全称 Affiliate link）」小标（`rel` 之外必须有肉眼可见的标注），详情页按钮下多一行
  「不增加你的费用」披露；
- `aff_url` 同样过 http(s) 白名单，`javascript:` 这类值会让构建直接失败；
- 对读者的口径同步写在 `/disclosure/` 与 `/en/disclosure/`。

## 第三方 / 风控小徽标（caution）

默认不显示，只有条目自己写了才出：

- `data/deals.json` 里加 `"caution_badge": "谨慎使用第三方机器人"`，英文版另给
  `"caution_badge_en": "Caution: Third-party bot"`（不给英文时退回中文，英文页的 CJK 扫描会拦住）；
- 详情页标题下的徽标行显示一颗暖橙小胶囊（首页卡片第二行只放费用胶囊 + 亮点，不显示；徽标文字不带 emoji），不占额外行高，
  没写这两个字段的条目渲染与以前完全一样；
- 适合第三方 Telegram 机器人、非官方渠道这类「先提醒一句再用」的条目；

## Cookie 同意与合规页

- 页脚「Cookie 设置 / Cookie Settings」打开全站共用的 `assets/js/consent.js` 抽屉（`position: fixed`，零 CLS）；
  选择存在 `localStorage["dh_consent_v1"]`（`necessary / analytics / ads / ts`），并暴露 `window.__dhConsent`
  （`get / has / allows / set / open`）与 `dh:consent-changed` 事件。以后接 GA4 / AdSense 时按
  `__dhConsent.allows("analytics")` / `allows("ads")` 加载即可。
- 2026-12-03 起站内接入 GA4（衡量 ID `G-QJ0YZR8S9P`，写在 `assets/js/consent.js`），零广告脚本；
  `scripts/build_site.py` 的 `CONSENT_REQUIRED = "1"`：未做过选择的 EU/EEA/UK/CH 访客（按浏览器时区粗略判断，
  含 Europe/* 以及亚速尔、马德拉、加那利、休达、塞浦路斯、法国海外省与法属圣马丁）首访自动弹出面板、
  不加载 GA4，等明确同意；其余地区未做选择时默认加载 GA4，随时可在「Cookie 设置」里关掉。
- 隐私政策（`/privacy/`、`/en/privacy/`）覆盖 GDPR 与 CCPA/CPRA 条款；事实口径跟实现一致，
  改实现时同步改 `scripts/i18n.py` 的 `LEGAL_PAGES` 与 `LEGAL_UPDATED`。

## SEO 口径补充（2026-12-03 审计修复）

- **lastmod / dateModified**：不再每次构建写「今天」。首页取全站条目最近一次核验 / 收录日；分类页取该分类最新核验日；
  指南页取 `max(published, verified)`（与页面 Article 的 dateModified 同一口径，`common.guide_dates()`），
  指南汇总页取各篇里最晚的一天；合规页取 `LEGAL_UPDATED`。
- **hreflang**：指南页与指南汇总页也统一用 `zh-CN`（原先是 `zh-Hans`），与 `<html lang>` 和全站一致。
- **详情页 `<title>`**：`og:title` / `twitter:title` 与 `<title>` 用同一个短标题（英文 ≤ 60 字符、中文按显示宽度 ≤ 34，
  只在标点 / 短语边界收口、括号成对、不加省略号；收短后撞名的退回完整标题），H1 仍是完整标题。
- **meta description**：详情页按语言预算——中文 60–85 字、英文 120–156 字（`_DESC_LIMITS`，`seo_description()` 拼句），
  不合格的**那一条**本次不发布（`check_descriptions()` 返回后走单条暂停，不再拖停整站；手机录入的条目只提示）；
  其余页面（首页 / 分类 / 指南 / 汇总 / 归档 / 合规）按 156 字上限按整句收短（`fit_description()`），构建扫产物（`check_page_descriptions()`），超长直接失败，短于 120 字只提示。
- **截止日**：截止年份与今年不同时页面上带年份（「2028年7月6日 截止」/「Ends Jul 6, 2028」）。
- **已结束条目的 value_num**：`maintain_deals.py` 不再改写成 0；排序 / 排名 / 金色价值样式按 `status` 处理
  （`common.value_num_live()`），条目延期恢复进行中时价值自动回来。
- **404**：只保留 noindex（去掉 canonical 与 hreflang）；`/en/…` 路径由页内一段小脚本把同一批元素换成英文。
- **IndexNow**：`indexnow_submit.py` 默认只推 sitemap 里 lastmod 有变化的 URL（基线：`--since <git 版本>` →
  `reports/indexnow-last.json` → git HEAD），`--all` 推全站；www / http 一律改写成 `https://bricksub.com/`。
- **中英一致性**：`validate()` 会对标题 / 价值 / 亮点里的金额、百分比、流量与优惠码做启发式比对，只警告不阻断
  （`python3 scripts/build_site.py --facts` 打印全部）。价值胶囊早已下线，2026-12-08 起「英文 ≤18 字符」与「中英 ≈$ 必须一致」
  两条旧硬校验也降为 warning（`::warning` 注解），不再停建。
- **截止时间口径**：截止日统一按北京时间 23:59 计（`common.compute_status` 与 `priceValidUntil` 的 `+08:00`），
  `end < 北京今天` 才归档。美区 / 欧区按当地时间截止的活动会比当地早 7–18 小时被标为已结束
  （实测：欧洲约 7–8 小时、美东 13 小时、美西 16 小时，如 `end=2026-12-31` 的洛杉矶活动在北京 2027-01-01 00:00 归档，
  当地还差 16 小时）。数据里只有日期、没有时区，这是现行口径，不改。
- Cloudflare 开着代理与 Email Obfuscation 时会改写页面里的邮箱（`/cdn-cgi/l/email-protection`），这是 Cloudflare 面板设置，不在仓库里。

## 日常维护

环境要求：Python >= 3.12（GitHub Actions 用 3.12）。构建依赖 `pillow==13.0.0`、`rjsmin==1.3.0`、`pyyaml==6.0.3`（工作流已锁版本）；缺 rjsmin 时 JS 不压缩，缺 Pillow 时图标退化为字母块。

```bash
python3 scripts/md_deals.py         # content/deals/*.md → deals.json / deals_en.json（改过 md 才需要，但先跑无副作用）
python3 scripts/maintain_deals.py   # 先维护数据（去重 / 标记到期 / 归档，过期条目永久保留）
python3 scripts/build_site.py       # 再生成中英两个页面（会顺便把新域名图标下载成 assets/fav/*.webp）
```

去重默认只报告、不删除；确认清单后加 `--dedupe` 才会删，并同时写 `data/redirects.json`、清 `data/deals_en.json` 里对应的 id。
`build_site.py` 先复制到 `build/stage/` 构建，全部校验通过才把产物换入根目录；失败时线上产物不动。

### Astro 页面层（2026-12-23 起）

- **全站 HTML 都由 Astro 出（同日完成全量移植）**：五类页面（首页、分类页、详情页、指南合集页、指南文章页，中英各一套）的外壳是
  `src/templates/{HomePage,CategoryPage,DealPage,GuidesIndexPage,GuidePage}.astro`；其余所有版式都在 `src/components/parts/`：
  卡片（`CardArticle` / `CardDetailBody` / `JumpCard*`）、首页分区（`Module*`、`HomeHotBoard`）、分类页（`Category*`、`CatRow*`）、
  详情页（`Deal*`、`DpWhen*`、`PeriodBlock*`、`PlatBadges*`、`VoteBar*`）、指南正文块（`GdBlock*`、`GdToc*`、`GameToc*`、`Guide*`）、
  指南合集（`Gi*`、`GuidesIndex*`）、eSIM 二维码工具（`EsimQr*`）、页脚 / 顶栏（`LegalFooter*`、`IcpFooter*`、`DpGuidesPill*`、`TopTg*`……）、
  图标（`IconI`、`Icon3dIc3d`、`Sprite` + `src/components/icons.json`），以及整页组件 `ArchivePage`、`LegalPage`、`LinksPage`、`LinkbioPage`、
  `NotFoundPage`、`RedirectPage`、`EsimCountryPage` / `EsimDurationPage` / `EsimHubPage`。组件名 = 填数据的 Python 函数 + 根元素 class，
  文件头注释写着来源函数。路由只有 `src/pages/[...route].astro`（按模型的 kind 选模板 / 组件树）与 `src/pages/404.astro`。
- **Python 只出数据**：`build_site.py` / `esim_pages.py` 里每段版式都换成 `H("组件名", 属性=值…)`（`scripts/view.py`），
  它返回占位串，原有的拼接 / join / 条件逻辑照旧；`emit_page()` / `emit_tree()` 落盘前把占位串还原成纯 JSON 树写到 `build/astro/models/`，
  `src/components/H.astro` 按树渲染。每个属性的种类记在 `src/components/parts/_meta.json`：`text`（原来的 `{e(x)}`，交给 Astro 转义）、
  `html`（子树）、`attr_e` / `attr_raw`（属性值）、`spread`（属性表，`al()` / `tt()` 直接返回 `{名: 值}`）、`raw`（整段 `<script>` / `<style>` 原文）、`data`。
  全部页面登记完后 `render_astro_pages()` 跑一次 `astro build`，把 HTML 按原路径写回（`404.html` 在根目录），之后 `check_en_pages` /
  `check_descriptions` / `check_page_descriptions` / JSON-LD 体检 / `check_schema.py` / `check_titles.py` / `check_brand_titles.py` 照旧读这些文件，失败照旧不换入。
  html 位置的字符串若还带标签，构建日志会打「Astro 迁移体检」并写 `reports/view-audit.txt`（应为零）。
- **首页卡片详情**（`data/details/<lang>-<cat>.json`）：`cut_home_details()` 把卡片的详情子树切出来，`render_fragments()` 先单独跑一次小的
  astro build 渲染成 HTML 片段再写 JSON（内容哈希进首页 `data-details`）。片段由 Astro 渲染，所以与 Python 时代的字符串 DOM 相同、字节不同
  （`<use …></use>`、属性间空白、`&#39;`），对比时用 `compare_builds.py --html-json`。
- **原文直出（`R()`）**：内联 `<script>` / `<style>`、AdSense 与全部广告格 / 广告卡函数（`adsense_head`、`ga_unit`、`home_ad_card`、`cat_ad_row`、
  `text_ad_card`、`ad_banner_link`、`detail_ads_html`、`guide_page_ads_html`、`guide_ad_items`、`gi_ads_tpl`）、Cookie 同意（`consent_js`、`consent_css_link`）、
  `cf_analytics_head`、JSON-LD 文本，仍在 Python 里原样拼好，用 `R()` 交给 Astro 逐字节输出（`set:html`，`compressHTML: false`）；
  广告屏蔽守卫与 Cookie 同意逻辑与以前逐字相同（AdSense 仍关闭）。脚本里用 JS 拼的那段图标（`icon_markup()`）同理留在 Python。
- `scripts/esim_pages.py`（不在每日工作流里）同样只出视图模型：`B.render_trees()` 先用 Astro 渲染、体检通过才写 `en/esim/**`。
- **生成物不再提交**：页面、sitemap*.xml（esim 分片除外）、搜索索引、`data/details/`、`data/guides.*.json`、`data/deal-ids.json` 都在 `.gitignore`，
  由 CI 现建；`scripts/assemble_site.py` 把站点收集到 `dist/`，工作流用 GitHub Actions 部署（Pages 来源须设为「GitHub Actions」）。
  已发布指南的基线改记 `data/guides-published.json`（`guard_published_guides()` 用，随数据回写）。

本地完整构建：

```bash
npm ci                               # 一次即可（Node ≥ 22，astro 7.5.3）
python3 scripts/md_deals.py
python3 scripts/maintain_deals.py
python3 scripts/build_site.py        # 内含 astro build；产物写回仓库根目录（已 gitignore）
python3 scripts/assemble_site.py     # 收集到 dist/（与线上目录一致）
```

对比两次构建（迁移验收用）：`CLMOW_NOW=2026-12-23T06:00:00+08:00` 钉死构建时刻（`common.now_local()` / `today_local()`），
分别构建后跑 `python3 scripts/compare_builds.py <参考目录> <新目录>`（HTML 按标签 / 属性 / 文本逐 token 比，JSON 按结构比，其余按字节；
加 `--html-json` 时，值是 HTML 片段的 JSON（`data/details/*.json`）按 token 比并单列）。

新增一条优惠：在 `content/deals/` 新建 `<网址名>.md`（手机走 Pages CMS「条目」，字段说明见 `content/deals/README.md`），
中英字段一次写全；跑 `md_deals.py → maintain_deals.py → build_site.py` 三步即可。英文字段没写齐的条目不并入（构建日志会打 `::warning`）。

## 数据源与 CMS 字段（2026-12-08 补充）

- **md 是唯一事实源**：`content/deals/<网址名>.md` 的字段每次重建都会覆盖 `data/deals.json` / `data/deals_en.json` 的同名字段。批量改数据要改 md（脚本也改 md），改完跑 `md_deals.py`；直接改 json 的表单字段会被盖回去。
- 表单外字段仍在 json 里改：`dedup_key`、`added` / `added_at`、`value_expected`、`status`、`origin`。
- 表单留空 = 清空这一项（`md_deals.CLEARABLE`）：截止日、推广链接、风控徽标、口碑、资格 6 字段、平台 / 地区、通信参数。
- **CMS 字段名和 json 是反的**：CMS 的 `url` 是 json 的 `id`（网址名），CMS 的 `link` 是 json 的 `url`（官网链接），CMS 的 `body` 是 json 的 `content`。
“最高 $2,000”这类抽奖或阶梯奖励，请同时填 `value_expected`（实际到手期望值），排行榜按它排序。

## 规则

- 只收录能在官方页面核实的优惠；不确定的字段写「待核实」，并放进风险提示。
- 参与门槛分五类（`cost`，卡片成本胶囊与筛选按钮都按这五档）：
  **真正免费** = 无需先付钱、无需先消费；只有升级或超量才要卡的（如免费额度用完转按量计费）仍算这一档，但 `conditions` 首句要写明；
  **免费试用** = 免费额度或免费期限，但必须先绑定支付方式（含 $0 验卡不扣款）才能领取或使用；
  **需要充值** = 必须先入金、充值或保持余额；
  **需要交易量** = 需先完成消费／交易才能拿到（买机票送 eSIM、买会员送流量、直存门槛都算），不只是达到累计金额；
  **需要邀请条件** = 须持指定卡、会员身份、地区资格或其他特定资格。
  「会员等级」按来源分：靠消费／交易升上去的等级（如 trip.com 会员层级）算**需要交易量**；手里已有的身份或资格（持某张卡、某个会员身份、地区资格）算**需要邀请条件**。
- 过期活动全部保留进归档，不再自动清理：历史条目是 SEO 长尾流量的落地页，也方便对照往年同期活动。
- 英文翻译保留所有优惠码、金额、百分比与限制条件，不做本地化改写（金额仍是原币种）。
  英文页不允许中日文残留：构建结束会扫一遍 `/en/` 与 `/en/d/**`（去掉注释 / script / svg / `data-*` 后的可见文字），
  命中就让构建失败；语言切换徽标「中文」是唯一白名单（`check_en_pages()`）。品牌中文名仍留在 JSON-LD 的 `seller.name` 与搜索索引里，那是数据不是漏翻。
- 详情页底部内链固定「同类相邻 4 条 + 同地区 2 条」，按条目 id 轮转（`related_deals()`），让每个页面都有入链；
  首页 155 个「详情页 ↗」的可见文字保持一致，`aria-label` 带条目标题，读屏与搜索能分清指向哪一条。

## 归档列表页 / 分类目录页 / 替代优惠 / HowTo 结构化数据

- **归档列表页**（`/archive/`、`/en/archive/`，共 2 页）：首页归档区只内联最近 8 条（`RANK["home_archive_cards"]`，手机一页 3 张、桌面 4 张 × 2 页），其余与「查看全部 N 条归档 →」
  都落到这里；列出**全部** `status == "expired"` 条目（按截止时间倒序，无截止日按收录时间），用首页那套可展开的
  `.card`（`app.min.js` 接管折叠与翻页：手机 5 张 / 桌面 8 张一页），点开看门槛 / 地区 / 步骤，展开区里的
  「详情页 ↗」通向 `/d/<id>/`。JSON-LD 为 `CollectionPage` + `BreadcrumbList` + `ItemList`，hreflang 中英互指，
  与首页归档区、分类页底部「查看归档」共同构成归档内链；`sitemap` 分片里成对写入两页。
- **分类目录页**（`/category/<slug>/`、`/en/category/<slug>/`，共 12 页）：分类标题、导语与独立 meta description
  收在 `scripts/i18n.py` 的 `CATEGORY_PAGE`（中英成对，中文 description ≥120 字）；列表只收当前活跃条目
  （`status != expired`），按可预期价值降序、同价值新收录在前，每条带图标、价值、门槛、截止、地区与直达详情页的内链；
  页底是其余 5 个分类的横向切换条。详情页面包屑、JSON-LD `BreadcrumbList` 与页底「查看全部优惠」都指向这里，
  `sitemap.xml` 索引下的分片也写入 12 个 URL（`<lastmod>` 取该分类最新核验日）。
- **已归档详情页的「替代优惠」**：仅 `status == "expired"` 时渲染（`alternative_deals()`），放在标题 / 状态提示之后、
  参与步骤之前，最多 3 条同分类活跃优惠 + 一个直达分类目录页的按钮，避免过期页把人直接送走。
- **详情页 JSON-LD**：只输出 `WebPage` + `Article` + `BreadcrumbList`，不再输出 `Product` / `Offer` / `HowTo`（`check_schema.py` 会核对）。
- **构建时体检**：`scripts/check_schema.py` 扫全部产物（首页、详情页、分类页、归档列表页），每段 `ld+json` 必须是合法 JSON，
  详情页必须有 `WebPage` + `BreadcrumbList`，不通过就让构建失败（`check_jsonld()`）。
  单独体检：`python3 scripts/check_schema.py`（加 `--list` 顺便列出各页结构化数据类型）。
- **内容源体检（2026-12-10，查 bug 报告 P1-2/3/4/5）**——以前这几类错误都是静默的，现在都停构建：
  · front matter 不是合法 YAML（英文值里的单引号要写成两个 `''`，含「: 」的值整段加引号）→ `::error` 带文件与行列；
  · front matter 出现表里没有的键 → 与某个允许键只差大小写 / 连字符 / 一两个字母的按「拼错」直接停
    （允许键：条目的 `md_deals.DEAL_KEYS`、文章的 `md_guides.GUIDE_KEYS`，都是 `.pages.yml` 字段 + 代码会读的附加字段），
    其余没见过的键只 `::warning`；
  · 「字符串列表」字段（条目的 `steps` / `steps_en` / `platform_requirement` / `geo_restriction`，文章的
    `deals` / `related_guides` / `show_in_categories` / `all_deals_in`）的每一项必须是字符串：
    句子里有「: 」没加引号时合法 YAML 会把这一项读成键值对，渲染成 `{'A': 'B'}` 直接上线「怎么参与」，
    现在报文件 + 行号并停构建（2026-12-10，Muse 仓库审查发现）；
  · 已上线的指南这次没生成 / 少了一版（date / verified 写错、正文被清空、英文结构对不上被降级）→ 停构建，
    旧页原样保留。真要让一篇指南下线、改名，先把旧 slug 写进 `content/guides/_retired.txt`
    （一行一个，`_` 开头不会被当成文章读）——指南没有改名跳转表，改名不登记就会停构建。
  · 已在架的条目这次没通过校验被跳过、或有字段没写进去（`end: 2026-2-31`、枚举值写错、英文字段清空）→ 停构建，
    不再出现「CMS 里改了、线上照跑旧值、工作流全绿」（新条目不在此列，仍然只提醒）；
  · 英文页 `<title>` 出现旧品牌「Deal Hunter」→ 停构建（`scripts/check_brand_titles.py`，防整文件提交把「| CLMOW」盖回去）。
