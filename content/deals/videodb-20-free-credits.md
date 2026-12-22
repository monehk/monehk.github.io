---
title: '[全球]VideoDB：新账号送$20额度免绑卡，Claude/ChatGPT插件里直接剪视频'
url: videodb-20-free-credits
category: ai
link: https://videodb.io/agents
domain: videodb.io
brand: VideoDB
value: $20 免费额度
value_num: 20
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: 官方写明新账号 $20 credits、免信用卡；作为 Claude/ChatGPT 插件或 MCP 服务接上后，贴个链接就能让 AI 找片段、剪好并回传可播放链接
regions: '[全球] 官网注册，无地区限制；插件需有可用的 Claude 或 ChatGPT 账号'
kyc_level: none
start: ''
end: ''
conditions: 注册 VideoDB 账号即可（免绑卡）；Claude/ChatGPT 侧需在插件目录添加并授权一次；$20 为一账号一次性额度，用完按量付费。
steps:
- 到 videodb.io 注册，进 console.videodb.io 拿到 API Key
- Claude 或 ChatGPT 里从插件目录添加 VideoDB 并点授权（或用 MCP 地址 mcp.videodb.io/mcp）
- 贴一段视频链接或上传文件，让智能体找片段并剪好
- 在控制台盯用量，别跑视频生成类任务烧额度
risk: 一次性 $20、按量消耗，视频生成 $0.5/秒这类单价极快见底；官方未承诺额度长期存在；素材存在其云端（自建 bucket 可留本地），删片前先确认；插件授权会读到你的 Claude/ChatGPT 账户信息。
source_url: https://x.com/videodb_io/status/2124963775170449589
source: VideoDB 官方 agents 页与 pricing 页（2026-11-24 核验：$20 credits、免信用卡、插件与 MCP 接入、完整单价表）+ 官方 GitHub video-db/skills 说明 + 访客投稿邮件（2026-11-24 09:03）
last_verified: '2026-11-24'
verified: true
draft: false
title_en: '[Global] VideoDB: $20 of free credits without a card, edit video straight from the Claude or ChatGPT plugin'
value_en: $20 of free credits
highlight_en: The vendor states new accounts get $20 of credits with no card; added as a Claude or ChatGPT plugin or an MCP server, the agent finds the moment, cuts the clip and returns a playable link
regions_en: '[Global] Sign up on the website with no regional limit; the plugins need a working Claude or ChatGPT account'
conditions_en: A VideoDB account is enough, with no card; the Claude or ChatGPT side needs the plugin added and authorised once; the $20 is a one-off allowance per account and usage after that is billed.
risk_en: The $20 is one-off and burns by usage, and generation at $0.5 a second empties it fast; the vendor makes no promise that the allowance stays; media sits in its cloud (or your own bucket) so confirm before deleting; the plugin authorisation reads your Claude or ChatGPT account details.
body_en: 'VideoDB treats video as a queryable database: upload a file or paste a link and the AI agent finds moments, edits them and returns a playable link. The official agents and pricing pages state that new accounts get $20 of credits with no credit card, connected either as a Claude or ChatGPT plugin from the plugin directory (added and authorised once) or as the MCP server at https://mcp.videodb.io/mcp, which also works in Claude Code and Cursor. Credits burn by usage: uploads $0.09 per GB, transcoding $0.004 a minute for SD and $0.009 for HD, transcription $0.01 a minute, search $1.50 per thousand queries, storage $0.03 per GB a month, while generation is the expensive part at $0.5 a second for video and $0.15 a minute for audio. The $20 covers roughly 200 minutes of HD transcoding plus a number of edits and searches, and generation drains it quickly.'
steps_en:
- Register at videodb.io and take an API key from console.videodb.io
- Add VideoDB from the plugin directory in Claude or ChatGPT and authorise it, or point an MCP client at mcp.videodb.io/mcp
- Paste a video link or upload a file and ask the agent for the moment you want
- Watch usage in the console and stay away from video generation to keep the credits
source_en: 'VideoDB official agents and pricing pages (verified 24 November 2026: $20 of credits, no card, plugin and MCP access, full rate card) + official video-db/skills repository + visitor submission email (24 November 2026, 09:03)'
---
VideoDB 把视频当可查询的数据库：上传或贴链接后，AI 智能体能定位片段、剪辑并生成可播放链接。官方 agents 页与 pricing 页写明新账号送 $20 credits、不需要信用卡，接入方式是 Claude / ChatGPT 插件目录添加并授权一次，或直接连 MCP 服务器 https://mcp.videodb.io/mcp（Claude Code、Cursor 同理）。额度按实际用量扣：上传 $0.09/GB、转码 SD $0.004/分钟、HD $0.009/分钟、转写 $0.01/分钟、搜索 $1.50/千次、存储 $0.03/GB/月；生成类最贵，视频 $0.5/秒、配音 $0.15/分钟。$20 大致够 200 分钟 HD 转码加若干次剪辑查询，跑生成会很快见底。
