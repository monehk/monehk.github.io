---
title: '[全球]Immunefi Base Everest审计赛：最高$250,000'
url: immunefi-base-everest-audit-comp
category: crypto
link: https://immunefi.com/audit-competition/audit-comp-base-everest/information/
domain: immunefi.com
brand: Immunefi
value: 最高 $250,000
value_num: 250000
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 审计 Base 的 Everest 升级代码，找到 Critical 可解锁 $250,000 奖池，需可运行 PoC 与 KYC
regions: '[全球] 线上审计，需 KYC；受制裁地区除外'
kyc_level: cn_ok
identity_requirement: photo_id
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: '2026-11-19'
end: '2026-12-01'
conditions: 需 Immunefi 账号并完成 KYC（护照或政府证件 + 地址证明）；18 岁以上、非受限地区；只用本地 fork/devnet，提交可运行 PoC；参赛前参与过该代码审计者需项目方许可。
steps:
- 注册 Immunefi 账号，在 Base Everest 审计赛页面读资产范围与禁止事项
- 按官方 pin 的提交搭本地 Everest devnet 或 mainnet fork，开始审计
- 发现漏洞后写可运行 PoC 并在平台提交报告
- 等待 Immunefi 分级与项目方修复，按通知在 7 天内完成 KYC 领 USDC
risk: $250,000 是发现 Critical 时的上限，只有有效且可复现的漏洞才有奖励；报告与结果会公开，代码范围以官方 pin 为准；KYC 未在 7 天内提交可能被没收奖励。
source: Immunefi 官方 Audit Comp | Base Everest 页面（2026-11-23 实读：$250,000 上限、按最高严重度定奖池、135,275 nSLOC、12/1 12:00 UTC 截止、需 PoC 与 KYC、USDC on Base）
last_verified: '2026-11-28'
verified: true
draft: false
title_en: '[Global] Immunefi Base Everest audit: up to $250,000'
value_en: Up to $250,000
highlight_en: Audit Base's Everest upgrade, a Critical finding unlocks the $250,000 pool, and a runnable PoC plus KYC are required
regions_en: '[Global] Online audit, KYC required; sanctioned regions excluded'
conditions_en: An Immunefi account with KYC (passport or government ID plus proof of address); 18 or older and not in a restricted territory; local forks or the official devnet only; a runnable PoC with each report; auditors who worked on the code need the project's permission.
risk_en: $250,000 is the ceiling when a Critical is found, and only valid, reproducible bugs pay; reports and results are published and scope follows the pinned commit; KYC not submitted within 7 days can forfeit the reward.
body_en: 'About 135,275 lines of code are in scope, covering EIP-8430 Base transactions, gas-limit billing, Base-native contracts and deployed OP-derived contracts. The pool is set by the highest-severity valid finding: $250,000 for a Critical, $125,000 for a High, $70,000 for a Medium, $30,000 for a Low and $20,000 if none of those apply, paid in USDC on Base. Every report needs a runnable proof of concept and insight-only reports are rejected; testing on mainnet or public testnets is prohibited, so work on a local fork or the official devnet. The contest closes 1 December 12:00 UTC, results are published 24 December and payment completes 25 December.'
steps_en:
- Create an Immunefi account and read the Base Everest scope and prohibited activities
- Build the pinned local Everest devnet or a mainnet fork and start reviewing the in-scope code
- Write a runnable PoC for any valid bug and submit the report on the platform
- Follow triage and fixes, then complete KYC within 7 days of being asked to receive USDC
source_en: 'Immunefi official Audit Comp | Base Everest page (read 23 November 2026: $250,000 ceiling, pool set by highest severity, 135,275 nSLOC, 1 December 12:00 UTC close, PoC and KYC required, USDC on Base)'
brand_en: Immunefi
---
覆盖约 135,275 行代码，含 EIP-8430 Base 交易、gas 限额计费、Base 原生合约与已部署的 OP 派生合约。奖池按最高有效漏洞定档：Critical $250,000、High $125,000、Medium $70,000、Low $30,000，无有效漏洞则 $20,000，以 Base 上的 USDC 发放。必须提交可运行的 PoC，Insight 类报告不收；禁止对主网或公共测试网测试，只能用本地 fork 或官方 devnet。12/1 12:00 UTC 截止，12/24 公布结果，12/25 打款。
