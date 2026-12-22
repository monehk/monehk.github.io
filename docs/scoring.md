# 分类排序规则（2026-11-21 一期上线，2026-12-08 改为分层排序）

本站的分类列表顺序只在构建时计算，前端永不重排。分数不对外显示，只在
`python3 scripts/build_site.py` 每次构建写的 `reports/score_explain.csv`（内部回测表）
与 `--explain` 的 `build/score_debug.csv` 里可见。
来源：Hark 五轮定稿 + 318 条真实数据标定（原始评估见 `hark-scoring/打分与赞踩-评估结论.md`，
契约见 `docs/votes-api.md`）。

## 公式（2026-12-08 起：分层排序，替换旧乘法公式）

```
S = 1000 − tier×100 − VB×150 + soon×8 + U×4 + Vote

（2026-12-08 起上面这些系数、各档分值、多样性限额与首页卡片数都在 content/settings/ranking.yml，Pages CMS「排序设置」可改；数字为默认值，缺项或非法值按默认。）

tier = 成本档 + 实名档 + 远地区 + 过期 + 口碑；积压难通过或口碑「差」→ 99（排到本分类最后）
  成本档   cost：真正免费 0 / 免费试用 1 / 需要邀请条件 2 / 需要充值、需要交易量 3（未填按 2）
  实名档   kyc_level：none、cn_ok 0 / cn_ok_extra 1 / foreign_only 2（未标按 1，构建告警）
           英文站（lang="en"）一律 0：读者遍布全球，不奖不罚
  远地区   仅 eSIM：scope_factor < 0.85（港台日韩新马以外的单国区）记 1
  过期     last_verified 超 90 天或缺失记 1
  口碑     reputation：正常 0 / 有争议 2 / 差 → 99
VB   = 价值档 value_tier：high 0 / mid 1 / low 2 / unknown 3（「估不出」排在低档之后）
       每档抵 1.5 个门槛档：高价值可越过 1 个门槛档，越不过 2 个
soon = 有 end 且剩 1–7 天记 1（当天到期、已过期不加）
U    = utility 刚需（布尔）
Vote = [全站有效票 ≥100] · [单条 n ≥10] · clamp(10 · (u − 0.7·n)/(n + 10), −5, +3)
       只在同档内微调，跨不了价值档
```

排序键：`(-round(S,1), -added_at, id)`，同分新收录在前。中文站与英文站各排一份
（分类页、首页分区、搜索分都按语言分别计算）。

字段都在 Pages CMS 条目表单里，标「影响排序」：成本门槛、实名档、价值档、刚需、
积压难通过、口碑。口碑只影响排序，页面不显示；页面风险位只写官方出处，论坛、
App Store、评论站只作线索。口碑标记建议每季度重扫一次。

### Vote 的双重门槛

- **全站门槛 100 票**：全站有效票不到 100 时 Vote 恒为 0。
- **单条门槛 10 票**：单条 n < 10 同样记 0。
- **夹紧到 [−5, +3]**：只能在同一门槛档、同一价值档里挪名次。
  当前快照为 0 票（`data/votes_snapshot.json`），所以线上排序暂时与 Vote 无关。

**首页只内联前 24 条**：首页的 6 个分类 module 各只放排好的前 24 条（再并入四个聚合
分区用到的条目），其余全部由分类目录页 `/category/<slug>/`（英文 `/en/category/<slug>/`）
承接，模块底部那颗「查看全部 N 条 · 分类名 →」就是入口。搜索仍覆盖全库。

**内部回测表**：每次 `python3 scripts/build_site.py` 都会写 `reports/score_explain.csv`
（id、标题、分类、tier、cost_t、kyc_t、far、stale、backlog、VB、soon、U、vote、S、分类内名次；
按中文站口径）。它不进 sitemap、不被任何页面链接、也不进仓库。改排序前先做影子回测，
把六类中英前 20 名新旧对一遍，只有预期差异才上线。

**多样性护栏**：每个分类前 10 条里，同一服务商（`provider` 字段优先，否则归一化域名）
最多 2 条；超出的顺延到第 11 位起（紧接前 10 条之后，仍按分数先后）。

顶部四个聚合分区保持原规则：最新收录=added_at 降序、高价值榜=value_expected、
即将截止=end 升序、抽奖=上限金额；它们不受本公式影响，也不带赞/踩按钮。

## 数据标定口径

### kyc_level（谁能办）

| 值 | 实名档 | 含义 |
|---|---|---|
| `none` | 0 | 免 KYC，邮箱 / App 注册即可 |
| `cn_ok` | 0 | 大陆身份证或护照线上可过（含香港 / 澳门数字银行、iFAST 英国、Starryblu、UUPAY） |
| `cn_ok_extra` | 1 | 大陆证件可过，但另需海外手机号 / 海外 IP / 学生认证 / 海外卡 / 特定市场 App |
| `foreign_only` | 2 | 需 SSN / ITIN / 当地税号（Steuer-ID、TIN）/ 英国 eVisa·BRP / 当地居留、地址证明、长期居住，或只能线下入境办理 |

Jun 补充的三条口径：

1. 德国税号、菲律宾 TIN、UK eVisa / BRP 等大陆普通用户很难拿到的证件 → `foreign_only`；
   马来西亚税号这类低门槛可线上办的 → `cn_ok_extra`（无需其他海外条件时可 `cn_ok`）。
2. 需要「线下入境办理、当地长期居住 / 地址证明、或长居后才能拿到」的本地证件 / 税号
   → `foreign_only`。
3. 条款要求当地居留、或正文 / 风险里写了「可能抽查居留许可证 / 地址证明」的银行与卡片
   → `foreign_only`。2026-10 起外区 Wise（护照国与注册居住国不一致时抽查居留许可、
   ≥90 天长签、UK eVisa）、Revolut（要求当地合法居留证明）、N26（清退无 EEA 居留的云开
   用户）都按此处理，risk 里已补一句提示。

### vowifi（仅 esim）

`true` 运营商官方确认这张卡 / 这个套餐支持 Wi-Fi Calling；`false` 官方明确不支持；
`unknown` 含号但未确认（计分按 false）；`n/a` 纯流量、无号码（不显示标签）。
App 内 VoIP（Saily 等）标 `false`，不给 U；社区说法只算 `unknown`。
只在详情页显示事实标签，收起态卡片不显示。

### eSIM 9 维通信参数（`deals.json` 字段）

2026-11-21 起，含号 eSIM 在 `deals.json` 里逐条写齐 8 项，详情页事实区直接由字段渲染
（`esim_comm_facts()`），不再只靠正文叙述：

| 字段 | 取值 | 口径 |
|---|---|---|
| `has_number` / `phone_number` | bool / `"+852"` | 运营商原生号码（不是 App 内 VoIP 号）与号段国码 |
| `cn_roaming` | true / false / `"unknown"` | 能否在中国大陆接入漫游网络（语音/短信） |
| `free_sms_roam` | 同上 | 在大陆收短信是否免费（含 VoWiFi 通道） |
| `vowifi` | `"true"` / `"false"` / `"unknown"` / `"n/a"` | 仅官网或实测明确时给 true/false |
| `long_term_keep` | bool / `"unknown"` | 号码能否长期保留（试用号、游客卡为 false） |
| `annual_keep_cost` / `_en` | 字符串 | 每年最低维护成本，带货币、周期与充值档位 |
| `online_activation` | `cloud` / `partial` / `on_site` / `on_arrival` | 云开 / 部分线上 / 需到店 / 需落地 |
| `local_kyc` | bool / `"unknown"` | 是否必须当地证件或实名 |
| `euicc_compat` | `works` / `partial` / `blocked` / `whitelist` / `"unknown"` | 第三方实体 eUICC（eSTK / 9eSIM 等）能否写入：`whitelist` 是运营商走 EID 白名单，`blocked` 是明确屏蔽或写不进 |

`comm_note` / `comm_note_en` 写明该条的关键限制（如「VoWiFi 只限本国」），`comm_source`
留证据页面，`comm_verified` 是核对日期。没有官网依据的项一律 `unknown`，不靠推断。

第 9 维（2026-11-21 应 Jun 要求补）专记第三方可插拔 eUICC：`euicc_compat` 取值同上，
`euicc_note` / `euicc_note_en` 写清楚是哪类卡能写、哪类会被拒，`euicc_source` 留社区实测帖。
EID 号段决定兼容性：eSTK 为 G+D（89049032），9eSIM V3 为 Kigen（89044045），
9eSIM V0 / V0 Max / B1 与多数小白卡是东信和平 ECP（89086030），部分运营商专门拉黑国产号段；
美系与日系运营商普遍做 EID 白名单，中国大陆运营商因 China CI 与机卡锁定也写不进。
同一条只写「有实测」或「有明确限制」，没实测就 `unknown`。

### utility（U，+4）

`U=1` 只给两类：

1. 真正免费且高普惠刚需、可长期白拿的基础设施：免费域名、免费主机 / 容器 / VPS / 云电脑；
2. eSIM **B 案**：含号 + 可线上开通 + 年保号成本 ≤¥100 + 有官方或实测依据能在陆收短信
   （VoWiFi 或漫游收短信都算，App 内 VoIP 不算）。

## 与旧规则的差异

- 2026-11-21 一期：乘法公式 `S = (20 + V + 15·U) × max(0.2, A×E×G×H×T×L) × R_t + Vote + Fresh`，
  替代了 `order_category_deals()` 的 if/else（AI 全球优先、银行按 `is_local_id_bank()` 分两段）。
- 2026-12-08 分层排序：金额连续打分改为价值档，门槛先于金额；去掉 Fresh 与 R_t，
  临期改为 7 天内 +8；缺失 last_verified 不再拿满分；utility 统一为布尔；新增口碑；
  中英站分开排序。影子回测见项目工作记录。
