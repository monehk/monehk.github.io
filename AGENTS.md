# AGENTS.md — CLMOW（公开接手入口）

本仓库是「CLMOW」的全部源码与已发布产物：中文站 <https://clmow.github.io/>，英文站 `/en/`。
纯静态、零后端，`main` 分支经 GitHub Actions 构建（Python 数据 + Astro 页面）后发布到 GitHub Pages。

## 红线（Jun 2026-12-20 交办，每次更新必守）

下面四条优先于本文其余说明与 `docs/` 的任何口径；与旧规范冲突时以本节为准，改站前先对照一遍。

1. **AdSense 保持关闭**：没有 Jun 明确指示，不得开启 AdSense，也不得加任何广告脚本；页面里现有的屏蔽守卫与 Cookie 同意逻辑照旧，不要自行改动或「顺手恢复」。
2. **既有地址不动**：已上线条目的 URL（`/d/<id>/`、`/en/d/<id>/`）与根目录的搜索引擎验证文件（`googleb403ab28aa8c2b3e.html`、`e4ecde03aa1a475c932d455016e9b95b.txt`、`BingSiteAuth.xml` 等）不得改路径、改名或删除，避免老外链与已收录页面失效；条目要下线只走归档，或写进 `data/redirects.json` 做跳转，不删地址。
3. **封面图不被构建覆盖**：`assets/og-cover.jpg`、`assets/og-cover.png`、`assets/og-cover-en.jpg`、`assets/og-cover-en.png`、`assets/links/bricksub-logo.webp` 是 Jun 本人交付的原图，构建脚本不得重绘或覆盖；`?v=` 缓存参数继续按文件内容哈希自动计算（`build_site.OG_IMAGE_VER = asset_ver(...)`），不要改回手工日期常量。
4. **大改动先确认**：改站内结构（目录、路由、专题分节）、删大批页面、或改推送口径（TG 频道 / 群、发布节奏）之前，先向 Jun 说明并拿到确认再推。


## 目录

```
index.html / en/index.html          中英首页（由脚本生成，卡片是真 HTML）
d/<id>/ · en/d/<id>/                每条优惠的中英独立详情页（含归档条目）
category/<slug>/ · en/category/<slug>/  6 类目页（ai / crypto / bank / cloud / esim / software）
archive/ · en/archive/              归档列表页（全部已结束条目，按截止时间倒序）
about|privacy|disclosure/ · en/…    合规页（中英各一份）
content/guides/<slug>.md            **指南文章的源文件**（2026-12-07 起全部指南都在这里，Pages CMS「文章」集合；写法见 content/guides/README.md，渲染见 scripts/md_guides.py）
content/deals/<id>.md               **条目的源文件**（2026-12-07 起全部 806+ 条都在这里，Pages CMS「条目」集合）：每次构建 md_deals.py 按文件覆盖 deals.json 同 id 的表单字段
data/deals.json                     优惠数据（中文，12 项标准字段 + 资格/通信等扩展字段）。**md 是唯一事实源**：表单字段直接改 json 会被下次构建盖回，见下一节
data/deals_en.json                  英文翻译，按 id 一一对应
data/meta.json                      统计与最后更新时间
data/sources.json                   信源分层调度表（P0/P1/P2，含暂停与手动源）；**只存本地 / 私有库 deals-kb，2026-12-02 起已 gitignore，不要提交、不要 git add -f**
scripts/                            common / i18n / maintain_deals / build_site / view / check_schema / plan_round 等
src/                                全站 HTML 版式（Astro）：templates/ 五类页面外壳 · components/parts/ 全部片段与其余整页 · pages/ 路由

## 数据的唯一事实源是 content/deals/*.md

- 条目的一切表单字段（标题、网址名、官网链接、价值、门槛、截止日、资格、通信参数、英文……）都在 `content/deals/<网址名>.md`；每次重建 `md_deals.py` 按文件覆盖 `data/deals.json` / `data/deals_en.json` 的同名字段。
- 所以**直接改 `data/deals.json` 的表单字段，下次构建就被 md 盖回去**。批量改数据一律改 md（脚本也改 md），改完跑 `python3 scripts/md_deals.py` 回写 json。
- 只有**表单外字段**留在 json 里改：`dedup_key`、`added` / `added_at`、`value_expected`、`status`、`origin`。
- 表单里**留空 = 清空这一项**（2026-12-08 起，清单见 `md_deals.CLEARABLE`）：截止日、推广链接、风控徽标、口碑、资格 6 字段、平台 / 地区、通信参数清空后会从 json 里真的删掉；表单没有的字段绝不动。
- **CMS 字段名和 json 是反着的**，对照时别弄反：

  | Pages CMS 表单 | data/deals.json | 含义 |
  |---|---|---|
  | `url` | `id` | 网址名 / 目录名（`/d/<id>/`），发布后不能改 |
  | `link` | `url` | 官网 / 活动页链接 |
  | `body` | `content` | 详细介绍正文 |
  | `aff_url` | `aff_url` + `affiliate: true` | 推广链接（填了自动挂「aff」小标 + `rel=sponsored`） |
docs/                               规则文档：scoring、dedup-key、eligibility-fields、votes-api、apps-script-submit.gs
assets/                             css / js / 本地品牌图标（48×48 WebP）
```

## 构建与发布

```bash
npm ci                              # 一次即可：Astro 7（Node ≥ 22）
python3 scripts/md_deals.py         # content/deals/*.md → deals.json / deals_en.json（先跑）
python3 scripts/maintain_deals.py   # 去重、补 added_at、标状态、归档、写 meta 与 sitemap
python3 scripts/build_site.py       # 生成全部页面（全站 HTML 都由 Astro 组件出）；任一校验不过就构建失败
python3 scripts/assemble_site.py    # 收集到 dist/（CI 用它部署 GitHub Pages）
python3 scripts/indexnow_submit.py # 按 sitemap 分片推 IndexNow（自动排除 /404.html 与临时文件）
```

- **全站 HTML 都在 Astro 里（2026-12-23 起，同日完成全量移植）**：五类页面的外壳在 `src/templates/*.astro`，
  其余所有版式——卡片、分区、胶囊、tab、分页、元信息栏、指南正文各类块、相关列表、面包屑、页脚、弹窗、图标 sprite，
  以及归档 / 合规 / 友链 / `/i/` / 404 / 跳转占位页 / eSIM 比价页的整页——都是 `src/components/parts/*.astro`（一段版式一个组件，
  文件头注释写着由哪个 Python 函数填数据）；图标图形在 `src/components/icons.json`。路由只有 `src/pages/[...route].astro` 与 `404.astro`。
- **Python 只出数据**：`H("组件名", 属性=值…)` 引用组件（视图模型节点），`scripts/view.py` 在落盘前把它还原成纯 JSON 树
  （`build/astro/models/`），`src/components/H.astro` 渲染；`render_astro_pages()` 跑 `astro build` 后按原路径写回，后续校验不变。
  首页卡片详情（`data/details/*.json`）由 `render_fragments()` 先单独过一次 Astro 再写 JSON。
  改版式改 `.astro`；改排序 / 打分 / 文案 / 校验仍改 Python 与 i18n。属性种类（转义文本 / 子树 / 属性值 / 属性表 / 原文）记在 `src/components/parts/_meta.json`，新加组件或属性要同步登记。
- **原文直出（R）**：所有内联 `<script>`、`<style>`、AdSense / 广告格 / 广告卡（`ga_unit`、`home_ad_card`、`cat_ad_row`、`text_ad_card`、
  `ad_banner_link`、`detail_ads_html`、`guide_page_ads_html`、`guide_ad_items`、`gi_ads_tpl`）、Cookie 同意（`consent_js`、`consent_css_link`）、
  `adsense_head`、`cf_analytics_head` 与 JSON-LD 文本都还在 Python 里原样拼好，用 `R()` 交给 Astro 逐字节输出（`set:html`，`compressHTML: false`），
  不许改成组件、不许让 Astro 打包或改写；AdSense 仍关闭。

- `build_site.py` 内含 `validate()`、`check_en_pages()`（英文页不许残留中日文）、`check_descriptions()`（详情页 meta description：中文 60–85 字、英文 120–156 字，不合格的那一条本次不发布，不再拖停整站）与结构化数据体检；数据硬伤先由 `hold_back_broken()` 单条暂停，`validate()` 只做最后一道闸。已下线（2026-12-08）：价值胶囊「英文 ≤18 字符」与「中英 ≈$ 必须一致」两条硬校验，现只打 warning。
- **推送前必须在本地完整跑通一遍构建**：`md_deals.py` → `maintain_deals.py` → `build_site.py` 全部 exit 0 才许 `git push`；构建不过不许推（2026-12-14 教训：一个英文撇号弄坏 YAML，失败提交 e30861f 直接触发全站失败告警邮件）。写 `body_en` 等含撇号的英文 YAML 字段时用双引号包整串或改用 `>` 块标量。
- 产物（`index.html`、`en/`、`d/`、`en/d/`、`category/`、`en/category/`、`archive/`、`en/archive/`、`guides/`、合规页、`data/search-index.zh.json`、`data/search-index.en.json`、`data/details/<lang>-<cat>.json`（首页卡片详情，展开时按需 fetch）、`data/guides.<lang>.json`（指南搜索 / 专题筛选数据）、`data/deal-ids.json`、`sitemap.xml`、`sitemap-N.xml`）**2026-12-23 起不再提交**（见 `.gitignore`）：`main` 推送触发工作流现建，`scripts/assemble_site.py` 收集到 `dist/` 后用 GitHub Actions 部署（仓库 Pages 来源须为「GitHub Actions」）。`data/meta.json`、`data/guides-published.json`（已上线指南基线）照旧提交。搜索索引这两份 JSON 是首页搜索弹窗按需 fetch 的数据源（首页只挂 `/data/search-index.<lang>.json?v=<内容哈希>`），漏提交会让页面请求到旧索引。
- 巡检取本轮计划：`python3 scripts/plan_round.py --json`；结束时用 `--mark-hit` / `--mark-done` / `--mark-zero` 回写 `data/sources.json`（该文件不进公开仓库，回写后同步到私有库 `deals-kb`；本地副本缺失时 `plan_round.py` 会自动回退读 `../deals-kb/data/sources.json`）。
- **不要删除**根目录 `googleb403ab28aa8c2b3e.html`（Google Search Console 验证）与 `e4ecde03aa1a475c932d455016e9b95b.txt`（IndexNow key）。
- 不要提交 `reports/`（内部回测表）与 `scripts/__pycache__/`。

## 改动规则

- 收录口径、字段、门槛分类、区服区分、eSIM 9 维、SEO 与校验口径**只在 `README.md` 与 `docs/` 维护**；本文件不复写，冲突时以它们为准。
- 改数据后必须重跑构建；英文缺字段会回退中文，构建会打印「缺少英文翻译」清单，请补齐 `data/deals_en.json`。
- **中文 `title` 的空格边界**：中文与英文 / 数字 / 标点之间不加空格（`[美区]Clear Street券商3%现金配比：最高$10,000`）；纯英文单词之间留单个空格（`Google Cloud`、`U.S. Bank`、`Drei eSIM`、`Bill Pay`）；**英文词 / 品牌后接数值时留一个空格**（`eSIM 3–7天`、`Talkmobile 150GB`、`Capital One 360 Checking`、`Verizon 30天`、`AED 400`、`Gemini 3.1 Pro`）。数字 + 单位仍连写不拆（`1GB`、`500MB`、`1USDT`、`24h`、`30+`、`1C2G`），常见型号 / 缩写 / 版本号 / 优惠码不动（`B2B`、`Web3`、`S3`、`v2`、`H100`、`3D`、`4G`、`5G`、`iOS18`、`MI300X`、`IPv4`、`Qwen4-Max`、`GLM-5.3-Flash`、`MAKE400`）。英文站 `data/deals_en.json` 的 `title` 照常使用英文空格。
- **文案精炼（强制）**：`content` 写短句精炼、目标约 100–220 字（复杂阶梯奖励、多维 eSIM 参数可酌情略长，但不得有废话）。禁播报腔前缀（「官方活动页（2026-11-xx 实读）：」「官网写明」式整段广播），禁重复「开始及截止时间」已单独展示的起止日期套话；多条硬事实用分号或短句并列，不用连篇连接词。`conditions` 约 40–100 字，只写参与前提与硬门槛。
- **`regions` 只写简明区服**：格式 `[区标] 简明地区 + 核心地域限制`，一般 6–25 字（国家/州清单本身即限制时可略长），**禁**把参与条件、开户步骤、KYC 材料清单整段搬进 `regions`，那些放 `conditions`。
- 压缩必须是**无损**的：金额档位、返现比例、截止日期、优惠码、SSH/端口/IP/Docker 限制、eSIM 9 维参数（含号 / 漫游 / VoWiFi / eUICC）、资格门槛（税号 / eVisa / 居留抽查等）一律不得删减或改写数值。
- 归档条目永久保留，不清理；归档页的替代推荐与 JSON-LD 由构建自动生成。
- **指南正文不用表格**：对比信息写成「条目名领头 + 小标签」清单（`list` 块；旧的 `table` 数据块已由构建器渲染成同一套清单，不再输出 `<table>`）——手机版表格会直接藏掉后两列，列里的信息等于没写。

## 真实性 6 条

1. 已实现与计划分开，未上线的不要写成已上线。
2. 只收录能在官方页面核实的优惠；不确定的字段写「待核实」并放进风险提示。
3. 严禁编造优惠、金额、截止日或链接。
4. 区分区服（美区 / 英区 / 德区等）与币种，不同区服分别核验，不合并。
5. 被否决或已归档的方案不要当成现行做法。
6. 代码与数据现状优先于文档描述；发现矛盾先标记，不擅自选。

## 接手顺序

`AGENTS.md` → `README.md` → 需要的 `docs/` → 核对 `data/` 与 `scripts/`。
先输出：项目理解、当前阶段、不可擅改的规则、文档与代码不一致处、最重要待办、建议下一步。
**在维护者确认理解正确之前，不改代码、不推送。**

## 私有知识层

决策原因、当前进度、交接记录与内部运营信息在私有仓库 `vvotzs/deals-kb`（需被授权才能读取）。
公开仓库只保留公开安全的规则与构建信息。
