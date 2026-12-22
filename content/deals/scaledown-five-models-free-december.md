---
title: '[全球]ScaleDown 五个任务模型 12 月免费：Classify/Extract/Toolcall/Summarize/Compress'
url: scaledown-five-models-free-december
category: ai
link: https://www.scaledown.ai/pricing/
domain: scaledown.ai
brand: ScaleDown
value: $0（12 月免费＋5,000 万 tokens）
value_num: 3
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 5 个专用小模型 12 月整月免费用（官方文档写 free for December）：分类、抽取、工具调用、摘要与上下文压缩共用同一个 REST API；新号另送 5,000 万 tokens、免绑卡、1M 上下文，OpenRouter 上 toolcall:free 也已 0 价
regions: '[全球] 线上 API，注册后在 dashboard 建 key 即可调用'
kyc_level: none
identity_requirement: email
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: '2026-12-01'
end: '2026-12-31'
conditions: 在 scaledown.ai 注册后在 dashboard 建 API key 即可调用；免费只限 2026 年 12 月，官方没写具体到期时刻；新号 50M tokens 是一次性试用额度，用完按 $0.05/1M tokens 计费；OpenRouter 上只有 toolcall:free 是 0 价，summarize 与 extract 仍按量计费。
steps:
- 在 scaledown.ai 注册，进 dashboard 创建 API key
- 请求指向 https://api.scaledown.ai，按任务选 Classify / Extract / Toolcall / Summarize / Compress
- 不想自己接 key 又只要工具调用，可改用 OpenRouter 的 scaledown/toolcall:free
- 12 月内把免费额度跑完；之后按 $0.05/1M tokens 计价，先估量再决定是否续用
risk: '免费只写到「12 月」，没有精确截止时间，可能提前结束；定价页仍写四个模型，Toolcall 只在文档与 OpenRouter 出现；免费期结束要绑卡按 $0.05/1M tokens 付费。'
source: ScaleDown 官方定价页（2026-12-02 实读：$0.05/1M tokens、50M free tokens to start、no credit card needed、1M context window、All four models included）+ 官方文档 Introduction（同日实读：五个 CDM 为 Classify/Extract/Toolcall/Summarize/Compress，「It's self-serve, and free for December」）+ OpenRouter 模型接口（scaledown/toolcall:free 定价 0、上下文 1,000,000、created 2026-12-01）
last_verified: '2026-12-02'
verified: true
draft: false
title_en: '[Global] ScaleDown: five task models free through December (Classify / Extract / Toolcall / Summarize / Compress)'
value_en: Free in December
highlight_en: 'Five small task-specific Constrained Decoding Models are free for the whole of December 2026 (the docs say free for December): classify, extract, tool calls, summaries and context compression share one REST API, and a new account also gets 50M tokens with no card and a 1M context; scaledown/toolcall:free is already $0 on OpenRouter'
regions_en: '[Global] Online API; create a key in the dashboard after signing up'
conditions_en: Create an account at scaledown.ai and an API key in the dashboard; free applies to December 2026 only and no exact cut-off is stated; the 50M starter tokens are one-off and usage after that bills at $0.05 per 1M tokens; on OpenRouter only toolcall:free is $0, while summarize and extract bill per token.
risk_en: 'The free run is described only as December with no exact end and may stop early; the pricing page still lists four models while Toolcall appears only in the docs and OpenRouter; after the window it needs a card at $0.05 per million tokens.'
body_en: 'ScaleDown is a suite of five Constrained Decoding Models sharing one REST API at api.scaledown.ai: Classify labels text with your own rubrics, Extract pulls structured fields, Toolcall only picks from the tools you pass, Summarize writes short abstractive summaries, and Compress trims context before your LLM call. They are trained for a single task, so they answer faster and cheaper than a general LLM. The docs'' introduction says to log in, create a key from the dashboard, and that it is self-serve and free for December; the pricing page lists the regular price at $0.05 per 1M tokens, 50M free tokens to start, no credit card needed and a 1M context window. Toolcall also runs on OpenRouter as scaledown/toolcall:free at $0 with a 1,000,000-token context, created on 1 December 2026.'
steps_en:
- Sign up at scaledown.ai and create an API key in the dashboard
- Point requests at https://api.scaledown.ai and pick Classify, Extract, Toolcall, Summarize or Compress
- If you only need tool calls and no key, use scaledown/toolcall:free on OpenRouter
- Spend the free month's usage, then estimate volume before paying $0.05 per 1M tokens
source_en: 'ScaleDown official pricing page (read 2026-12-02: $0.05 per 1M tokens, 50M free tokens to start, no credit card needed, 1M context window, all four models included) + official docs Introduction (same day: five CDMs Classify / Extract / Toolcall / Summarize / Compress, "It''s self-serve, and free for December") + OpenRouter models API (scaledown/toolcall:free at 0, context 1,000,000, created 2026-12-01)'
brand_en: ScaleDown
---
ScaleDown 是「约束解码模型（CDM）」套件，五个模型共用 https://api.scaledown.ai 一个 REST API：Classify 按自定规则打标签、Extract 从自由文本抽结构化字段、Toolcall 只在你给的工具里挑调用、Summarize 出短摘要、Compress 在送进大模型前压上下文。它们为单一任务训练，所以比通用大模型更快也更便宜。官方文档入门页写「登录后在 dashboard 建 key，self-serve，free for December」——2026 年 12 月整月调用免费；定价页同时写明常规价 $0.05/1M tokens、新账号送 50M tokens、免绑卡、1M 上下文窗口。Toolcall 已在 OpenRouter 上线为 scaledown/toolcall:free（0 价、上下文 1,000,000，2026-12-01 建）。
