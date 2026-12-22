---
title: '[全球]Scalekit AgentKit：MCP网关免费层，每月1万次工具调用'
url: scalekit-agentkit-free-tier
category: ai
link: https://www.scalekit.com/pricing
domain: scalekit.com
brand: Scalekit
value: 免费 10,000 次工具调用/月
value_num: 20
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: 一个 MCP 网关接上 1,100+ 连接器、5.5 万+ 工具（Salesforce、GitHub、Slack、Google Drive…），agent 以「提问的那个人」的身份、在你授予的范围内执行；免费层含每月 1 万次工具调用与 1 万次触发器事件。
regions: '[全球] 开发者/团队SaaS账号；Free层无需付费，Growth $99/月'
kyc_level: none
start: ''
end: ''
conditions: 免费层要自带各家服务的OAuth凭据（Scalekit不代申请）；额度按自然月重置；超出需升Growth或按量付费；SSO、SCIM、BYOK、HIPAA BAA、VPC/on-prem只在Enterprise。
steps:
- 在 scalekit.com 注册开发者账号并创建 environment
- 在 dashboard 里选要开放的连接器（GitHub、Slack、Google Drive…），填入自己的 OAuth 凭据
- 建一个 Virtual MCP Server，只挂这个 agent 需要的工具，拿到 MCP 地址
- 把地址填进 Claude / Cursor / 自建 agent，按用户授权跑通一次调用
- 在用量页盯住 10,000 次/月的免费额度，接近上限再决定是否升 Growth
risk: '官方页面自相矛盾：Free 卡片写每月 10,000 次，同页对比表写 5K，以注册后控制台为准（待核实）；免费层要自己维护各家 OAuth 凭据；超出后按 $0.50/1K 计费。'
source_url: https://www.producthunt.com/products/scalekit
source: Scalekit 官方定价页（2026-11-19 核验）+ Product Hunt 2026 年 11 月月榜（第 6）
last_verified: '2026-11-19'
verified: true
draft: false
title_en: '[Global] Scalekit AgentKit: an MCP gateway with a free tier of 10,000 tool calls a month'
value_en: 'Free: 10,000 tool calls a month'
highlight_en: One MCP gateway across 1,100+ connectors and 55,000+ tools (Salesforce, GitHub, Slack, Google Drive…), with every action run as the user who asked, inside the scopes they granted. The free tier includes 10,000 tool calls and 10,000 trigger events a month.
regions_en: '[Global] Developer and team SaaS accounts; the free tier costs nothing, Growth is $99 a month'
conditions_en: The free tier needs your own OAuth credentials for each service (Scalekit does not obtain them); allowances reset monthly; beyond them, upgrade to Growth or pay as you go; SSO, SCIM, BYOK, HIPAA BAA and VPC or on-premises are Enterprise only.
risk_en: 'The page contradicts itself: the Free card says 10,000 tool calls a month while the comparison table says 5K, so trust the console after sign-up (unconfirmed); the free tier needs your own OAuth credentials for each service; overage bills at $0.50 per thousand.'
body_en: 'An MCP gateway for agents heading to production: 1,100+ connectors and 55,000+ tools including Salesforce, GitHub, Slack and Google Drive behind one gateway, with AgentKit handling OAuth and integration and every action running as the user who asked, within the scopes they granted. Virtual MCP Servers give each agent only the tools it needs, custom connectors bring in internal APIs, Triggers start an agent the moment an email arrives and every call is logged. Free is $0 a month with 10,000 tool calls, 10,000 trigger events, unlimited connected accounts, your own credentials and community and email support. Growth at $99 a month gives 100,000 calls plus $0.50 per extra 1,000 and 50,000 events plus $3 per 1,000.'
steps_en:
- Sign up at scalekit.com and create an environment
- Pick the connectors you need in the dashboard (GitHub, Slack, Google Drive…) and enter your own OAuth credentials
- Create a Virtual MCP Server carrying only the tools this agent needs and copy its MCP address
- Add the address to Claude, Cursor or your own agent and complete one authorised call end to end
- Watch the 10,000-calls-a-month free allowance on the usage page before deciding to upgrade
source_en: Scalekit official pricing page (checked 2026-11-19) plus the Product Hunt November 2026 monthly leaderboard (No. 6)
---
给要上生产的agent用的MCP网关：把Salesforce、GitHub、Slack、Google Drive等1,100+连接器、5.5万+工具收进一个网关，负责OAuth与集成，每个动作以发起请求用户的身份、在其授予的scope内执行；Virtual MCP Servers只给每个agent它需要的工具；Custom connectors接入内部API；Triggers在邮件到达瞬间启动agent；每次调用有日志。Free档$0/月：每月10,000次工具调用、10,000次触发器事件、不限连接账号、自带凭据、社区与邮件支持。Growth $99/月：10万次调用+超出$0.50/1K，5万次事件+$3/1K。
