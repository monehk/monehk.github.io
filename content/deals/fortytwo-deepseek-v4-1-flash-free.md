---
title: '[全球]Fortytwo免费调DeepSeek V4.1 Flash，100万上下文'
url: fortytwo-deepseek-v4-1-flash-free
category: ai
link: https://platform.fortytwo.network/
domain: fortytwo.network
brand: Fortytwo
value: $0 调用（任何余额可用）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: Fortytwo 平台模型 ID 带 :free 的请求一律不计费：DeepSeek V4.1 Flash 1017 免费用，100 万 tokens 上下文，注册建 Key 即可、不用绑卡。
regions: '[全球] platform.fortytwo.network，邮箱注册建 Key，免绑卡'
kyc_level: none
identity_requirement: email
residency_requirement: none
phone_requirement: none
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 注册 platform.fortytwo.network 账号、建 API Key 即可，不用绑卡；免费档限额按账号共享，按滚动 60 秒 / 60 分钟窗口计算；超出返回 429 并带 Retry-After；官方写明可随时更改或撤下免费模型。
steps:
- 到 platform.fortytwo.network 注册账号，邮箱即可、不用绑卡
- 在控制台建 API Key
- 模型名填 deepseek/deepseek-v4.1-flash-1017:free，调 POST /v1/chat/completions
- 只用免费额度时不用充值，余额为 0 也能调
risk: 免费模型的每次请求都被收集，用于改进与训练模型、最长留存 2 年，别发隐私、公司机密、密码或 API Key；10 次/分钟与每天 300 万输入 tokens 在长对话下并不宽裕；官方可随时撤下免费模型，既无截止日期也无保底。
source_url: https://docs.fortytwo.network/docs/models
source: 'Fortytwo 官方文档 2026-12-07 实读：docs/models 写「A model whose ID ends in `:free` is free: requests cost nothing and work with any balance」，deepseek-v4.1-flash-1017:free 上下文 1,048,576 tokens、最大输出 262,144；docs/limits 免费档 10 RPM / 250 req/h / 每小时 50 万输入加 10 万输出 / 每天 300 万输入加 100 万输出 tokens，超限 429；docs/data-handling 写「Every request to a free model is collected and used to improve Fortytwo products and services, including evaluating and training models」，留存最长 2 年，并写明「Do not send confidential information, secrets or personal data to a free model」'
last_verified: '2026-12-07'
verified: true
draft: false
title_en: 'Fortytwo: DeepSeek V4.1 Flash free, $0, 1M context'
value_en: $0 calls, works with any balance
highlight_en: 'On Fortytwo any model whose ID ends in :free costs nothing and works with any balance: DeepSeek V4.1 Flash 1017 is free to call with a 1M-token context, and you only need to sign up and create a key, no card.'
regions_en: '[Global] platform.fortytwo.network, sign up by email and create a key, no card'
conditions_en: Register at platform.fortytwo.network and create an API key, no card needed; free limits are per account and shared across keys on rolling 60-second and 60-minute windows; over a limit returns 429 with Retry-After; Fortytwo may change or withdraw a free model at any time.
risk_en: Every request to a free model is collected, used to evaluate and train models and kept up to 2 years, so never send private data, company secrets, passwords or API keys; 10 requests a minute and 3 million input tokens a day run out in long sessions; the free model can be withdrawn at any time with no end date and no guarantee.
body_en: 'The docs say a model whose ID ends in :free is free: requests cost nothing and work with any balance. deepseek/deepseek-v4.1-flash-1017:free has a 1,048,576-token context and returns up to 262,144 tokens, takes image input, calls tools, and answers on the OpenAI-compatible POST /v1/chat/completions. Free limits are per account and shared by every key: 10 requests a minute, 250 an hour, 500,000 input and 100,000 output tokens an hour, 3,000,000 input and 1,000,000 output tokens a day, and a request over a limit returns 429. Note that every request to a free model is collected and used to improve Fortytwo''s models, including training, and kept up to 2 years.'
steps_en:
- Register at platform.fortytwo.network with an email, no card needed
- Create an API key in the console
- Send model deepseek/deepseek-v4.1-flash-1017:free to POST /v1/chat/completions
- Stay on the free allowance and you never need to top up, a zero balance works
source_en: 'Fortytwo docs, read 7 December 2026: docs/models says a model whose ID ends in :free is free, requests cost nothing and work with any balance, and deepseek-v4.1-flash-1017:free has a 1,048,576-token context and 262,144 max output; docs/limits lists the Free tier at 10 RPM, 250 requests an hour, 500K input and 100K output tokens an hour, 3M input and 1M output tokens a day; docs/data-handling says every request to a free model is collected and used to improve Fortytwo products including training models, kept up to 2 years, with the line do not send confidential information, secrets or personal data to a free model'
brand_en: Fortytwo
---
官方文档写明，模型 ID 以 :free 结尾的请求不花钱、任何余额都能调：deepseek/deepseek-v4.1-flash-1017:free 有 1,048,576 tokens 上下文、单次最多输出 262,144 tokens，支持图片输入与工具调用，走 OpenAI 兼容的 POST /v1/chat/completions。免费额度按账号算、所有 Key 共享：10 次/分钟、250 次/小时，每小时 50 万输入加 10 万输出 tokens，每天 300 万输入加 100 万输出 tokens，超出返回 429。注意：免费模型的每次请求都会被收集，用于评估与训练模型、最长留存 2 年。
