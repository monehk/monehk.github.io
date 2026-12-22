---
title: '[全球]Plugsky免费LLM API：新号每天100次/5万Token，老号保留500次/25万Token'
url: plugsky-free-llm-api
category: ai
link: https://plugsky.com/pricing
domain: plugsky.com
brand: Plugsky
value: 免费 API（新号每天 100 次 / 5 万 Token）
value_num: 3
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 免绑卡注册即得 2 把 Key，OpenAI 兼容接口可调 plugsky-micro / plugsky-lite；2026-11-02 起的新号每天 100 次 / 5 万 Token、1 并发，此前注册的老号仍保留 500 次 / 25 万 Token、2 并发，两档均为 30 RPM。
regions: '[全球] 邮箱注册即可，免绑卡；官网未列地区限制'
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
conditions: 注册免费档无需绑卡，建 Key 即可调用；新号每天 100 次 / 5 万 Token / 1 并发，老号 500 次 / 25 万 Token / 2 并发；两档均 30 RPM，单请求 ≤32K 输入、≤2K 输出；免费档只开放 micro 与 lite 两款模型。
steps:
- 在 plugsky.com 用邮箱注册（也可 Google 登录），进 Dashboard → API keys
- 创建 Key，把客户端 base_url 设为 https://plugsky.com/v1
- 用 plugsky-micro 或 plugsky-lite 各发一条测试请求
- 在 Dashboard 或 GET /v1/plugsky/usage 看当天用量，注意 30 RPM 与每日上限
risk: '新号额度只有老号的五分之一，官方说会统一但没给日期；免费档只有 30B 级 micro/lite，单请求 32K 输入 / 2K 输出，长文会被截断；站点较新，额度与条款随时可能改。'
source_url: https://plugsky.com/faq
source: Plugsky 官方定价页（2026-11-23 读取：Free $0 免绑卡、新号 100 次 / 5 万 Token / 1 并发、老号 500 次 / 25 万 / 2 并发、30 RPM、32K 输入 / 2K 输出）+ 官方 FAQ 与隐私政策（不训练、免费档兜底渠道仅留反滥用日志）+ 官方文档（base_url）+ 实测 GET /v1/models 返回 39 款、micro 与 lite 为 free 档（2026-11-23）
last_verified: '2026-11-23'
verified: true
draft: false
title_en: '[Global] Plugsky free LLM API: 100 requests and 50,000 tokens a day for new accounts, 500 and 250,000 for older ones'
value_en: Free API (100 requests / 50,000 tokens a day for new accounts)
highlight_en: Sign up with no card and get two API keys for an OpenAI-compatible endpoint serving plugsky-micro and plugsky-lite. Accounts created from 2 November 2026 get 100 requests and 50,000 tokens a day with one concurrent request; older accounts keep 500 requests and 250,000 tokens with two. Both are capped at 30 RPM.
regions_en: '[Global] Sign up with an email, no card needed; the site lists no country restriction'
conditions_en: The free tier needs no card; create a key and call it. New accounts get 100 requests and 50,000 tokens a day with one concurrent request, older ones 500 requests and 250,000 tokens with two. Both are capped at 30 RPM and at 32K input and 2K output per request, and the free tier only exposes micro and lite.
risk_en: 'New accounts get a fifth of the old allowance, with no date for levelling them; the free tier has only 30B-class micro and lite models, with 32K input and 2K output per request, so long documents get cut; the site is new and quotas and terms may change.'
body_en: 'The Free plan costs $0, needs no card and includes two API keys for plugsky-micro and plugsky-lite, 30B total parameters with about 3B active and a per-request ceiling of 32K input and 2K output. The endpoint is fully OpenAI-compatible at https://plugsky.com/v1 (api.plugsky.com/v1 also answers) with streaming, tool calling and JSON mode. Allowances differ by account age: accounts created from 2 November 2026 get 100 requests and 50,000 tokens a day with one concurrent request, while earlier accounts keep 500 requests and 250,000 tokens with two until the provider finishes migrating them. Both are limited to 30 RPM, reset at 00:00 UTC and return 429 when exhausted. The privacy policy states prompts and completions are not used to train models.'
steps_en:
- Sign up at plugsky.com with an email (Google sign-in also works) and open Dashboard then API keys
- Create a key and set your client's base_url to https://plugsky.com/v1
- Send one test request each to plugsky-micro and plugsky-lite
- Watch daily usage in the Dashboard or GET /v1/plugsky/usage, keeping 30 RPM and the daily cap in mind
source_en: 'Plugsky official pricing page (read 2026-11-23: Free $0, no card, new accounts 100 requests / 50,000 tokens / 1 concurrent, older 500 / 250,000 / 2, 30 RPM, 32K input / 2K output) + official FAQ and privacy policy (no training, anti-abuse logs on free-tier failover) + official docs (base_url) + live GET /v1/models returning 39 models with micro and lite on the free tier (2026-11-23)'
---
免费档 $0、不绑卡，含两把 API Key，可调 plugsky-micro 与 plugsky-lite（30B 总参数 / 约 3B 激活，单请求上限 32K 输入 / 2K 输出）。接口 100% 兼容 OpenAI，base_url 填 https://plugsky.com/v1（api.plugsky.com/v1 同样可用），流式、工具调用、JSON 模式都支持。额度分新旧两档：2026-11-02 起注册的新号为每天 100 次请求 / 5 万 Token、1 并发；此前的老号保留 500 次 / 25 万 Token、2 并发，官方称老号迁移完成后会统一。两档一律 30 RPM，每天 00:00 UTC 重置，超量返 429。隐私政策写明不用提示词与生成结果训练模型。
