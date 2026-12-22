---
title: '[全球]Subquadratic SubQ Savant：前 1 万名注册送 $15 API 额度（400万上下文）'
url: subquadratic-subq-savant-15-free
category: ai
link: https://console.subq.ai
domain: subq.ai
brand: Subquadratic
value: $15 API 额度（约1.5亿输入 / 3,000万输出）
value_num: 15
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 2026-12-02 发布的 4M 上下文推理模型，前 10,000 名在 console.subq.ai 注册的用户送 $15 token（输入 $0.10、输出 $0.50、缓存输入 $0.01 每百万），OpenAI 兼容、建 Key 即用。
regions: '[全球] console.subq.ai 邮箱注册；$15 限前 1 万名，页面不显示剩余名额'
kyc_level: none
identity_requirement: email
residency_requirement: none
phone_requirement: none
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: '2026-12-02'
end: ''
conditions: 需在 console.subq.ai 注册（邮箱或 Google）并自建 API Key；$15 只给前 10,000 名注册用户，注册后余额未到账即名额已满；模型处于 preview，推理始终开启、temperature 固定为 1；默认限速 250 RPM / 5M 输入 token 每分 / 10 并发，超限返回 429 且不计费。
steps:
- 在 console.subq.ai 注册账号，查看 Overview 页余额是否到账 $15
- 到 API keys 页新建 key，记为 SUBQ_API_KEY
- 把 OpenAI SDK 的 base_url 设为 https://api.subq.ai/v1，model 填 subq-savant-1.4 或 subq-savant-latest
- 按 250 RPM / 10 并发调用，需要更高限额找官方 support 申请
risk: '官方 FAQ 写明赠送与促销额度会过期，不是永久；1 万名名额没有公开进度，余额没到账就是已发完；模型仍是 preview，推理不可关闭、temperature 只能是 1；自报基准未经第三方审计。'
source: Subquadratic 官方发布文 2026-12-02（subq.ai/introducing-subq-savant：4M 上下文、$0.10/$0.50/$0.01 定价）+ 官方 FAQ（docs.subq.ai/using-the-api/savant-faq：模型 ID、OpenAI 兼容、促销额度会过期）+ 官方限速页（250 RPM / 5M 输入 token 每分 / 10 并发）+ 创始人 @alex_whedon 2026-12-02 公告（前 1 万名注册送 $15，约 1.5 亿输入 / 3,000 万输出）
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] Subquadratic SubQ Savant: $15 API credit for the first 10,000 signups (4M context)'
value_en: $15 API credit (about 150M input / 30M output tokens)
highlight_en: A 4M-context reasoning model released 2026-12-02; the first 10,000 users to sign up at console.subq.ai get $15 of tokens ($0.10 in, $0.50 out, $0.01 cached per million), OpenAI-compatible and ready with one API key.
regions_en: '[Global] Email sign-up at console.subq.ai; the $15 is limited to the first 10,000 and the page shows no remaining count'
conditions_en: Sign up at console.subq.ai (email or Google) and create an API key; the $15 is for the first 10,000 signups and a missing balance means the quota is gone; the model is in preview, always reasons and only accepts temperature 1; default limits are 250 RPM, 5M input tokens per minute and 10 concurrent requests, and a 429 is not charged.
risk_en: 'The FAQ says promotional credit expires, so it is not permanent; the ten thousand places have no public counter and missing balance means they are gone; the model is still preview, reasoning cannot be switched off and temperature is fixed at 1; its benchmarks are self-reported and unaudited.'
body_en: 'SubQ Savant is Subquadratic''s long-context reasoning model, released on 2 December 2026: it reads up to 4M tokens in one request and speaks the OpenAI SDK, so set base_url to https://api.subq.ai/v1 and the model to subq-savant-1.4 (or the subq-savant-latest alias) on Chat Completions or Responses. Pricing is pay-as-you-go at $0.10 per million input, $0.50 per million output and $0.01 per million cached input, the same at any length; the $15 covers about 150M input or 30M output tokens. At launch the company said the first 10,000 signups get the $15, and a key created in the console is all you need. Default limits are 250 requests and 5M input tokens per minute with 10 concurrent.'
steps_en:
- Sign up at console.subq.ai and check the Overview page for the $15 balance
- Create a key on the API keys page and keep it as SUBQ_API_KEY
- Point the OpenAI SDK base_url at https://api.subq.ai/v1 with model subq-savant-1.4 or subq-savant-latest
- Stay within 250 RPM and 10 concurrent requests, or ask support for higher limits
source_en: 'Subquadratic launch post 2026-12-02 (subq.ai/introducing-subq-savant: 4M context, $0.10/$0.50/$0.01 pricing) + official FAQ (docs.subq.ai/using-the-api/savant-faq: model IDs, OpenAI compatibility, promo credits can expire) + official rate limits page (250 RPM, 5M input tokens per minute, 10 concurrent) + founder @alex_whedon on 2026-12-02 (first 10,000 signups get $15, about 150M input / 30M output)'
---
SubQ Savant 是 Subquadratic 2026-12-02 发布的长上下文推理模型，单次可读 400 万 token，接口与 OpenAI SDK 兼容：base_url 填 https://api.subq.ai/v1，模型填 subq-savant-1.4（或别名 subq-savant-latest），支持 Chat Completions 与 Responses。定价按量：输入 $0.10/百万、输出 $0.50/百万、缓存输入 $0.01/百万，任何长度同价；$15 额度约合 1.5 亿输入或 3,000 万输出 token。发布时官方宣布前 10,000 名注册用户送 $15，注册后在控制器建 API Key 即可调用，无需另外申请模型。默认限额 250 请求/分、5M 输入 token/分、10 并发。
