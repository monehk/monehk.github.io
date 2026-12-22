---
title: '[全球]Cloudflare Workers AI免费层：每天10,000 Neurons，跑Llama、gpt-oss、Whisper、Flux等模型'
url: cloudflare-workers-ai-free-10k-neurons
category: ai
link: https://developers.cloudflare.com/workers-ai/platform/pricing/
domain: cloudflare.com
brand: Cloudflare
value: 每天 10,000 Neurons（约 $0.11/天）
value_num: 0
cost: 真正免费
value_tier: low
utility: true
backlogged: false
highlight: Workers 免费账号自带 Workers AI，每天 10,000 Neurons 不收费，UTC 0 点重置，用超直接报错不扣钱；Kimi、GLM 5.x、DeepSeek V4 等需付费账户
regions: '[全球] 官方未限定地区'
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
conditions: Cloudflare 免费账号即可；以下模型须 Workers Paid 或预付 AI Gateway 额度才能用：Kimi K2.6、Kimi K2.7 Code、GLM 5.2 / 5.3 / 5.3 Flash、DeepSeek V4 Flash、V4.1 Flash、V4 Pro、Inkling 2 Small。
steps:
- 注册 Cloudflare 账号
- 在 Dashboard 打开 Workers AI，创建 API Token 或在 Worker 里加 AI 绑定
- 选一个免费可用的模型（如 gpt-oss-20b、Llama、Whisper、Flux）调用
- 在 Workers AI 用量页看当天 Neurons 消耗
risk: 额度小，只够轻量测试或个人小工具；大模型消耗 Neurons 很快；热门新模型免费账户用不了；token 数为按官方单价换算的估算，实际以用量页为准。
source: Cloudflare 官方 Workers AI Pricing 文档（页面标注 2026-11-18 更新，2026-12-06 实读：免费每天 10,000 Neurons、$0.011/1,000 Neurons、00:00 UTC 重置、部分模型需付费账户）
last_verified: '2026-12-06'
verified: true
draft: false
title_en: '[Global] Cloudflare Workers AI free tier: 10,000 Neurons a day for Llama, gpt-oss, Whisper, Flux and more'
value_en: 10k Neurons/day (≈$0.11/day)
highlight_en: A free Workers account includes Workers AI with 10,000 Neurons a day at no charge, reset at 00:00 UTC; going over returns an error rather than a bill. Kimi, GLM 5.x and DeepSeek V4 need a paid account
regions_en: '[Global] No region limit stated'
conditions_en: 'A free Cloudflare account is enough. These models need Workers Paid or prepaid AI Gateway credits: Kimi K2.6, Kimi K2.7 Code, GLM 5.2 / 5.3 / 5.3 Flash, DeepSeek V4 Flash, V4.1 Flash, V4 Pro and Inkling 2 Small.'
risk_en: The allowance is small, enough for light testing or personal tools; large models burn Neurons quickly; the popular new models are not available on a free account; token counts are estimates from official rates, so the usage page is what counts.
body_en: Workers AI is included in both the Free and Paid Workers plans and is metered in Neurons at $0.011 per 1,000. The free allocation is 10,000 Neurons a day at no charge, reset at 00:00 UTC; beyond it requests fail with an error, and more usage needs Workers Paid, billed above the free allocation. Converted at the official rates (our estimate), that is roughly 360,000 output tokens a day on gpt-oss-20b, about 540,000 on Llama 3.2 1B, or around 240 minutes of Whisper transcription, worth about $0.11 a day. Call it through a Workers binding, the REST API or the OpenAI-compatible endpoints.
steps_en:
- Create a Cloudflare account
- Open Workers AI in the dashboard and create an API token, or add an AI binding to a Worker
- Call a model available on the free plan, such as gpt-oss-20b, Llama, Whisper or Flux
- Check the day's Neuron usage on the Workers AI usage page
source_en: 'Cloudflare''s official Workers AI Pricing docs (marked updated 2026-11-18, read 2026-12-06: 10,000 free Neurons a day, $0.011 per 1,000 Neurons, 00:00 UTC reset, some models need a paid account)'
---
Workers AI 包含在 Workers 免费版与付费版中，按 Neurons 计量，官方价 $0.011 / 1,000 Neurons。免费版每天 10,000 Neurons 不收费，额度每天 00:00 UTC 重置，超出后请求直接报错；要用更多需升级 Workers Paid，超出部分按价计费。按官方单价换算（本站估算）：gpt-oss-20b 每天约 36 万输出 token，Llama 3.2 1B 约 54 万输出 token，Whisper 转写约 240 分钟，折合约 $0.11/天。可通过 Workers 绑定或 REST API 调用，也有 OpenAI 兼容接口。
