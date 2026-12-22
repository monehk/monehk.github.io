---
title: '[全球]KRAFTON Raon-1 mini限时免费API：30B-A4B、262K上下文，兼容OpenAI/Anthropic'
url: krafton-raon-mini-free-api
category: ai
link: https://raon-mini.krafton.ai/en
domain: krafton.ai
brand: KRAFTON
value: 限时免费 API（另有限速）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: KRAFTON 自研 30B-A4B MoE 模型，Apache 2.0 权重，发布期限时免费开放 API；262K 上下文，兼容 OpenAI（/v1/chat/completions）、Codex（/v1/responses）与 Anthropic（/v1/messages）三套接口，Playground 免登录可试
regions: '[全球] 社交登录注册即建组织与 API key；不限地区'
kyc_level: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 需社交账号注册并创建 API key；免费限时、按用户限 token 与请求数；模型权重可从 Hugging Face 下载；未来收费政策另行公布。
steps:
- 打开 raon-mini.krafton.ai，用社交账号登录并创建组织
- 在控制台生成 API key
- 把 base URL 指向 https://raon-api.krafton.ai/v1，模型名用 raon-1-mini
- 按 OpenAI / Anthropic 兼容格式调用；注意限速
risk: 免费期限未公布，随时可能收费；按用户限 token 与请求数；新模型的中文与长上下文表现要自测；API 稳定性与延迟未久经检验。
source_url: https://raon-mini.krafton.ai/en
source: KRAFTON Raon-1 mini 官方页（2026-12-03 实读：30B-A4B、Apache 2.0、FAQ「API access is currently free for a limited time. Per-user limits on token usage and the number of requests may apply」、未来收费另行公布、社交登录即可用）+ 官方文档（262,144 上下文、OpenAI/Responses/Anthropic 三套接口、base URL raon-api.krafton.ai/v1）
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] KRAFTON Raon-1 mini free API for a limited time: 30B-A4B, 262K context, OpenAI and Anthropic compatible'
value_en: Free API for now (rate-limited)
highlight_en: KRAFTON's own 30B-A4B MoE model under Apache 2.0 weights has a free API during launch; 262K context, with OpenAI (/v1/chat/completions), Codex (/v1/responses) and Anthropic (/v1/messages) compatible endpoints, and a playground you can try without signing in
regions_en: '[Global] Social login creates an organisation and API key; no regional restriction'
conditions_en: Sign up with a social account and create an API key; free for a limited time with per-user token and request limits; weights can be downloaded from Hugging Face; future pricing will be announced separately.
risk_en: The free period is unannounced and pricing can start at any time; per-user token and request limits apply; Chinese and long-context behaviour need your own testing; the API is new and its stability and latency are unproven.
body_en: 'Raon-1 mini is a 30B-A4B MoE open model from Korea''s KRAFTON under Apache 2.0 weights, and its API is free for a limited time to mark the release, with per-user token and request limits. It has a 262,144-token context and three endpoints: /v1/chat/completions (OpenAI), /v1/responses (Codex) and /v1/messages (Anthropic and Claude Code), with the base URL https://raon-api.krafton.ai/v1. Social login creates an organisation and key, the playground can be tried without signing in, and any future pricing will be announced separately.'
steps_en:
- Open raon-mini.krafton.ai, sign in with a social account and create an organisation
- Generate an API key in the console
- Point the base URL at https://raon-api.krafton.ai/v1 and use the model raon-1-mini
- Call it in OpenAI or Anthropic compatible format and watch the rate limits
source_en: 'KRAFTON Raon-1 mini official page (read 3 December 2026: 30B-A4B, Apache 2.0, FAQ saying API access is currently free for a limited time with per-user limits on tokens and requests, future charges announced separately, social login) + the official docs (262,144 context, OpenAI/Responses/Anthropic endpoints, base URL raon-api.krafton.ai/v1)'
---
Raon-1 mini 是韩国 KRAFTON 的 30B-A4B MoE 开源模型，权重 Apache 2.0，官方称发布庆祝期限时免费开放 API，并对每用户 token 用量与请求数设限。262,144 token 上下文；三套接口：/v1/chat/completions（OpenAI）、/v1/responses（Codex）、/v1/messages（Anthropic/Claude Code），base URL 为 https://raon-api.krafton.ai/v1；社交登录注册即建组织与 key，Playground 免登录可先试，未来收费另行公布。
