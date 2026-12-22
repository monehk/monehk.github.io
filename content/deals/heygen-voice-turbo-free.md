---
title: '[全球]OpenRouter 免费用 HeyGen Voice Turbo：$0、每日 50 次、单次 5,000 字符'
url: heygen-voice-turbo-free
category: ai
link: https://openrouter.ai/heygen/heygen-voice-1-turbo:free
domain: openrouter.ai
brand: HeyGen
value: 免费调用（$0/次）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: HeyGen 官方免费 API 已在 11/30 到期，但 OpenRouter 上的 heygen/heygen-voice-1-turbo:free 仍是 $0：10 个默认音色、39 种语言、单次最多 5,000 字符，走 OpenAI 兼容的 /api/v1/audio/speech
regions: '[全球] OpenRouter 账号 + API Key；国内需自备网络'
kyc_level: none
start: ''
end: ''
conditions: 需要 OpenRouter 账号与 API Key；免费模型每日 50 次（累计充值 ≥$10 后 1,000 次/天）；单次 ≤5,000 字符；专业级声音克隆不在免费范围（要用自带 HeyGen Key）；免费额度按账户全球共享，超了返回 429。
steps:
- 到 openrouter.ai 注册并创建 API Key
- POST https://openrouter.ai/api/v1/audio/speech，body 里 model 写 heygen/heygen-voice-1-turbo:free、voice 选 nadine 等默认音色
- response_format 选 mp3 或 pcm，把返回的音频字节直接存成文件
- 用 /api/v1/key 查 free_model_daily_requests，确认当日剩余次数
risk: 免费额度只有每天 50 次（不充值的话），批量合成很快撞 429；单次 5,000 字符、长文要切片；免费模型可能被下线或限速；国内直连 OpenRouter 需要自备网络。
source_url: https://x.com/bobolv235824/status/2123452438846001638
source: OpenRouter 模型页 2026-12-01 实读（heygen/heygen-voice-1-turbo:free，Price Free，2026-10-26 上架，10 默认音色/39 语言/5,000 字符/44.1kHz PCM）+ OpenRouter Limits 文档 2026-12-01（免费模型按账户每日请求上限，free_model_daily_requests）+ HeyGen 官方文档 2026-11-28 复核（自家 Voice Turbo Free 免费至 2026-11-30，到期后计费）
last_verified: '2026-12-01'
verified: true
draft: false
title_en: '[Global] Run HeyGen Voice Turbo free on OpenRouter: $0, 50 requests a day, 5,000 characters each'
value_en: Free ($0 a call)
highlight_en: 'HeyGen''s own free API ended on Nov 30, but heygen/heygen-voice-1-turbo:free is still $0 on OpenRouter: 10 default voices, 39 languages and up to 5,000 characters per request through the OpenAI-compatible /api/v1/audio/speech'
regions_en: '[Global] OpenRouter account and API key'
conditions_en: OpenRouter account and API key; 50 free requests a day (1,000 after $10 of lifetime credit); 5,000 characters per request; professional voice cloning needs your own HeyGen key; the cap is shared across the account and overages return 429.
risk_en: Without a top-up the cap is 50 requests a day, so batch jobs hit 429 fast; 5,000 characters per call means splitting long scripts; free models can be rate limited or retired; reaching OpenRouter from mainland China needs your own network.
body_en: 'HeyGen''s own Voice Turbo Free (model heygen-voice-1-turbo-free, free until 2026-11-30) has expired and the free window in its docs is closed. The same model is still free on OpenRouter as heygen/heygen-voice-1-turbo:free: listed at $0, released 2026-10-26, the low-latency variant with 10 default voices (or bring your own HeyGen key for cloned voices), 39 languages, 44.1kHz mono PCM output and up to 5,000 characters per request. Call the OpenAI-compatible POST https://openrouter.ai/api/v1/audio/speech with Authorization: Bearer <KEY> and the model set to heygen/heygen-voice-1-turbo:free. Free models share a daily request cap: 50 a day for accounts that have never topped up, 1,000 a day once lifetime credit reaches $10 (see free_model_daily_requests in /api/v1/key).'
steps_en:
- Sign up at openrouter.ai and create an API key
- POST to https://openrouter.ai/api/v1/audio/speech with model heygen/heygen-voice-1-turbo:free and a default voice such as nadine
- Ask for mp3 or pcm and save the returned audio bytes to a file
- Check free_model_daily_requests through /api/v1/key to see what is left today
source_en: OpenRouter model page read 2026-12-01 (heygen/heygen-voice-1-turbo:free, price Free, released 2026-10-26, 10 default voices, 39 languages, 5,000 characters, 44.1kHz PCM) plus OpenRouter limits docs 2026-12-01 (per-account daily free-model requests) plus HeyGen docs re-checked 2026-11-28 (own Voice Turbo Free until 2026-11-30, billed afterwards)
---
HeyGen 自家的 Voice Turbo Free（模型名 heygen-voice-1-turbo-free、免费到 2026-11-30）已经到期，官方文档的免费窗口随之关门。同款模型现在仍能在 OpenRouter 上免费用：模型 ID 是 heygen/heygen-voice-1-turbo:free，标价 $0，2026-10-26 上架，低延迟版，提供 10 个默认音色（也可用自带 HeyGen Key 调自己账号里的克隆音色），支持 39 种语言、输出 44.1kHz 单声道 PCM，单次最多 5,000 字符。接口是 OpenAI 兼容的 POST https://openrouter.ai/api/v1/audio/speech，Header 带 Authorization: Bearer <KEY>，body 里 model 填 heygen/heygen-voice-1-turbo:free。免费模型共用每日请求额度：账户没充过值每天 50 次，累计充值满 $10 后升到每天 1,000 次（额度见 /api/v1/key 的 free_model_daily_requests）。
