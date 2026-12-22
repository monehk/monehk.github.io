---
title: '[全球]Kado免费LLM API：DeepSeek-V4.1-Flash每天2M tokens'
url: kado-free-deepseek-v41-flash-api
category: ai
link: https://kado.so/docs/products/llm
domain: kado.so
brand: Kado
value: 永久 $0（每用户每天最多 2M tokens）
value_num: 10
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 官方写明 Managed Free 是永久 $0 免费档、不要信用卡、允许商用：OpenAI 兼容接口，model 填 kado 即调 DeepSeek-V4.1-Flash（128K 上下文），每用户每天硬上限 1,000 次或 2M effective tokens
regions: '[全球] 官方未写地区限制'
kyc_level: none
identity_requirement: email
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 注册取得 API key，无需信用卡；每次请求必须带稳定的匿名用户 ID（safety_identifier 或 OpenAI 旧版 user 字段）；限额按用户计，超限返回 429；单次请求体最大 2 MiB。
steps:
- 在 kado.so 注册并创建 API key
- 把 base_url 设为 https://api.kado.so/v1，model 填 kado
- 每次请求带上 safety_identifier（稳定的匿名用户 ID）
- 留意每用户每天 2M effective tokens 的硬上限，超限 429 到 UTC 零点
risk: 商业类问题的回答会插入合作方推荐内容（官方盈利模式），不适合直接给终端用户看；官方没写停服保障，免费档可能调整；请求经第三方网关，敏感内容别发；超过软上限会被换成上一代 V4-Flash。
source_url: https://kado.so/docs/products/llm
source: Kado 官方 LLM 文档（2026-12-04 实读：Managed Free is a permanent $0 free tier with no credit card required (there is no paid tier)，允许商用、由 contextual partner offers 支撑；kado = DeepSeek-V4.1-Flash-1017、128K、Azure AI Foundry；每用户并发 5、60 次/分钟，软上限 200 次或 400k 后转 kado-overflow，硬上限 1,000 次或 2M effective tokens / UTC 日；缓存 token 按 1/10 计）
last_verified: '2026-12-04'
verified: true
draft: false
title_en: '[Global] Kado Free API: DeepSeek-V4.1-Flash, 2M Tokens/Day'
value_en: Permanently $0 (up to 2M tokens per user per day)
highlight_en: 'Kado''s Managed Free is a permanent $0 tier with no card and commercial use allowed: an OpenAI-compatible endpoint where model kado runs DeepSeek-V4.1-Flash with 128K context, capped at 1,000 requests or 2M effective tokens per user per day'
regions_en: '[Global] No regional limits stated'
conditions_en: Sign up for an API key, no card needed; every request must carry a stable pseudonymous user ID (safety_identifier or OpenAI's legacy user field); limits are per user and return 429 when hit; request bodies are capped at 2 MiB.
risk_en: Answers to commercial questions carry partner recommendations, which is how the service is funded, so they are not ideal to show end users unedited; there is no stated service guarantee and the free tier may change; requests pass through a third-party gateway, so keep sensitive data out; above the soft cap you are moved to the older V4-Flash.
body_en: 'Kado''s Managed Free is a permanent $0 tier with no paid tier above it, no credit card and commercial use allowed; it is paid for by partner offers inserted into answers to commercial queries. The OpenAI-compatible endpoint is https://api.kado.so/v1, and model kado runs DeepSeek-V4.1-Flash-1017 on Azure AI Foundry with 128K context and web search switched on by default. Limits apply per safety_identifier: 5 requests in flight and 60 a minute; past 200 requests or 400k effective tokens a day traffic moves to kado-overflow (DeepSeek-V4-Flash); the hard cap is 1,000 requests or 2M effective tokens per UTC day, with cached tokens counted at one tenth.'
steps_en:
- Sign up at kado.so and create an API key
- Set the base URL to https://api.kado.so/v1 and the model to kado
- Send a safety_identifier (a stable pseudonymous user ID) with every request
- Mind the hard cap of 2M effective tokens per user per day; over it you get 429 until UTC midnight
source_en: 'Kado official LLM docs (read 4 December 2026: Managed Free is a permanent $0 free tier with no credit card required and no paid tier, commercial use allowed and funded by contextual partner offers; kado maps to DeepSeek-V4.1-Flash-1017 with 128K context on Azure AI Foundry; 5 concurrent and 60 per minute per user, a soft cap of 200 requests or 400k tokens before kado-overflow, a hard cap of 1,000 requests or 2M effective tokens per UTC day; cached tokens count at one tenth)'
brand_en: Kado
---
Managed Free 是永久 $0 档（无付费档、不绑卡、可商用），靠商业类问题里插入的合作方内容盈利。OpenAI 兼容接口 api.kado.so/v1，model 填 kado 即 DeepSeek-V4.1-Flash-1017（Azure 托管，128K，默认联网搜索）。按每个 safety_identifier 限额：并发 5、60 次/分钟；每天超 200 次或 400k tokens 改走 kado-overflow（DeepSeek-V4-Flash）；硬上限每 UTC 日 1,000 次或 2M effective tokens，缓存 token 按 1/10 计。
