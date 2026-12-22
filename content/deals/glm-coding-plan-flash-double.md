---
title: '[全球/中国区]GLM Coding Plan双倍Flash用量：GLM-5.3-Flash积分减半（11/24–12/24）'
url: glm-coding-plan-flash-double
category: ai
link: https://docs.bigmodel.cn/cn/coding-plan/overview
domain: z.ai
brand: Z.ai
value: GLM-5.3-Flash 等效额度×2
value_num: 20
cost: 需要充值
value_tier: mid
utility: false
backlogged: false
highlight: 活动期内 GLM-5.3-Flash 抵扣系数全砍一半（输入2.3→1.15、缓存0.56→0.28、输出8→4），Lite/Pro/Max 自动生效、不用领码；套餐积分上限不变，等于同样的钱跑两倍 Flash
regions: '[全球/中国区] 国际站 docs.z.ai、国内站 bigmodel.cn，套餐与可用工具一致'
kyc_level: cn_ok
identity_requirement: phone
funding_requirement: purchase
platform_requirement:
- web
- windows
- macos
- linux
geo_restriction:
- GLOBAL
start: '2026-11-24'
end: '2026-12-24'
conditions: 需已订阅 GLM Coding Plan（Lite/Pro/Max 任一），在官方支持的工具（Claude Code、OpenCode 等）里调用才走套餐额度；自动生效不用领码；第三方客户端直连 API 不参与；活动到期恢复原系数。
steps:
- 确认账号已订阅 GLM Coding Plan，并在支持的工具里按接入指引配好模型
- 把日常写码/补测试的模型切到 GLM-5.3-Flash，定方案与审查留给 GLM-5.4
- 到「用量统计」看积分消耗是否按减半后的系数扣
- 把重活排到非高峰时段（避开周一至周五 14:00–18:00），两档五折叠加
risk: 只对 GLM-5.3-Flash 生效，GLM-5.4/5.3 系数不变，别把 Flash 当旗舰用；额度只在指定工具内抵扣，自己写脚本直连 API 要另付；活动 12/24 结束且无续期公告；积分按 5 小时滚动窗口刷新，用完要等窗口。
source_url: https://docs.z.ai/devpack/overview
source: 智谱官方文档 2026-11-27 实读（Coding Plan 套餐概览：『限时活动：11 月 24 日至 12 月 24 日，调用 GLM-5.3-Flash 所产生的消耗全部按原抵扣系数的 50% 结算，即可用额度为原来的 2 倍』；积分表 2.3/0.56/8 划改为 1.15/0.28/4；非高峰五折、高峰周一至周五 14:00–18:00）+ docs.z.ai 英文版同条 + GLM-5.3-Flash 模型页（活动期内额度为原来 2 倍）
last_verified: '2026-11-27'
verified: true
draft: false
title_en: '[Global/China] GLM Coding Plan double Flash quota: GLM-5.3-Flash credits halved (11/24-12/24)'
value_en: Twice the effective GLM-5.3-Flash quota
highlight_en: Through the promotion GLM-5.3-Flash is charged at half its normal credit multipliers (input 2.3 to 1.15, cached 0.56 to 0.28, output 8 to 4) on Lite, Pro and Max automatically, so the same plan runs twice the Flash usage
regions_en: '[Global/China] docs.z.ai for the international site and bigmodel.cn for the China site; same plans and supported tools'
conditions_en: An active GLM Coding Plan (Lite, Pro or Max) is required, and calls must go through the officially supported tools to spend plan credits. The discount applies automatically with no code, direct API calls outside those tools do not qualify, and multipliers return to normal after the promotion.
risk_en: Only GLM-5.3-Flash qualifies; GLM-5.4 and GLM-5.3 keep their multipliers, so do not treat Flash as the flagship. Credits only work inside the supported tools, and scripts calling the API directly pay separately. The promotion ends December 24 with no announced extension, and credits refresh on a rolling five-hour window.
body_en: 'GLM Coding Plan charges GLM-5.3-Flash, including the visual-understanding MCP, at 50% of its normal multiplier from November 24 to December 24: input 2.3 to 1.15, cached input 0.56 to 0.28, output 8 to 4. Plan ceilings stay the same (Lite 2,000 per five hours and 10,000 a week, Pro 12,000 and 60,000, Max 28,000 and 140,000), so the same credits buy twice the Flash usage. Official estimates: at a 95% cache hit rate Lite goes from roughly 146-292 million Flash tokens a week to 292-584 million, Pro to 1.75-3.51 billion and Max to 4.09-8.19 billion. Off-peak calls were already charged at half and stack with this, and peak hours are Monday to Friday 14:00-18:00 UTC+8.'
steps_en:
- Confirm the account has a GLM Coding Plan and a supported tool is configured per the official guide
- Point day-to-day coding and test writing at GLM-5.3-Flash, leaving planning and review to GLM-5.4
- Watch the usage page to confirm credits are deducted at the halved multipliers
- Schedule heavy work off-peak, outside Monday to Friday 14:00-18:00 UTC+8, to stack both 50% discounts
source_en: 'Zhipu official documentation read on 2026-11-27 (Coding Plan overview: "Limited-Time Offer: From November 24 to December 24, all usage of GLM-5.3-Flash will be charged at 50% of the original quota consumption rate, effectively doubling your available quota"; multiplier table struck through 2.3/0.56/8 and set to 1.15/0.28/4; off-peak 50% and peak Monday to Friday 14:00-18:00 UTC+8) plus the docs.z.ai English version and the GLM-5.3-Flash model page'
---
GLM Coding Plan 把 GLM-5.3-Flash（含视觉理解 MCP）的积分抵扣系数在活动期内全部按 50% 结算：输入 2.3→1.15、缓存命中 0.56→0.28、输出 8→4，套餐积分上限不变（Lite 每 5 小时 2,000 / 每周 10,000；Pro 12,000 / 60,000；Max 28,000 / 140,000），同样的额度能换两倍 Flash 用量。官方估算缓存命中 95% 时，Lite 每周 Flash 可用量从约 1.46–2.92 亿 Tokens 提到 2.92–5.84 亿，Pro 提到 17.54–35.10 亿，Max 提到 40.94–81.90 亿。非高峰时段本就按五折扣，可与活动叠加；高峰为周一至周五 14:00–18:00（UTC+8）。
