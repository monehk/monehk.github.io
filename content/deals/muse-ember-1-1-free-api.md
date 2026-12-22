---
title: '[全球]Muse Ember 1.1免费API：100万上下文，OpenRouter免绑卡到12/15'
url: muse-ember-1-1-free-api
category: ai
link: https://openrouter.ai/meta/muse-ember-1.1:free
domain: openrouter.ai
brand: Muse Ember
value: 免费 API（100 万上下文）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: Meta 高频执行模型限免：100 万上下文、支持工具调用，OpenRouter 免绑卡 $0 调用（12/15 止）
regions: '[全球] OpenRouter 账号即可，免绑卡'
kyc_level: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: '2026-12-08'
end: '2026-12-15'
conditions: OpenRouter 账号（Google/GitHub 登录，免绑卡）与 API Key；:free 端点 20 次/分、50 次/天，账号历史充值满 10 credits 后升到 20 次/分、1,000 次/天；免费期到太平洋时间 12-15 23:59（官方原文「until 11:59pm PST on December 15」）。
steps:
- 在 openrouter.ai 用 Google 或 GitHub 登录（免绑卡），建一个 API Key
- 把 base_url 设为 https://openrouter.ai/api/v1，模型名填 meta/muse-ember-1.1:free
- 想走官方就用 Meta Model API：api.meta.ai，模型 muse-ember-1.1，配 Meta 的 API Key
- 12/15 前把要试的任务跑完，之后按标准价计费
risk: '12/15 后按标准价计费；免费档只有 20 次/分、50 次/天，跑批量不够；数据经 OpenRouter 与上游 Meta/Google，被标记内容留存审查，敏感代码别放。'
source_url: https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1
source: Meta 官方博客「Build for everyday coding and agent workflows with Muse Ember 1.1」（2026-12-07：免费到 PT 12-15 23:59，Meta Model API、Google Cloud、OpenCode、OpenRouter、Oracle、Vercel）+ Meta Model API 定价与速率页（免费期 150 RPM / 300 万 TPM，之后 $0.07 输入 / $0.35 输出 / $0.002 缓存输入每百万 token）+ Muse Ember 模型页（1,048,576 上下文、最大输出 524,288、文本/图片/视频/音频/PDF 输入、工具调用）+ OpenRouter 模型页 meta/muse-ember-1.1:free（输入输出 $0、12-08 上架、上游 Meta 与 Google Vertex、不含 EU 区内路由）+ OpenRouter Limits 文档（:free 端点 20 次/分，历史充值不足 10 credits 时 50 次/天）；2026-12-09 实读
last_verified: '2026-12-09'
verified: true
draft: false
meta_desc: 'Meta Muse Ember 1.1 免费 API 到 12/15：100 万上下文、支持工具调用，OpenRouter 的 :free 端点免绑卡、输入输出 $0。'
title_en: '[Global] Muse Ember 1.1 free API: 1M context, $0 until Dec 15'
value_en: Free API (1M ctx)
highlight_en: "Meta's high-volume execution model is free until 15 December: 1M context, tool calling and $0 on OpenRouter with no card"
regions_en: '[Global] Any OpenRouter account, no card needed'
conditions_en: 'An OpenRouter account (Google or GitHub sign-in, no card) and an API key; the :free endpoint allows 20 requests a minute and 50 a day, rising to 1,000 a day once the account has bought 10 credits in total; the free window ends at 11:59pm PST on 15 December as Meta states.'
risk_en: 'From 12/15 it bills at standard rates; the free tier gives only 20 requests a minute and 50 a day, too few for batches; data passes through OpenRouter and upstream Meta or Google, and flagged content is retained for review, so keep sensitive code out.'
body_en: "Muse Ember 1.1 is Meta's small model for high-volume execution: a 1M-token context, tool calling, and text, image, video, audio and PDF input. It is free until 11:59pm PST on 15 December (15:59 Beijing time on 16 December) on Meta Model API, rate limited to 150 RPM and 3M TPM, and the same offer runs on OpenRouter, Vercel, OpenCode, Oracle and Google Cloud (subject to capacity). On OpenRouter meta/muse-ember-1.1:free charges $0 for input and output, served by Meta and Google Vertex, and stays OpenAI-compatible. Afterwards it is $0.07 per million input tokens and $0.35 per million output, with no long-context premium."
steps_en:
- Sign in at openrouter.ai with Google or GitHub (no card) and create an API key
- Set the base URL to https://openrouter.ai/api/v1 and the model to meta/muse-ember-1.1:free
- To use Meta directly, call api.meta.ai with the model muse-ember-1.1 and a Meta Model API key
- Finish whatever you want to test before 15 December; standard rates apply after that
meta_desc_en: "Meta's Muse Ember 1.1 is free on the API until 15 December: 1M context, tool calls, and a $0 :free endpoint on OpenRouter with no card required."
source_en: "Meta's official post 'Build for everyday coding and agent workflows with Muse Ember 1.1' (7 December 2026: free until 11:59pm PT on 15 December via Meta Model API, Google Cloud, OpenCode, OpenRouter, Oracle and Vercel) + Meta Model API pricing and rate limits page (150 RPM / 3,000,000 TPM while free, then $0.07 input / $0.35 output / $0.002 cached input per million tokens) + Muse Ember model page (1,048,576 context, 524,288 max output, text, image, video, audio and PDF input, tool calling) + OpenRouter model page meta/muse-ember-1.1:free ($0 input and output, listed 8 December, served by Meta and Google Vertex, no EU in-region routing) + OpenRouter Limits docs (20 requests a minute on :free, 50 a day below 10 credits purchased); read 9 December 2026"
brand_en: Muse Ember
---
Muse Ember 1.1 是 Meta 的高频执行小模型：100 万 token 上下文、支持工具调用，吃文本/图片/视频/音频/PDF。免费到太平洋时间 12-15 23:59：Meta Model API 上 150 RPM / 300 万 TPM，OpenRouter、Vercel、Google Cloud 同批开放。OpenRouter 的 :free 端点输入输出 $0、OpenAI 兼容，之后按 $0.07/百万输入、$0.35/百万输出计费。
