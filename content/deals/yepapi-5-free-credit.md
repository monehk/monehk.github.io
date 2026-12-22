---
title: '[全球]YepAPI：注册送$5额度、免绑卡，190个数据接口+139个LLM一把钥匙'
url: yepapi-5-free-credit
category: ai
link: https://www.yepapi.com/
domain: yepapi.com
brand: YepAPI
value: $5 额度（约 500 次 $0.01 调用）
value_num: 5
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 用 Google / GitHub 注册立刻到账 $5，不需要信用卡；同一把 API Key 能打 SERP、爬虫、YouTube / TikTok / Reddit / X 数据共 184–190 个端点，每次 $0.01 起，失败不扣费、余额不过期
regions: '[全球] 官网英文站，Google/GitHub注册；AI模型端点需首次充值后才解锁'
kyc_level: none
start: ''
end: ''
conditions: 一个账号一次$5，没有长期免费额度，用完按次付费；AI模型端点需先充值解锁；余额不过期但不可提现；同一张卡/同一批注册多开可能被判滥用。
steps:
- 用 Google 或 GitHub 登录 app.yepapi.com
- 确认余额显示 $5.00，在 Dashboard → API Keys 取 key
- 按 docs 用 x-api-key 或 Bearer 调 /v1 端点，先跑 $0.01 的 SERP 或爬虫试试
- 要用 LLM / 图像视频模型时再充值解锁
risk: $5 是一次性额度，按次付费烧得比订阅快；数据端点的返回质量与反爬稳定性因目标站而异；AI 模型端点需要先充钱，别以为 $5 能直接跑大模型。
source_url: https://aifree.dev/offer/yepapi-free-credit
source: 访客投稿（Gmail 2026-11-20 09:01）+ YepAPI 官网首页与 docs「Authentication」「llms.txt」（2026-11-20 实读）+ aifree.dev 核验页（2026-11-15）
last_verified: '2026-11-20'
verified: true
draft: false
title_en: '[Global] YepAPI: $5 of credit on sign-up with no card, one key for 190 data endpoints and 139 LLMs'
value_en: $5 of credit (about 500 calls at $0.01)
highlight_en: Sign up with Google or GitHub and $5 lands immediately with no card; one API key reaches 184-190 endpoints across SERP, scraping, YouTube, TikTok, Reddit and X data from $0.01 a call, failed calls are free and the balance never expires
regions_en: '[Global] The English site with Google or GitHub signup; AI model endpoints unlock after a first top-up'
conditions_en: $5 once per account with no long-term free allowance, then pay per call; AI model endpoints need a top-up first; credit never expires but cannot be withdrawn; many signups on one card or batch may be judged abuse.
risk_en: The $5 is one-off and pay-per-call burns faster than a subscription; data endpoint quality and anti-bot stability vary by target; model endpoints need real money first, so $5 will not run a frontier LLM.
body_en: 'A pay-per-call unified API where one x-api-key covers 184-190 data endpoints (Google SERP, keywords, backlinks, scraping, Amazon, Walmart, Reddit, X, TikTok and YouTube data) plus 139 LLM chat models and 147 image, video and audio models. Pricing is per call: SERP at depth 10 costs $0.01, keyword research from $0.03, with no monthly fee, no minimum and failed requests free. Signup brings $5 of credit as the FAQ and docs state, with no card, though AI model endpoints need a first top-up, so the $5 mainly runs data endpoints. A @yepapi/mcp package and llms.txt plug into Claude Code or Cursor as MCP.'
steps_en:
- Sign in at app.yepapi.com with Google or GitHub
- Check the balance shows $5.00 and copy the key from Dashboard > API Keys
- Call a /v1 endpoint with x-api-key or Bearer, starting with a $0.01 SERP or scrape call
- Top up later if you want the LLM and media models
source_en: Visitor submission (Gmail 2026-11-20 09:01) + YepAPI official site and docs (Authentication, llms.txt) read 2026-11-20 + aifree.dev verification page (2026-11-15)
---
pay-per-call的统一API：一个x-api-key覆盖184–190个数据端点（Google SERP、关键词、反链、网页抓取、Amazon/Walmart/Reddit/X/TikTok/YouTube数据）与139个LLM聊天模型、147个图像视频音频模型。定价按次：SERP深度10收$0.01，关键词研究从$0.03起，无月费、无最低消费，失败请求不计费。注册即送$5余额（FAQ与docs均写明，无需信用卡），AI模型类端点要首次充值后才开放——$5主要用来跑数据类端点。附@yepapi/mcp与llms.txt，可挂到Claude Code/Cursor当MCP用。
