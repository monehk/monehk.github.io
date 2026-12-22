---
title: '[中国区]商汤SenseNova Token Plan公测免费：¥0/月最多20把Key，兼容OpenAI接口'
url: sensenova-token-plan-free-beta
category: ai
link: https://platform.sensenova.cn/token-plan
domain: sensenova.cn
brand: 商汤 SenseNova
value: ¥0/月（公测免费额度，滚动积分池）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 公测期 Free 档 ¥0/月：通用积分池每滚动5小时12万、每周120万，Flash-Lite 另加每5小时6万/每周60万；同一把 Key 可调 SenseNova 6.8 Flash Lite、U1 Fast，并兼容 OpenAI 与 Anthropic 接口
regions: '[中国区] 中国大陆手机号注册实名；接口为 https://token.sensenova.cn/v1，境外访问稳定性未验证'
kyc_level: cn_ok
identity_requirement: phone
residency_requirement: none
phone_requirement: specific_country
funding_requirement: none
geo_restriction:
- CN
start: ''
end: ''
conditions: 需中国大陆手机号并完成实名认证；仅平台支持的地区可注册；同一账号最多 20 把 API Key，Key 只显示一次；免费档只含官方页面列出的模型，其他模型按控制台实际计费口径；积分按滚动窗口恢复，不是每天清零重发。
steps:
- 在 platform.sensenova.cn 注册并完成实名，进入控制台 API Keys 建一把 sk- 开头的 Key（先存好，只显示一次）
- 打开官方 Token Plan 页确认 Free 档 ¥0/月 与可用模型清单
- 把 OpenAI SDK 的 base_url 改为 https://token.sensenova.cn/v1，model 填 sensenova-6.8-flash-lite 等官方模型 ID
- 发一次 chat.completions 请求，到账户页核对积分扣减与剩余额度
risk: 公测权益随时收口，官方明言付费档「即将上线」，别拿它跑生产；官方 FAQ 与 API 文档的额度口径不一致（一处写每模型每 5 小时 1,500 次、一处写积分池），以控制台实际扣减为准；免费档只有 Lite/U1 Fast，不代表旗舰效果；高分期可能限速或 429；实名信息留在境内平台。
source_url: https://platform.sensenova.cn/token-plan
source: 商汤官方 FAQ（2026-11-27 实读：截至 2026-08-27 官网显示 Free 公测档 0 元/月、每模型每 5 小时 1,500 次调用、Lite/Pro 付费档未上线、最多 20 个 API Key）+ 官方 Token Plan 与 API 文档转述（通用池 12 万/5 小时、120 万/周，Flash-Lite 专属池 6 万/60 万，base_url token.sensenova.cn/v1；2026-11-08 涛哥 AI 工作站逐条引用官方原文核验）+ 商汤 11-02 SenseNova 6.8 Flash 发布稿（Token Plan 同步上线）
last_verified: '2026-11-27'
verified: true
draft: false
title_en: '[China] SenseTime SenseNova Token Plan: CNY 0/month in beta, up to 20 API keys, OpenAI-compatible'
value_en: CNY 0/month beta credits
highlight_en: 'The beta Free tier is CNY 0/month: a general credit pool of 120,000 per rolling five hours and 1.2 million per week, plus a Flash-Lite pool of 60,000 and 600,000, with one key covering SenseNova 6.8 Flash Lite and U1 Fast over OpenAI and Anthropic compatible endpoints'
regions_en: '[China] Registration needs a mainland Chinese phone number and real-name verification; the endpoint is https://token.sensenova.cn/v1 and access from outside China is not verified'
conditions_en: A mainland Chinese mobile number and real-name verification are required; registration is limited to where the platform operates; each account may hold up to 20 API keys and a key is shown only once; the free tier covers only the models listed on the official page, while others follow the console's billing; credits refill on rolling windows rather than resetting daily.
risk_en: Beta benefits can close at any time, as SenseTime says paid tiers are coming soon, so do not put production on it; the official FAQ and API docs disagree on limits, one quoting 1,500 calls per model every five hours and the other credit pools, so trust what the console deducts; the free tier is Lite and U1 Fast, not the flagship; peak hours may throttle or return 429; real-name data stays with a mainland platform.
body_en: 'SenseTime''s SenseNova Token Plan keeps its Free tier at CNY 0 a month during the public beta. Register with a mainland Chinese number, complete real-name verification, then create an API key in the console at platform.sensenova.cn, up to 20 keys per account. The free tier officially lists SenseNova 6.8 Flash Lite and SenseNova U1 Fast. Endpoints are OpenAI compatible, so you set base_url to https://token.sensenova.cn/v1 and change the model name, and an Anthropic Messages compatible endpoint lets OpenClaw, Hermes Agent or OpenCode plug in directly. Usage draws on rolling credit pools: a general pool of 120,000 credits per rolling five hours and 1.2 million per week, plus a Flash-Lite pool of 60,000 and 600,000 that spills into the general pool when exhausted. SenseTime says beta rules can change with advance notice.'
steps_en:
- Register at platform.sensenova.cn, pass real-name verification and create an sk- key under API Keys, saving it immediately as it is shown once
- Check the official Token Plan page for the CNY 0 Free tier and the model list it covers
- Point the OpenAI SDK at https://token.sensenova.cn/v1 and set the model to an official ID such as sensenova-6.8-flash-lite
- Send one chat.completions request and check credit usage and remaining balance in the console
source_en: SenseTime FAQ read 27 Nov 2026 (as of 2026-08-27 the Free beta is 0/month, 1,500 calls per model per five hours, paid tiers not yet live, up to 20 API keys) plus the official Token Plan and API docs as quoted in a hands-on review from 8 Nov 2026 (general pool 120,000 per five hours and 1.2 million per week, Flash-Lite pool 60,000 and 600,000, base_url token.sensenova.cn/v1) and SenseTime's 2 Nov release of SenseNova 6.8 Flash, which added the models to Token Plan
brand_en: SenseTime SenseNova
---
商汤日日新的 Token Plan 在公测期把 Free 档放成 ¥0/月：中国大陆手机号注册、完成实名后到 platform.sensenova.cn 控制台建 API Key（每账号最多 20 把）即可调用。免费档官方页面列出 SenseNova 6.8 Flash Lite 与 SenseNova U1 Fast，接口 OpenAI 兼容（base_url 填 https://token.sensenova.cn/v1，改 model 名即可跑），另有 Anthropic Messages 兼容接口，可直接接 OpenClaw、Hermes Agent、OpenCode。额度按滚动积分池算：通用池每 5 小时 12 万积分、每周 120 万；Flash-Lite 专属池每 5 小时 6 万、每周 60 万，用完转扣通用池。官方称公测期额度规则可能调整并会提前通知。
