---
title: '[全球]OpenRouter新增两款100万上下文免费模型：Ling 3.2 Flash与ERNIE-5.5 Flash Preview'
url: openrouter-ling32-ernie55-free
category: ai
link: https://openrouter.ai/inclusionai/ling-3.2-flash:free
domain: openrouter.ai
brand: OpenRouter
value: 免费 API（1M 上下文，prompt / completion 均为 $0）
value_num: 15
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: inclusionAI Ling 3.2 Flash（11-13 上线）与百度 ERNIE-5.5-Flash-Preview（11-10 上线）都以 :free 形式挂在 OpenRouter，上下文 100 万级，OpenAI 兼容接口直接调
regions: '[全球] OpenRouter账号（Google/GitHub登录，免绑卡）；地区可用性以模型页为准'
kyc_level: none
start: '2026-11-10'
end: ''
conditions: 需OpenRouter账号并生成API Key（Google/GitHub登录，免绑卡）；:free模型全站共享额度，有每分钟/每天速率限制；部分免费模型允许把请求用于训练，敏感内容别走免费档；模型随时可能下架或改价。
steps:
- 登录 openrouter.ai，在 Keys 页生成 API Key
- 模型名填 inclusionai/ling-3.2-flash:free 或 baidu/ernie-5.5-flash-preview:free
- 用 OpenAI 兼容端点 https://openrouter.ai/api/v1 调用（OpenAI SDK 改 base_url 即可）
- 先跑小请求确认限流情况，再决定是否接进工作流
risk: 免费档高峰期常 429/排队；免费模型的可用性没有 SLA，随时下架；:free 请求可能被用于模型训练；上下文标称 1M 不代表实际吞吐和稳定性。
source: OpenRouter 官方模型清单 API（https://openrouter.ai/api/v1/models，2026-11-21 实读）+ 两个模型的 :free 变体价目
last_verified: '2026-11-21'
verified: true
draft: false
title_en: '[Global] OpenRouter adds two free million-token models: Ling 3.2 Flash and ERNIE-5.5 Flash Preview'
value_en: Free API access with 1M context (prompt and completion both at $0)
highlight_en: inclusionAI Ling 3.2 Flash (live 13 November) and Baidu ERNIE-5.5-Flash-Preview (live 10 November) both sit on OpenRouter as :free variants with million-token context and an OpenAI-compatible endpoint
regions_en: '[Global] An OpenRouter account (Google or GitHub sign-in, no card); availability by model page'
conditions_en: An OpenRouter account with an API key (Google or GitHub sign-in, no card); :free models share a site-wide allowance with per-minute and daily limits; some free models allow requests to be used for training, so keep sensitive content off them; models can be delisted or repriced at any time.
risk_en: Free capacity is congested at peak and returns 429s; there is no SLA and models can disappear; free requests may be used for training; a 1M context label says nothing about real throughput or stability.
body_en: Per OpenRouter's model API on 21 November 2026, 15 of 476 models cost $0 for both prompts and completions, and the newest two are inclusionAI's Ling 3.2 Flash (live 13 November 2026, context 1,048,576) and Baidu's ERNIE-5.5-Flash-Preview (live 10 November, context 1,024,000). Both answer to the standard OpenAI-compatible API under model ids inclusionai/ling-3.2-flash:free and baidu/ernie-5.5-flash-preview:free. They are different models from the Qwen4-Max and Hy4 Flash entry, not duplicates.
steps_en:
- Sign in at openrouter.ai and create an API key
- Use model inclusionai/ling-3.2-flash:free or baidu/ernie-5.5-flash-preview:free
- Point an OpenAI-compatible client at https://openrouter.ai/api/v1
- Send a small request first to see the rate limits before wiring it into a workflow
source_en: OpenRouter model API (https://openrouter.ai/api/v1/models) read 21 November 2026, plus the two :free model pages
---
OpenRouter官方模型接口（2026-11-21实读）：全站476个模型里有15个prompt与completion双0美元的免费模型，最近新增inclusionAI的Ling 3.2 Flash（2026-11-13上线，上下文1,048,576）与百度的ERNIE-5.5-Flash-Preview（2026-11-10上线，上下文1,024,000）。两款可用标准OpenAI兼容接口，模型id为inclusionai/ling-3.2-flash:free与baidu/ernie-5.5-flash-preview:free。与站内Qwen4-Max/Hy4 Flash条目是不同模型、不算重复。
