---
title: '[全球]NeevCloud：每个认证账号每月1,500分钟免费沙箱（免绑卡）'
url: neevcloud-1500-sandbox-min
category: cloud
link: https://docs.ai.neevcloud.com/release-notes/nov-2026-release
domain: neevcloud.com
brand: NeevCloud
value: 每月 1,500 沙箱分钟（2 vCPU / 4 GB 内全包，含磁盘）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 11 月大版本上线的新免费层：账号完成认证后每月自动到账 1,500 分钟沙箱时长，2 vCPU / 4 GB 以内完全覆盖、沙箱磁盘也免费，预置 Claude Code、Codex CLI、opencode、OpenClaw、Hermes 模板
regions: '[全球] 需完成账号认证（个人KYC），官方写明no card required'
kyc_level: cn_ok
start: ''
end: ''
conditions: 必须是完成认证的NeevCloud账号（个人KYC；企业另有流程）；1,500分钟/月按月重置、不累积；2 vCPU/4 GB以内为核心覆盖规格；空闲沙箱自动暂停、暂停后第一个请求自动唤醒；用超转按量计费。
steps:
- 在 neevcloud.com 注册并完成账号认证（个人流程即可，无需绑卡）
- 进入 Agentic Studio → Sandboxes，确认本月免费额度为 1,500 分钟
- 选一个模板（如 Playwright + Chromium 或 Claude Code）创建沙箱试跑
- 控制台查看剩余分钟，估算长期用量再决定是否付费
risk: 免费分钟数按规格加权，跑大规格沙箱会成倍消耗；KYC 需提交个人资料；按月重置、不结转，闲置会自动暂停但暂停前的消耗照算；平台较新，长期稳定性与数据留存策略需自行确认。
source_url: https://perq.sh/offers/neevcloud-sandbox-free
source: NeevCloud 官方文档 November 2026 Release 说明（2026-11-20 实抓，原文「1,500 free sandbox minutes every month, for every verified account, no card required」）+ perq.sh 目录 2026-11-19 复核
last_verified: '2026-11-20'
verified: true
draft: false
title_en: '[Global] NeevCloud: 1,500 free sandbox minutes every month for verified accounts (no card)'
value_en: 1,500 sandbox minutes a month (2 vCPU / 4 GB covered, disk included)
highlight_en: 'A free tier added in the November release: every verified account gets 1,500 sandbox minutes a month, fully covering sandboxes up to 2 vCPU / 4 GB with disk included, on templates that ship Claude Code, Codex CLI, opencode and OpenClaw.'
regions_en: '[Global] A verified account (personal KYC) is required; the notes say no card'
conditions_en: A verified NeevCloud account (personal KYC, with a separate process for businesses); 1,500 minutes a month without accumulating; 2 vCPU and 4 GB is the covered core size; idle sandboxes pause and the first request wakes them; overage bills as you go.
risk_en: Minutes are weighted by size, so large sandboxes drain them quickly. KYC means handing over identity details. The allowance resets monthly with no carry-over, and sandboxes that pause still consume minutes while awake. The platform is young, so stability and retention policies deserve a look.
body_en: 'NeevCloud''s November 2026 v0.8.1 to v0.9.0 notes add a free tier to Agentic Studio''s Sandboxes: 1,500 sandbox minutes a month per verified account, renewed monthly, with no credit card once the account is verified for new and existing accounts alike and the console showing the remainder. Minutes are weighted by size: sandboxes at 2 vCPU and 4 GB or below are fully covered, smaller ones burn slower and larger ones proportionally more, and sandbox disks cost nothing inside the allowance. The platform ships OpenClaw, Claude Code, Codex CLI, opencode and Hermes templates and supports Docker, a Playwright and Chromium template, snapshots and MCP endpoints.'
steps_en:
- Sign up at neevcloud.com and complete account verification (no card needed)
- Open Agentic Studio, then Sandboxes, and confirm the 1,500-minute monthly allowance
- Create a sandbox from a template such as Playwright + Chromium or Claude Code
- Watch the remaining minutes in the console before committing to paid usage
source_en: 'NeevCloud official November 2026 release notes (read 2026-11-20: "1,500 free sandbox minutes every month, for every verified account, no card required") plus perq.sh directory, re-checked 2026-11-19'
---
2026年11月v0.8.1–v0.9.0发布说明：Agentic Studio的Sandboxes新增免费层，每个完成认证的账号每月1,500分钟沙箱时长，按月续，且「不需要信用卡，完成账号认证即可」，新老账号都适用，控制台可看剩余额度。分钟数按规格加权：2 vCPU/4 GB及以下完全覆盖，更小的烧得更慢，更大的按比例多扣；沙箱磁盘在免费额度内不再收费。平台预置OpenClaw、Claude Code、Codex CLI、opencode、Hermes等模板，支持Docker、Playwright+Chromium模板、快照与MCP端点。
