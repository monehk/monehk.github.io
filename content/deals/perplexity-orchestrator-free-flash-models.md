---
title: '[全球]Perplexity Orchestrator两款Flash模型$0：DeepSeek V4.1 Flash与GLM 5.3 Flash免费用到12/15'
url: perplexity-orchestrator-free-flash-models
category: ai
link: https://docs.perplexity.ai/changelog
domain: perplexity.ai
brand: Perplexity
value: 两款模型 token 全免（输入/缓存/输出均 $0）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: Orchestrator API 里 perplexity/deepseek-v4.1-flash 与 perplexity/glm-5.3-flash 的输入、缓存输入、输出全部按 $0.00/1M tokens 计费，2026-12-15 后恢复原价；每组织每款模型限 1M TPM / 5M TPH，超限 429 且不计费
regions: '[全球] Perplexity API 账号（Orchestrator API），限额按组织、按模型分别计算'
kyc_level: none
start: ''
end: '2026-12-15'
conditions: 需注册 Perplexity API 账号并创建 API key；限额按组织、按模型计算（每款 1M TPM / 5M TPH）；促销到 2026-12-15 结束，之后按原价计费；超限请求 429、不计费。
steps:
- 登录 Perplexity API 控制台（console.perplexity.ai）创建 API key
- 在 Orchestrator API 调用 perplexity/deepseek-v4.1-flash 或 perplexity/glm-5.3-flash
- 控制并发：每组织每款模型 1M TPM / 5M TPH，超限会返回 429
- 12/15 前用完，之后按原价计费
risk: 只到 12/15，之后恢复原价；$0 仅限这两款 Flash，其他模型正常计费；速率限制按组织、按模型分别算，批量任务要控并发，超限直接 429；免费不等于无限量。
source_url: https://docs.perplexity.ai/changelog
source: Perplexity 官方 Changelog（2026-12-03 实读，December 2026 条目：perplexity/deepseek-v4.1-flash 与 perplexity/glm-5.3-flash 输入/缓存输入/输出均 $0.00/1M tokens，2026-12-15 后结束；每组织每款 1M TPM / 5M TPH，超限 429 不计费；deepseek-v4.1-flash 262,144 上下文、最多 65,536 输出）｜2026-12-04 复核：Changelog 仍写 The $0.00 rates for both models end after December 15, 2026，补填截止日 12-15
last_verified: '2026-12-04'
verified: true
draft: false
title_en: '[Global] Perplexity Orchestrator: $0 Flash models, DeepSeek V4.1 and GLM 5.3 free until 12/15'
value_en: Both models free (input, cached input and output at $0)
highlight_en: On the Orchestrator API, perplexity/deepseek-v4.1-flash and perplexity/glm-5.3-flash are billed at $0.00 per 1M tokens for input, cached input and output until 15 December 2026; each organisation gets 1M TPM and 5M TPH per model, and requests over the limit return 429 and are not billed
regions_en: '[Global] Perplexity API accounts (Orchestrator API); limits apply per organisation and per model'
conditions_en: You need a Perplexity API account and an API key; limits are per organisation and per model (1M TPM and 5M TPH each); the promotion runs until 15 December 2026 and then bills at list price; over-limit requests return 429 and are not billed.
risk_en: The $0 rate ends on 15 December and list prices return; only these two Flash models are free, and other models bill normally; rate limits are counted per organisation and per model, so large batch jobs need concurrency control and over-limit calls fail with 429; free does not mean unlimited.
body_en: 'Perplexity''s Orchestrator API bills two Flash models at $0.00: perplexity/deepseek-v4.1-flash (262,144-token context, up to 65,536 output tokens) and perplexity/glm-5.3-flash, with input, cached input and output all at $0.00 per million tokens. The promotion ends after 15 December 2026, when list prices return. During the promotion each API organisation can use 1,000,000 tokens per minute and 5,000,000 tokens per hour on each model, and requests over a limit return 429 and are not billed.'
steps_en:
- Sign in to the Perplexity API console (console.perplexity.ai) and create an API key
- Call perplexity/deepseek-v4.1-flash or perplexity/glm-5.3-flash through the Orchestrator API
- 'Watch concurrency: each organisation gets 1M TPM and 5M TPH per model, and over-limit calls return 429'
- Use it before 15 December, after which list prices apply
source_en: 'Perplexity''s official changelog (read 3 December 2026, December 2026 entry: perplexity/deepseek-v4.1-flash and perplexity/glm-5.3-flash are billed at $0.00 per 1M input, cached input and output tokens, ending after 15 December 2026; 1M TPM and 5M TPH per organisation per model, over-limit requests return 429 and are not billed; deepseek-v4.1-flash has a 262,144-token context and up to 65,536 output tokens); re-checked 4 December 2026: the changelog still says the $0.00 rates for both models end after 15 December 2026'
---
Perplexity 的 Orchestrator API 把两条 Flash 模型按 $0.00 计费：perplexity/deepseek-v4.1-flash（262,144 tokens 上下文、最多 65,536 输出）与 perplexity/glm-5.3-flash，输入、缓存输入与输出都是每百万 tokens $0.00，促销在 2026-12-15 之后结束并恢复原价。促销期内每个 API 组织每款模型限 1,000,000 tokens/分钟、5,000,000 tokens/小时，超限请求返回 429 且不计费。
