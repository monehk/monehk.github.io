---
title: '[全球]LangSmith Managed Agents：新升级 Plus 首月免1席（$39/席），托管 agent Beta 可用'
url: langsmith-managed-agents-plus-free-seat
category: ai
link: https://www.langchain.com/pricing
domain: langchain.com
brand: LangChain
value: 首月免1席（$39/席）
value_num: 39
cost: 免费试用
value_tier: low
utility: false
backlogged: false
highlight: LangSmith Managed Agents 把 Deep Agents 跑在 Agent Server 上，带记忆、渠道、沙箱与定时，只对 Plus/Enterprise 开放；12月7日至31日新升级 Plus 首月免1席，免费月结束后按实际席位数从该日起按比例计费，模型调用默认自己付。
regions: '[全球] 官网自助注册（Google/GitHub 登录）、自助月付；官方未写地区限制，大陆能否完成开通未验证'
kyc_level: none
start: '2026-12-07'
end: '2026-12-31'
conditions: 需在12月7日至31日之间新升级到 Plus；Managed Agents 只在 Plus 与 Enterprise 开放，免费 Developer 档没有 Agent Server；BYOC 与自托管只对 Enterprise 开放；模型商 API key 自备或走 LLM Gateway；部署文档的模板流程列了「add a payment card」，升级页本身未走一遍。
steps:
- 用 Google 或 GitHub 登录 smith.langchain.com，在 Plans and Billing 把 Developer 升级到 Plus（$39/席/月）
- 在 12月31日 前完成升级，首月账单少算 1 个席；免费月结束后按实际席位数从该日起按比例出账
- 零代码路径：在 LangSmith Studio 用自然语言描述 agent，Chat 起草配置，逐项确认后保存即部署
- 代码路径：uvx --from managed-deepagents mda init my-agent，uv sync 后填 .env，再 uv run mda deploy
- 在账单页核对实际金额，并把免费月结束日设成提醒
risk: '首月后自动按 $39/席/月计费，免费月只免 1 个席，之后按实际席位比例出账；模型费不在席位费里，默认 BYOK 走自己的 provider 账单；官方对促销两套说法，以结算页为准。'
source_url: https://docs.langchain.com/langsmith/changelog
source: LangSmith Cloud changelog（Administration 栏：New Plus upgrades from December 7, 2026 through December 31, 2026 include one free seat for the first month…）；LangSmith 定价页（Plus $39/席/月、10k base traces、1 LSU = $1、Plus 卡「Free for new users till end of year」蓝条）；发布博客 2026-12-09《Introducing LangSmith Managed Agents》（free access to Plus for all new subscribers through the end of the year）；Managed Agents 产品页（Plus and all Enterprise plans 门槛、渠道、沙箱、dreaming）；docs 的 CLI 参考、部署页、渠道页、per-user heartbeat 页、BYOC 与自托管页；2026-12-10 逐页读取
last_verified: '2026-12-10'
verified: true
draft: false
title_en: '[Global] LangSmith Managed Agents: one free Plus seat for the first month'
value_en: '1 seat free for month 1 ($39/seat)'
highlight_en: 'LangSmith Managed Agents runs the Deep Agents harness on Agent Server with memory, channels, sandboxes and schedules, open on Plus and Enterprise only; Plus upgrades from 7 to 31 December 2026 include one free seat for the first month, the invoice then bills the full seat count prorated, and model calls are yours to pay.'
regions_en: '[Global] Self-serve sign-up (Google or GitHub login) and monthly billing on the website; no regional limits stated, and opening and paying from the mainland is unverified'
conditions_en: 'Upgrade to Plus between 7 and 31 December 2026; Managed Agents is open on Plus and Enterprise only, and the free Developer plan has no Agent Server; BYOC and self-hosting are Enterprise only; bring a model provider key or route through LLM Gateway; LangSmith''s deploy docs list "add a payment card" in the Studio template flow, though the upgrade itself was not walked through.'
risk_en: 'After the first month it bills $39 per seat a month, and the free month covers one seat only, with later seats charged pro rata; model costs sit outside the seat fee and use your own provider billing by default; the two official descriptions of the promo disagree, so trust checkout.'
body_en: 'LangChain released LangSmith Managed Agents in beta on 9 December 2026. It packages the Deep Agents harness with LangSmith Agent Server so an agent gets durable threads, memory, channels, sandboxes, schedules and tracing without you running the infrastructure, and it is available on the Plus plan and on all Enterprise plans. Upgrades to Plus made between 7 and 31 December 2026 include one free seat for the first month; from then on the invoice bills the full seat count prorated from the date the free month ends, and a Plus seat also brings 10,000 base traces a month and one Small serverless Agent Server. Model calls are separate and by default use your own provider key, while platform usage is metered in LangChain Standard Units at $1 per LSU, with Sandboxes at 8 LSU included, extra Agent Servers billed by resource time and traces past the allowance billed as they come. You can prototype in LangSmith Studio by describing the agent in plain language, or scaffold a project with the mda CLI and deploy with mda deploy; BYOC and self-hosted LangSmith need an Enterprise plan.'
steps_en:
- Sign in at smith.langchain.com with Google or GitHub and upgrade Developer to Plus ($39 per seat per month) under Plans and Billing
- Upgrade before 31 December 2026 so the first invoice bills one seat fewer; after the free month the invoice bills the full seat count prorated from that date
- 'No code: describe the agent in plain language in LangSmith Studio, review the configuration Chat drafts, then save to deploy'
- 'Code: uvx --from managed-deepagents mda init my-agent, uv sync, fill in .env, then uv run mda deploy'
- Check the real amount on the billing page and set a reminder for the day the free month ends
source_en: 'LangSmith Cloud changelog (Administration: "New Plus upgrades from December 7, 2026 through December 31, 2026 include one free seat for the first month…"); the LangSmith pricing page (Plus at $39 per seat per month, 10k base traces, 1 LSU = $1, the "Free for new users till end of year" banner on the Plus card); the launch post "Introducing LangSmith Managed Agents" of 9 December 2026 (free access to Plus for all new subscribers through the end of the year); the Managed Agents product page (Plus and all Enterprise plans, channels, sandboxes, dreaming); the docs for the CLI, deploy, channels, per-user heartbeat, BYOC and self-hosting; all read on 10 December 2026'
---

LangChain 在 2026 年 12 月 9 日发布 LangSmith Managed Agents（Beta）。它把 Deep Agents 框架和 LangSmith Agent Server 打包在一起：持久线程、记忆、渠道、沙箱、定时与追踪都不用自己搭，agent 就能一直跑；开放方案是 Plus 与所有 Enterprise 方案。12 月 7 日至 31 日之间新升级 Plus，首月含 1 个免费席；免费月结束后按实际席位数从那天起按比例出账，一个 Plus 席位同时带来每月 1 万条 base traces 与 1 个 Small serverless Agent Server。模型调用另算，默认用你自己的 provider key；平台用量按 LangChain Standard Units 计费，1 LSU = $1，Sandbox 含 8 LSU，额外 Agent Server 按资源时长计，超出额度的 trace 按量出账。上手可以走 LangSmith Studio 用自然语言描述，也可以 `mda init` 建项目后 `mda deploy`；BYOC 与自托管要 Enterprise。
