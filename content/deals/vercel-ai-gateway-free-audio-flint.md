---
title: '[全球]Vercel AI Gateway限免：Fish Audio S3 Pro/Transcribe 2 Pro（至12/31）＋Flint v1.1'
url: vercel-ai-gateway-free-audio-flint
category: ai
link: https://vercel.com/changelog/fish-audio-s3-pro-and-transcribe-2-pro-now-available-on-ai-gateway-for-free
domain: vercel.com
brand: Vercel
value: 3 款模型免费用量（平台不加价）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: AI Gateway 新上 Fish Audio 的 fish-audio/s3-pro（TTS）与 fish-audio/transcribe-2-pro（STT，带说话人分离）免费到 12 月 31 日；编码模型 recursive/flint-v1.1（39.8B 总参数、每 token 激活 2.5B、262K 上下文、支持工具调用）也免费
regions: '[全球] Vercel 账号 + AI Gateway API key；模型按供应商原价、平台不加价'
kyc_level: none
start: ''
end: ''
conditions: 需 Vercel 账号与 AI Gateway API key（或 BYOK）；S3 Pro / Transcribe 2 Pro 免费到 2026-12-31；Flint v1.1 免费未标截止；免费端点速率与延迟无保证。
steps:
- 在 Vercel 创建项目并生成 AI Gateway API key（或用 npx vercel ai-gateway setup）
- 用 AI SDK 调 generateSpeech / transcribe，或 Chat Completions 调 recursive/flint-v1.1
- S3 Pro 批处理可改用 fish-audio/s3-pro-free 免费端点
- 12/31 前用掉 Fish Audio 的免费用量
risk: Fish Audio 两款 12/31 后转收费；s3-pro-free 更慢且无 SLA，不适合实时语音；Transcribe 2 Pro 免费额度未写上限但受速率限制；Flint v1.1 的免费没有截止日，随时可能变；AI Gateway 不加价但供应商侧仍会限流。
source_url: https://vercel.com/changelog/fish-audio-s3-pro-and-transcribe-2-pro-now-available-on-ai-gateway-for-free
source: Vercel 官方 Changelog（2026-12-03 实读）：《Fish Audio S3 Pro and Transcribe 2 Pro now available on AI Gateway for free》2026-12-02，两款模型免费到 12 月 31 日，s3-pro-free 为免费端点；《Flint v1.1 now available on AI Gateway for free》2026-12-02，recursive/flint-v1.1 免费并取代 flint-v1，39.8B/2.5B 激活、262K 上下文；AI Gateway 按供应商原价、不加价不收平台费
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] Vercel AI Gateway: Fish Audio S3 Pro and Transcribe 2 Pro free to 12/31, plus Flint v1.1'
value_en: Three models with free usage (no platform markup)
highlight_en: AI Gateway now carries Fish Audio's fish-audio/s3-pro (text to speech) and fish-audio/transcribe-2-pro (speech to text with speaker diarization), free through 31 December; the coding model recursive/flint-v1.1 (39.8B total parameters, 2.5B active per token, 262K context, tool calling) is also free
regions_en: '[Global] A Vercel account and AI Gateway API key; models bill at provider prices with no platform markup'
conditions_en: You need a Vercel account and an AI Gateway API key (or BYOK); S3 Pro and Transcribe 2 Pro are free through 31 December 2026; Flint v1.1 is free with no stated end date; the free endpoint makes no latency or uptime promises.
risk_en: The two Fish Audio models bill normally after 31 December; s3-pro-free is slower with no SLA and is not for realtime voice; Transcribe 2 Pro has no published free cap but is rate-limited; Flint v1.1's free status has no end date and can change; AI Gateway adds no markup, but providers can still throttle.
body_en: 'Vercel AI Gateway added three models on 2 December 2026: Fish Audio''s fish-audio/s3-pro text-to-speech and fish-audio/transcribe-2-pro speech-to-text are free through 31 December, and S3 Pro also has a fish-audio/s3-pro-free endpoint that is slower with no latency or uptime guarantee, suited to batch work; non-ASCII characters are billed by UTF-8 byte. The coding model recursive/flint-v1.1 (39.8B total parameters, 2.5B active per token, 262K context, tool calling and structured outputs) is also free and replaces flint-v1. AI Gateway bills at provider prices with no markup and no platform fee.'
steps_en:
- Create a Vercel project and an AI Gateway API key (or run npx vercel ai-gateway setup)
- Call generateSpeech or transcribe through the AI SDK, or call recursive/flint-v1.1 via Chat Completions
- For batch S3 Pro work, use the fish-audio/s3-pro-free endpoint
- Use the Fish Audio free allowance before 31 December
source_en: 'Vercel''s official changelog (read 3 December 2026): Fish Audio S3 Pro and Transcribe 2 Pro now available on AI Gateway for free, published 2 December 2026, both free through 31 December with a separate s3-pro-free endpoint; Flint v1.1 now available on AI Gateway for free, published 2 December 2026, recursive/flint-v1.1 free and replacing flint-v1, 39.8B total and 2.5B active parameters, 262K context; AI Gateway bills at provider prices with no markup or platform fee'
---
Vercel AI Gateway 2026-12-02 上新：Fish Audio 的 fish-audio/s3-pro 文本转语音与 fish-audio/transcribe-2-pro 语音转文字在 12 月 31 日前免费，S3 Pro 另有 fish-audio/s3-pro-free 免费端点（更慢、无延迟与可用性保证，适合批处理），非 ASCII 字符按 UTF-8 字节计费。编码模型 recursive/flint-v1.1（39.8B 总参数、每 token 激活 2.5B、262K 上下文，支持工具调用与结构化输出）也免费，取代 flint-v1。AI Gateway 按供应商原价计费，不加价也不收平台费。
