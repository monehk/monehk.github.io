---
title: '[全球]Vercel AI Gateway：每30天$5免费额度，token按上游原价0加价'
url: vercel-ai-gateway-5-monthly
category: ai
link: https://vercel.com/docs/ai-gateway/pricing
domain: vercel.com
brand: Vercel
value: $5 / 30 天（≈$60/年）
value_num: 60
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: 注册 Vercel 就有，每 30 天自动刷新 $5，换 OpenAI / Anthropic / Google 等模型只改字符串；买过 credits 后这个额度就没了
regions: '[全球] 每个Vercel团队账号；免费层只覆盖部分模型'
kyc_level: none
start: ''
end: ''
conditions: 需注册Vercel账号；免费层仅部分模型与更低速率限制；每30天刷新、不结转；购买credits后免费额度永久失效。
steps:
- 注册 Vercel 账号并进 AI Gateway 页面
- 调用任一免费层模型发起第一次请求（$5 从此开始计时）
- 在 Model 一栏换成别的供应商模型，接口与 SDK 不用改；需要更多用量再买 credits
risk: 免费层模型范围与速率限制会调整；$5 每 30 天重置、不累积；买过一次 credits 就永久失去这份免费额度。
source_url: https://vercel.com/blog/ai-gateway-is-now-generally-available
source: Vercel AI Gateway 官方定价文档与 FAQ（2026-11-20 核验）+ Vercel 官方 GA 公告 FAQ + X 日报（2026-11-19）
last_verified: '2026-11-20'
verified: true
draft: false
title_en: '[Global] Vercel AI Gateway: $5 of free credits every 30 days, tokens at provider list price'
value_en: $5 every 30 days (about $60 a year)
highlight_en: Included with any Vercel account, refreshed every 30 days; switch between OpenAI, Anthropic, Google and others by changing one string. Buying credits ends the monthly free allowance.
regions_en: '[Global] Every Vercel team account; the free tier covers only some models'
conditions_en: A Vercel account; the free tier limits models and rate; credit refreshes every 30 days without rollover; buying credits permanently ends the free allowance.
risk_en: The free model list and rate limits change; the $5 resets every 30 days and never accumulates; one credit purchase removes the free allowance permanently.
body_en: Each Vercel team gets $5 of credit every 30 days for trying models in the catalogue; the free tier covers only part of the catalogue with lower per-model rate limits (see the Free Tier models list). Tokens bill at the upstream provider's list price with no gateway markup, including 0% when you use your own key. The allowance starts at your first AI Gateway request; buying AI Gateway Credits moves the account to paid and stops the monthly $5; exceeding rate limits returns 429, so retry shortly.
steps_en:
- Register a Vercel account and open AI Gateway
- Make your first request to any free-tier model, which starts the $5 clock
- Change the model string to switch providers without touching your SDK; buy credits only for more usage
source_en: Vercel AI Gateway official pricing docs and FAQ (checked 2026-11-20) + Vercel GA announcement FAQ + X daily digest (2026-11-19)
---
每个Vercel团队账号注册后每30天自动获得$5 credits，可试模型目录里的模型；免费层只含部分模型、每模型速率限制更低（以文档Free Tier models为准）；token按上游供应商原价计费、网关0加价，带自己的key也是0%。额度从第一次AI Gateway请求起算；一旦购买AI Gateway Credits转付费层，每月$5不再发放；超速率返回429，稍等重试。
