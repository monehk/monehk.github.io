---
title: '[全球]Google Workspace MCP正式开放：8款应用每天5,000次免费调用，免绑卡'
url: google-workspace-mcp-free-tier
category: ai
link: https://developers.google.com/workspace/guides/quota-usage-tiers
domain: developers.google.com
brand: Google Workspace
value: 每项目每应用每日5,000次（8款合计最高4万次/日）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: MCP 服务器与命令行 gwscli 于 2026-11-24 转正式版；Standard 档不要结算账号、不要信用卡，8 款 GA 应用各 5,000 次/天，超了只限流不出账
regions: '[全球] 面向所有 Workspace 客户与开发者；个人 Google 账号即可，Standard 档不要求 Cloud 结算账号'
kyc_level: none
identity_requirement: email
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: '2026-11-24'
end: ''
conditions: 个人 Google 账号即可，Standard 档免结算账号与信用卡；额度按 Cloud 项目计，个别 MCP 工具一次调用会算多次请求；2027-02-01 起 AI 智能体必须走 MCP，直调 REST 只能拿 Standard 配额；切到 Scaled 档会撤掉 MCP 的每日免费额度。
steps:
- 在 Google Cloud 控制台启用需要的 Workspace MCP 服务（gmailmcp/calendarmcp/drivemcp 等 8 个域名之一）
- 保持项目在默认 Standard 档，不关联结算账号
- 云端或网页 AI 直接连远端 MCP 地址授权；本地终端智能体装官方 gwscli
- 在 Cloud 控制台的 API 配额看板核对每日用量，别把单次对话当成单次请求
risk: '额度按 Cloud 项目算、不按账号，一次调用可能计多次请求；2027-04-01 起 Scaled 档的 Gmail/Calendar/Drive MCP 从第 1 次请求计费，切档就开始花钱。'
source_url: https://workspaceupdates.googleblog.com/2026/11/mcp-servers-cli-standardized-usage-tiers-now-available.html
source: Google Workspace 官方博客 2026-11-24《Simplifying agent access…MCP servers, CLI, standardized usage tiers》（MCP 服务器与 gwscli 转 GA、8 款应用、Standard/Scaled 两档、2027-02-01 起强制 MCP、2027-04-01 起 Scaled 计费）+ Google for Developers《Usage tiers and quotas for Google Workspace APIs and MCP servers》（Standard 档每项目每产品每日 5,000 次、无需结算账号与信用卡、部分工具计多次请求，页面 last updated 2026-11-24）+ gwscli release notes 同日 GA
last_verified: '2026-11-27'
verified: true
draft: false
title_en: '[Global] Google Workspace MCP goes GA: 5,000 free calls a day across 8 apps, no card'
value_en: 5K requests a day
highlight_en: MCP servers and the gwscli command line went GA on 2026-11-24; the Standard tier needs no billing account or card and gives each of the 8 GA apps 5,000 requests a day, throttling without a bill once you pass it
regions_en: '[Global] Open to all Workspace customers and developers; a personal Google account is enough and the Standard tier needs no Cloud billing account'
conditions_en: A personal Google account is enough and the Standard tier needs no billing account or card; quota is counted per Cloud project, and some MCP tools spend several requests per call; from 2027-02-01 AI agents must reach Workspace through MCP, and direct REST callers stay capped at Standard quota; choosing the Scaled tier removes the daily free MCP allowance.
risk_en: 'The allowance is per Cloud project rather than per account, with the eight apps counted separately, and one tool call can bill several requests; from 2027-04-01 the Scaled tier charges for Gmail, Calendar and Drive MCP from the first request, so switching to Scaled for more quota starts a bill.'
body_en: 'On 2026-11-24 Google made the Workspace MCP servers and the official gwscli command line generally available, rolling out to everyone within two weeks. The eight GA apps are Gmail, Drive, Docs, Sheets, Slides, Calendar, Chat and Tasks, with Keep coming soon. The default Standard tier costs nothing: 5,000 requests per day per project per product, plus per-minute rate limits, with no Cloud billing account or credit card required, so one project can reach 40,000 calls a day across the eight apps; past the quota requests are throttled until the window resets and no bill appears. Web and cloud agents connect to the hosted MCP servers, while terminal and sandbox agents use gwscli, which ships packaged skills, dynamic command discovery and scoped sign-in.'
steps_en:
- Enable the Workspace MCP service you need in the Google Cloud console (one of the 8 hosts such as gmailmcp, calendarmcp or drivemcp)
- Keep the project on the default Standard tier without linking a billing account
- Point a web or cloud agent at the hosted MCP endpoint, or install the official gwscli for terminal agents
- Check daily usage in the Cloud console API quota dashboard, and do not count one chat turn as one request
source_en: 'Google Workspace official blog 2026-11-24, ''Simplifying agent access while keeping organizations in control: MCP servers, CLI, standardized usage tiers'' (MCP servers and gwscli reach GA, 8 apps, Standard and Scaled tiers, MCP required from 2027-02-01, Scaled billing from 2027-04-01) + Google for Developers, ''Usage tiers and quotas for Google Workspace APIs and MCP servers'' (Standard tier 5,000 requests a day per project per product with no billing account or card, some tools count as multiple requests, last updated 2026-11-24) + gwscli release notes marking GA the same day'
brand_en: Google Workspace
---
2026-11-24 Google 把 Workspace MCP 服务器与官方命令行 gwscli 转为正式版（GA），两周内推给所有用户。8 款 GA 应用是 Gmail、Drive、Docs、Sheets、Slides、Calendar、Chat、Tasks，Keep 即将加入。默认 Standard 档完全免费：每项目、每款产品每天 5,000 次请求（另有每分钟限速），不需要 Cloud 结算账号或信用卡，8 款合计单项目一天可到 4 万次；超了只限流等配额重置，不会产生账单。网页与云端 AI 直连远端 MCP，本地终端或沙箱里的智能体用 gwscli，自带打包技能、动态命令发现与分范围登录。
