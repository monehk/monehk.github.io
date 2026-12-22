---
title: '[全球]Openference：DeepSeek与Inkling $0至2026-12-31（GLM仅至12/4）'
url: openference-glm-deepseek-free-models
category: ai
link: https://openference.com/free-ai-api
domain: openference.com
brand: Openference
value: DeepSeek 与 Inkling 输入/输出 $0 至 12/31（GLM 仅至 12/4）
value_num: 15
cost: 需要充值
value_tier: low
utility: true
backlogged: false
highlight: OpenAI/Anthropic 双格式同一端点，GLM-5.3-Flash-Free、DeepSeek-V4.1-Flash-1017-Free 与 Inkling-2-Mini-Uncensored-Free 都按 $0 计价且不吃套餐额度；前两个 1M 上下文、Inkling 256K，三个都支持视觉，无订阅账户余额须 ≥$1（免费调用不动这笔钱）
regions: '[全球] 邮箱注册，官方未写地区限制'
kyc_level: none
identity_requirement: email
residency_requirement: none
phone_requirement: none
funding_requirement: card_verify
platform_requirement:
- web
start: ''
end: '2026-12-31'
conditions: 需注册账号并建 API Key；免费模型必须流式调用；无订阅计划时账户余额须 ≥$1（不扣费，仅作门槛）；三个模型分别在 12/4、12/31、12/31 UTC 后下架（404 free_model_ended），不能长期依赖；受 fair-use 并发与每日上限限制。
steps:
- 到 openference.com 注册账号，在控制台建 API Key
- 无订阅计划的话先充至少 $1 余额（免费调用不消耗）
- 把 base_url 设为 https://api.openference.com/v1，填 Key 后选 GLM-5.3-Flash-Free 或 DeepSeek-V4.1-Flash-1017-Free
- 请求务必带 stream:true（Cursor、Cline、Claude Code 等客户端默认流式）
- 12/4 与 12/31 前把要测的流程跑完，之后换付费模型
risk: '免费是限时的，到期模型直接下架，别把长期流程押上去；无计划账户要先放 $1 余额；只支持流式，非流式客户端会 400；GLM 只到 12/4，之后返回 404；批量跑容易撞 429。'
source_url: https://openference.com/free-ai-api
source: Openference 官方「Free AI API」页（2026-12-02 复读：3 个免费模型——GLM-5.3-Flash-Free 1.0M／视觉／工具调用／免费至 12-04，DeepSeek-V4.1-Flash-1017-Free 1.0M／视觉／工具调用／免费至 12-31，Inkling-2-Mini-Uncensored-Free 192K／无视觉／工具调用／免费至 12-31，均为 UTC 含当日；无计划账户余额须 ≥$1；仅流式）+ 官方文档 plans/models 页（同一口径与 402/400 错误码）｜2026-11-28 首次核验时页面只列前两个模型，本次补上第三个；2026-12-04 复读：Last free day 表仍为 GLM-5.3-Flash-Free 4 December 2026、DeepSeek-V4.1-Flash-1017-Free 与 Inkling-2-Mini-Uncensored-Free 31 December 2026，Inkling 现标 256K、Vision Yes，整条截止改为 12-31
last_verified: '2026-12-04'
verified: true
draft: false
title_en: '[Global] Openference: DeepSeek and Inkling Free Until Dec 31'
value_en: DeepSeek and Inkling at $0 for input and output through Dec 31 (GLM only through Dec 4)
highlight_en: One endpoint in both OpenAI and Anthropic formats, with GLM-5.3-Flash-Free, DeepSeek-V4.1-Flash-1017-Free and Inkling-2-Mini-Uncensored-Free all at $0 and no draw on plan allowance; the first two have 1M context and Inkling 256K, all with vision, and accounts without a plan need a balance of at least $1, which free calls never spend
regions_en: '[Global] Email signup, with no regional limits stated'
conditions_en: Register and create an API key; free models must be called with streaming; without a subscription the balance must be at least $1, which is never spent; the three models are removed after Dec 4, Dec 31 and Dec 31 UTC respectively (404 free_model_ended), so nothing permanent should depend on them; fair-use concurrency and daily caps apply.
risk_en: 'The free run is time-limited and the models delist at the end, so keep long-term flows off them; an account without a plan needs $1 of balance; streaming is required and non-streaming clients get a 400; GLM ends on 12/4 and then returns 404; batch jobs hit 429.'
body_en: 'Openference''s official free-model page lists three models at $0 per million tokens: GLM-5.3-Flash-Free (free through Dec 4, 2026 UTC), DeepSeek-V4.1-Flash-1017-Free (through Dec 31, 2026 UTC), both with 1M context, image and video input and tool calling, and Inkling-2-Mini-Uncensored-Free (through Dec 31, 2026 UTC) with 256K context, vision and tool calling. Dec 4 UTC is GLM''s last free day, after which DeepSeek and Inkling remain. The same host serves OpenAI (/v1/chat/completions) and Anthropic (/v1/messages) formats. Free models answer only with streaming (send stream:true, otherwise 400 streaming_required); an account without a plan needs at least $1 in credits, otherwise 402 free_model_requires_credits. Free usage has its own fair-use limits: too many in-flight requests return 429, and an exhausted daily allowance returns 429 with resets_at.'
steps_en:
- Register at openference.com and create an API key in the dashboard
- Without a plan, add at least $1 of credit (free calls do not spend it)
- Set the base URL to https://api.openference.com/v1 and pick GLM-5.3-Flash-Free, DeepSeek-V4.1-Flash-1017-Free or Inkling-2-Mini-Uncensored-Free
- Always send stream:true; clients such as Cursor, Cline and Claude Code stream by default
- Finish testing before Dec 4 and Dec 31, then move to a paid model
source_en: 'Openference official "Free AI API" page (re-read 2026-12-02: three free models — GLM-5.3-Flash-Free 1.0M, vision, tool calling, free through Dec 4; DeepSeek-V4.1-Flash-1017-Free 1.0M, vision, tool calling, free through Dec 31; Inkling-2-Mini-Uncensored-Free 192K, no vision, tool calling, free through Dec 31, all UTC inclusive; a balance of at least $1 without a plan; streaming only) plus the official docs plans and models pages (same terms and the 402/400 error codes); the page listed only two models at the first check on 2026-11-28; re-read 2026-12-04: the last-free-day table still shows GLM-5.3-Flash-Free on 4 December 2026 and DeepSeek-V4.1-Flash-1017-Free and Inkling-2-Mini-Uncensored-Free on 31 December 2026, with Inkling now listed at 256K with vision'
---
Openference 官方免费模型页写明：GLM-5.3-Flash-Free（免费到 2026-12-04 UTC）与 DeepSeek-V4.1-Flash-1017-Free（免费到 2026-12-31 UTC）按每百万 token $0 计价，1M 上下文，支持图像/视频输入与工具调用；第三个 Inkling-2-Mini-Uncensored-Free 是 256K 上下文、支持图像与工具调用、免费到 2026-12-31 UTC。GLM 今天（12-04 UTC）是最后一天，之后只剩 DeepSeek 与 Inkling 两个免费模型。调用不吃套餐额度也不动余额。同一端点兼容 OpenAI（/v1/chat/completions）与 Anthropic（/v1/messages）两种格式。免费模型只接受流式请求（须带 stream:true，否则 400 streaming_required）；非订阅账户需余额至少 $1，否则 402 free_model_requires_credits。免费额度受独立 fair-use 限速，并发超限 429，每日额度用完返回 429 与 resets_at。
