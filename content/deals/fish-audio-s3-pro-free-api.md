---
title: '[全球]Fish Audio语音合成API：s3-pro-free模型$0'
url: fish-audio-s3-pro-free-api
category: ai
link: https://docs.fish.audio/developer-guide/models-pricing/pricing-and-rate-limits
domain: fish.audio
brand: Fish Audio
value: S3 Pro 语音合成 $0（付费版 $15/百万 UTF-8 字节）
value_num: 5
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 官方文档写明调用时 model 填 s3-pro-free，就是同一个 S3 Pro 模型按 $0 计费，在 fair-use 限额内用于测试、原型与开发；按量付费账户并发 5，不支持低延迟模式
regions: '[全球] 官方未写地区限制'
kyc_level: none
identity_requirement: email
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 注册 Fish Audio 开发者账号并创建 API key；调用时 model 填 s3-pro-free；受 fair-use 限额约束；按量付费账户并发 5；不支持低延迟模式。
steps:
- 在 fish.audio 注册并进入开发者后台创建 API key
- 调用 TTS 接口时把 model 设为 s3-pro-free
- '不要传 latency: "low"，该模式在免费模型上不可用'
- 控制并发在 5 以内，遇到 429 按指数退避重试
risk: fair-use 具体限额未公开；官方没写截止日，第三方称限免约一个月（待核实），免费档随时可能收回；不支持低延迟模式，实时对话场景受限；超出免费模型的调用会从 API 余额扣费。
source_url: https://docs.fish.audio/developer-guide/getting-started/quickstart
source: 'Fish Audio 官方文档 Quick Start 与 Pricing & Rate Limits（2026-12-04 实读：Try S3 Pro for free: send model: s3-pro-free. It is the same model at $0 under fair-use limits；定价表 s3-pro $15.00 / s3-pro-free $0.00 每百万 UTF-8 字节；latency "low" 不可用；按量付费并发 5 个请求）'
last_verified: '2026-12-04'
verified: true
draft: false
title_en: '[Global] Fish Audio TTS API: s3-pro-free Model at $0'
value_en: S3 Pro text-to-speech at $0 (paid version $15 per million UTF-8 bytes)
highlight_en: Fish Audio's docs say that sending model s3-pro-free gets the same S3 Pro voice model at $0 under fair-use limits for testing, prototyping and development; pay-as-you-go accounts get 5 concurrent requests and no low-latency mode
regions_en: '[Global] No regional limits stated'
conditions_en: A Fish Audio developer account and API key; send model s3-pro-free; fair-use limits apply; 5 concurrent requests on pay-as-you-go; no low-latency mode.
risk_en: Fair-use limits are not published; there is no official end date, and third parties describe it as free for about a month (to be confirmed), so it can be withdrawn; no low-latency mode makes live conversation harder; calls to other models draw on your API balance.
body_en: 'Fish Audio''s official docs and price table list the text-to-speech model s3-pro-free at $0.00 per million UTF-8 bytes; it is the same model as the paid s3-pro ($15 per million UTF-8 bytes), offered under fair-use limits for testing, prototyping and development, and it does not support latency: "low". Pay-as-you-go accounts ($0 a month) can run 5 requests at once, with 429 returned beyond that. New developer accounts may also receive a one-time free API credit of an unstated amount. The site also lists free audio models through Vercel AI Gateway; this entry is Fish Audio''s own API.'
steps_en:
- Sign up at fish.audio and create an API key in the developer console
- Set model to s3-pro-free on text-to-speech calls
- 'Do not send latency: "low", which the free model does not support'
- Keep concurrency at 5 or below and back off exponentially on 429
source_en: 'Fish Audio official docs, Quick Start and Pricing & Rate Limits (read 4 December 2026: try S3 Pro for free by sending model s3-pro-free, the same model at $0 under fair-use limits; price table s3-pro $15.00 and s3-pro-free $0.00 per million UTF-8 bytes; latency low not available; 5 concurrent requests on pay-as-you-go)'
brand_en: Fish Audio
---
TTS 模型 s3-pro-free 计价 $0.00，与付费 s3-pro（$15/百万 UTF-8 字节）是同一模型，在 fair-use 限额内供测试、原型和开发；不支持 latency: "low"。按量付费账户（无月费）并发 5，超限 429。新开发者账号还可能有一次性免费 API credit（金额未写）。这是 Fish Audio 自家 API 入口，与站内经 Vercel AI Gateway 调用的条目不同。
