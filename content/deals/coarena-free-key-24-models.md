---
title: '[全球]Coarena免费Key：一个Key调24款模型'
url: coarena-free-key-24-models
category: ai
link: https://coarena.ai/
domain: coarena.ai
brand: Coarena
value: 免费 Key，24 款模型
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: Coarena 注册即发免费 API Key、不用绑卡，官网写 24 models、one free key，一个 key 兼容 OpenAI 与 Anthropic。
regions: '[全球] coarena.ai，注册后在 API 页建 Key，免绑卡'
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
conditions: 注册后在 API 页建 key 即可，免费、不用绑卡；免费档只覆盖免费模型与每天免费用量，具体额度官方没写；30 RPM、最多 2 个并发；账号可能另有每日请求上限，以 GET /api/v1/limits 为准。
steps:
- 在 coarena.ai 注册，进 API 页建 key（免费、免绑卡）
- OpenAI SDK 把 base URL 设成 https://coarena.ai/api/v1，Anthropic SDK 设成 https://coarena.ai/api
- 模型名填 GET /api/v1/models 里的 id（如 gpt-6-luna、deepseek-v4-1-flash-1017）
- 用 GET /api/v1/limits 看当天余量，不够按文档申请提到 $5/天
risk: 免费档每日额度官方没给具体数字，重一点的调用当天就可能见底；模型清单会变（文档 33 个、实时 24 个，Claude 系不在列表）；30 RPM / 2 并发做不了批量任务；新服务，别把生产流量压上去。
source_url: https://coarena.ai/docs
source: 'Coarena 官网首页 2026-12-07 实读「24 models. One free key.」与 curl 示例 POST https://coarena.ai/api/v1/chat/completions；官方文档 coarena.ai/docs 同刻实读：Get a key「Free, no card」、base URL「https://coarena.ai/api/v1 for OpenAI SDKs, https://coarena.ai/api for Anthropic''s」、Limits「Free: the free models, every day, and Coarena pays... 30 requests a minute, 2 at once」、429 原文「Today''s free usage is used up. It resets at 00:00 UTC」与 /limits/requests 申请 $5/天；GET /api/v1/models 同刻实读返回 24 个模型 id（文档页列 33 个、含 Claude 系，未出现在实时清单）'
last_verified: '2026-12-07'
verified: true
draft: false
title_en: 'Coarena: one free key for 24 models'
value_en: Free key, 24 models
highlight_en: Coarena gives you a free API key at sign-up with no card, and its site says 24 models, one free key, with one key for both the OpenAI and Anthropic APIs.
regions_en: '[Global] coarena.ai, create a key on the API page, no card'
conditions_en: Create a key on the API page after signing up, free and with no card; the free tier covers the free models and a daily allowance whose size Coarena does not state; 30 requests a minute and 2 at once; an account may also have a daily request limit, check GET /api/v1/limits.
risk_en: Coarena does not publish the size of the daily free allowance, so a heavier session can use it up the same day; the model list changes, with 33 ids in the docs and 24 live and no Claude models; 30 requests a minute and 2 at once rules out batch jobs; it is a young service, so keep production traffic off it.
body_en: 'One key works with both protocols: OpenAI SDKs point at coarena.ai/api/v1 and Anthropic SDKs at coarena.ai/api. Coarena, a YC company (Coasty Systems), puts models from several labs behind one API, and its banner reads 24 models, one free key, with a live GET /api/v1/models returning the same 24 ids, among them DeepSeek V4.1 Flash 1017, Gemini 4 Argon and Carbon, GPT-6 Astra and Luna, Grok 4.7, Kimi K3, Mistral Large 3 and Nova Pro. The docs say the free key covers the free models every day at Coarena''s expense, that today''s free usage resets at 00:00 UTC, and that the limit is 30 requests a minute with 2 at once; once it is gone the error is insufficient_quota and you can ask for $5 a day through POST /api/v1/limits/requests. The docs list 33 model ids including Claude ones, but the live list has no Claude models, so treat GET /api/v1/models as the truth.'
steps_en:
- Sign up at coarena.ai and create a key on the API page, free and no card
- Set the OpenAI SDK base URL to https://coarena.ai/api/v1, or the Anthropic SDK base URL to https://coarena.ai/api
- Use any id from GET /api/v1/models as the model, such as gpt-6-luna or deepseek-v4-1-flash-1017
- Check the remaining daily allowance with GET /api/v1/limits; if you need more, ask for $5 a day as the docs describe
source_en: 'Coarena homepage, read 7 December 2026: 24 models, one free key, and a curl example posting to https://coarena.ai/api/v1/chat/completions; official docs at coarena.ai/docs the same day: get a key, free, no card; base URL https://coarena.ai/api/v1 for OpenAI SDKs and https://coarena.ai/api for Anthropic''s; limits, the free tier covers the free models every day and Coarena pays, 30 requests a minute with 2 at once; the 429 text says today''s free usage is used up and resets at 00:00 UTC, with /api/v1/limits/requests to ask for $5 a day; GET /api/v1/models returned 24 model ids while the docs page lists 33 including Claude models that are not in the live list'
brand_en: Coarena
---
一个 key 同时兼容 OpenAI 与 Anthropic 两种协议：OpenAI SDK 走 coarena.ai/api/v1、Anthropic SDK 走 coarena.ai/api。Coarena（YC 公司 Coasty Systems）把多家实验室的模型收在一个 API 后面，官网横幅写 24 models. One free key.，实时 GET /api/v1/models 返回 24 个 id：DeepSeek V4.1 Flash 1017、Gemini 4 Argon/Carbon、GPT-6 Astra/Luna、Grok 4.7、Kimi K3、Mistral Large 3、Nova Pro 等。官方文档写免费 key 对免费模型每天开放、Coarena 买单，当日额度 UTC 0 点重置，30 次/分钟、最多 2 个并发；用完回 insufficient_quota，可用 POST /api/v1/limits/requests 自助申请提到 $5/天。文档列 33 个模型 id（含 Claude 系），实时清单里没有 Claude，以 GET /api/v1/models 为准。
