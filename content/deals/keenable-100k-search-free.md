---
title: '[全球]Keenable搜索API：每月10万次免费、免绑卡（超量$4/千次）'
url: keenable-100k-search-free
category: ai
link: https://keenable.ai/pricing
domain: keenable.ai
brand: Keenable
value: 每月 100,000 次请求（超量 $4/千次）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 给 AI 智能体用的实时搜索 + 网页抓取 API，每个组织每月 10 万次免费、不用绑卡，超量才按 $4/千次计费（折算约 $400/月）；带官方 MCP server，Claude Code / Codex 这类客户端可直连
regions: '[全球] 注册即用，免费额度按组织每月重置；卡只用于买额度和自动充值'
kyc_level: none
start: ''
end: ''
conditions: 免费额度100,000次/月、按组织计、每月在建组织那天重置；建Key后默认10 RPS、无小时上限；用完后/v1/search返回402，直到买额度或重置；不绑卡也能一直用免费额度；学术项目可申请每月10万额外credits，创业项目$5,000 credits需申请。
steps:
- 打开 keenable.ai/pricing 点 Get Free 100K requests，注册并建组织
- 在控制台创建 API Key（无需绑卡）
- 按 docs.keenable.ai 的 quickstart 调一次 /v1/search 验证额度
- 需要给 Claude Code / Codex 用时接 https://api.keenable.ai/mcp
risk: 免费额度按组织算、不累积到下月，用超了直接 402 断服务；搜索结果质量与是否带广告/联盟链接需自行判断，接入 agent 前应抽样核对引用来源；官方条款未标活动截止，额度政策随时可能调整。
source_url: https://perq.sh/offers/keenable-free
source: Keenable 官方定价页（2026-11-20 实抓，含 Free 100K requests 与 FAQ）+ perq.sh 目录 2026-11-19 复核
last_verified: '2026-11-20'
verified: true
draft: false
title_en: '[Global] Keenable search API: 100,000 free requests a month, no card ($4 per 1,000 after)'
value_en: 100,000 requests a month ($4 per 1,000 beyond that)
highlight_en: A realtime search and page-fetch API for AI agents with 100,000 free requests per organisation per month and no card required. Overage is $4 per 1,000 requests (about $400 a month at list price), and an official MCP server plugs into Claude Code or Codex.
regions_en: '[Global] Sign up and search; the free allowance resets monthly per organisation, with cards only for top-ups'
conditions_en: 100,000 free requests a month per organisation, resetting on the day the organisation was created; 10 RPS by default with no hourly cap; beyond the allowance /v1/search returns 402 until credit is bought or it resets; no card is needed to keep using the free tier; academic projects can request 100,000 extra monthly credits and startups $5,000 by application.
risk_en: The allowance is per organisation, does not roll over and stops service with a 402 once used up. Result quality and any affiliate or sponsored links in results need checking before an agent relies on them. The terms state no end date, so the allowance could change at any time.
body_en: A search and scraping API for AI agents that says its 1.0 release topped the Artificial Analysis Search Index. The pricing page gives every organisation 100,000 free requests a month with no card, using an API key from the console; beyond that it is $4 per 1,000, or $1 per 1,000 for dedicated 100+ RPS capacity for labs and inference platforms. Each request counts one credit whether search.realtime, search.pro, fetch or fetch.live, and responses report the spend. An MCP server at api.keenable.ai/mcp and a CLI use the same allowance, and even without an account a shared public pool allows 1,000 requests an hour and 10 RPS per IP.
steps_en:
- Open keenable.ai/pricing, choose Get Free 100K requests and create an organisation
- Create an API key in the console; no card required
- Run one /v1/search call using the quickstart at docs.keenable.ai
- For Claude Code or Codex, connect the MCP server at https://api.keenable.ai/mcp
source_en: Keenable official pricing page (read 2026-11-20, including the Free 100K requests tier and FAQ) plus perq.sh directory, re-checked 2026-11-19
---
面向AI agent的搜索与抓取API，官方称1.0版本登顶Artificial Analysis Search Index。定价页写明每个组织每月100,000次免费请求、不用信用卡，注册后建API Key即可用；超出后$4/1,000次，labs/推理平台100+ RPS专属容量$1/1,000次。一次请求按一个credit计，search.realtime、search.pro、fetch、fetch.live都算1次，响应回传本次消耗。另有MCP server（api.keenable.ai/mcp）与CLI，走同一份额度；不建账号也能用共享公共池（每IP每小时1,000次、10 RPS）。
