---
title: '[全球]Merkium永久免费LLM API：7款模型、最高1M上下文、每分钟30次'
url: merkium-free-llm-api
category: ai
link: https://www.merkium.nl/docs/pricing
domain: merkium.nl
brand: Merkium
value: 免费 API（7 款模型永久 $0、无日额度上限）
value_num: 8
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 7 款模型永久免费、免绑卡：旗舰 ganymede-1.1 有 1M 上下文与 16384 Token 输出，接口兼容 OpenAI（base_url https://chat.merkium.nl/api/v1），每 Key 30 次/分且严格每 2 秒 1 次，官方写明无日额度上限。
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
conditions: 邮箱注册后在控制台免费建 Key，免绑卡；每 Key 30 次/分且两次请求间隔 ≥2 秒，超限 429；无日额度上限；仅 ganymede-1.1 公布 1M 上下文与 16K 输出，其余模型上下文未公布；后续新模型可能改为收费。
steps:
- 在 chat.merkium.nl 注册账号并登录
- 打开 Console 的 API 页，创建 Key 并保存到环境变量
- 把 OpenAI 兼容客户端的 base_url 设为 https://chat.merkium.nl/api/v1
- 先用 ganymede-1.1 发一条测试请求，脚本里按 2 秒间隔排队避开 429
risk: '荷兰个人项目（Afonso Faro，公司尚未注册），没有 SLA 也没有付费兜底，只适合试验；除 ganymede-1.1 外都没公布上下文窗口；30 次/分的硬间隔要自己排队。'
source_url: https://www.merkium.nl/docs/pricing
source: Merkium 官方定价文档（2026-11-23 读取：7 款永久免费、免绑卡、30 次/分 / 每 2 秒 1 次、base_url）+ 限速与模型文档（仅 ganymede-1.1 公布 1M 上下文 / 16384 输出）+ Ganymede 1.1 系统卡与隐私政策（不训练、单人项目）+ 实测 GET /api/v1/models 返 401 invalid_api_key（端点在线、需 Key，2026-11-23）
last_verified: '2026-11-23'
verified: true
draft: false
title_en: '[Global] Merkium free LLM API: 7 models, up to 1M context, 30 requests a minute'
value_en: Free API (7 models at $0 permanently, no daily cap)
highlight_en: Seven models, led by ganymede-1.1 with a 1M context and 16,384 output tokens, are free permanently with no card and no published daily cap. The OpenAI-compatible endpoint at https://chat.merkium.nl/api/v1 allows 30 requests a minute, strictly one every two seconds per key.
regions_en: '[Global] Sign up with an email, no card needed; the site lists no country restriction'
conditions_en: Register with an email and create a free key in the Console; no card. Each key allows 30 requests a minute with at least two seconds between requests, and over-limit calls return 429. No daily cap is published. Only ganymede-1.1 publishes a 1M context and 16K output; the other models publish no context window. Future models may charge.
risk_en: 'A Dutch personal project (Afonso Faro, not yet a company) with no SLA and no paid fallback, suitable for tests but not production; apart from ganymede-1.1 no context window is published; the 30-a-minute cap needs its own queue, so no concurrency.'
body_en: ganymede-1.1 (780B MoE with 20B active, 1M context, 16,384 output, tool calling and streaming) plus pluto-1.2-flash and pro, pluto-1.1-flash and pro, and ceres-1.0 and pro are all free permanently; the site states this is not a trial, never expires and needs no credit card. The API is OpenAI-compatible at https://chat.merkium.nl/api/v1 and keys are free in the Console at chat.merkium.nl. Each key is limited to 30 requests a minute, enforced as one request every two seconds, with a 429 and Retry-After when exceeded, and no daily cap is published. The other six models publish output limits of 900 to 4,096 tokens but no context window. The provider says future models may be paid while these seven stay free, and that conversations are not used for training.
steps_en:
- Register at chat.merkium.nl and sign in
- Open the API tab of the Console, create a key and store it in an environment variable
- Point an OpenAI-compatible client's base_url at https://chat.merkium.nl/api/v1
- Send a test request to ganymede-1.1 and space scripted calls two seconds apart to avoid 429
source_en: 'Merkium official pricing docs (read 2026-11-23: 7 models free permanently, no card, 30 requests a minute / one every two seconds, base_url) + rate-limit and model docs (only ganymede-1.1 publishes a 1M context and 16,384 output) + Ganymede 1.1 system card and privacy policy (no training, one-person project) + live GET /api/v1/models returning 401 invalid_api_key (endpoint up, key required, 2026-11-23)'
---
ganymede-1.1（780B MoE / 20B 激活、1M 上下文、16384 输出、工具调用与流式）连同 pluto-1.2-flash/pro、pluto-1.1-flash/pro、ceres-1.0/pro 共 7 款全部永久免费，官网写明不是试用、免费档不过期、不用信用卡。OpenAI 兼容，base_url 填 https://chat.merkium.nl/api/v1，Key 在 chat.merkium.nl 控制台免费创建；每 Key 限 30 次/分且强制间隔 2 秒，超限返 429 带 Retry-After，未设日额度上限。其余 6 款只公布输出上限（900–4096 Token），上下文未公布。官方称后续新模型可能收费，现有 7 款保持免费，且不拿对话训练。
